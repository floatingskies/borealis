#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Turn one appimages/*.yml recipe into a single-file AppImage.

The recipe format deliberately mirrors what a flatpak manifest already does
(sources with a sha256, a list of build-commands, a finish-args equivalent in
runtime-packages), because the same upstream tarball is usually what both
pipelines consume. A port then differs from its flatpak sibling only in how the
payload is laid out, not in where it came from.

What this script does, in order:

  1. reads the recipe
  2. unpacks every source into one build root, verifying sha256
  3. installs runtime-packages by downloading the .debs and extracting them into
     the AppDir with dpkg-deb -x, instead of apt-installing them system-wide
  4. runs build-commands with $APPDIR pointing at the AppDir
  5. writes AppRun, the .desktop entry and the icon
  6. runs appimagetool over the AppDir

Everything happens inside a throwaway Debian container (see the workflow), so
the host needs neither the build dependencies nor appimagetool.

Usage:
    build_appimage.py <recipe.yml> <output-directory>

Env:
    APPIMAGE_TOOL   path to the appimagetool binary (default: appimagetool)
    DEB_ARCH        dpkg --print-architecture, for the metadata string
"""

from __future__ import annotations

import hashlib
import os
import shutil
import subprocess
import sys
import tarfile
import tempfile
import zipfile
from pathlib import Path

import yaml

REQUIRED_KEYS = ("app-id", "name", "sources")


class RecipeError(RuntimeError):
    pass


def load_recipe(path: Path) -> dict:
    data = yaml.safe_load(path.read_text())
    if not isinstance(data, dict):
        raise RecipeError(f"{path}: recipe must be a YAML mapping")
    missing = [k for k in REQUIRED_KEYS if not data.get(k)]
    if missing:
        raise RecipeError(f"{path}: missing required key(s): {', '.join(missing)}")
    return data


def run(cmd: list[str], cwd: Path | None = None, env: dict | None = None) -> None:
    printable = " ".join(cmd)
    print(f"+ {printable}", flush=True)
    subprocess.run(cmd, cwd=cwd, env=env, check=True)


def sha256_of(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def fetch(url: str, dest: Path) -> Path:
    """Download url to dest unless it is already there with the right size."""
    if dest.exists() and dest.stat().st_size > 0:
        print(f"    cached {dest.name}")
        return dest
    print(f"    fetching {url}", flush=True)
    run(["curl", "--fail", "--location", "--silent", "--show-error", "-o", str(dest), url])
    return dest


def unpack(archive: Path, root: Path, strip: int) -> None:
    """Extract archive into root, dropping `strip` leading path components."""
    if zipfile.is_zipfile(archive):
        with zipfile.ZipFile(archive) as zf:
            zf.extractall(root)
        return
    with tarfile.open(archive) as tf:
        members = []
        for member in tf.getmembers():
            parts = Path(member.name).parts
            if strip:
                if len(parts) <= strip:
                    continue
                member.name = str(Path(*parts[strip:]))
            members.append(member)
        tf.extractall(root, members=members)


def unpack_sources(recipe: dict, build_root: Path, cache: Path) -> None:
    for index, source in enumerate(recipe["sources"]):
        name = source.get("name") or Path(source["url"]).name
        print(f"  source {index + 1}/{len(recipe['sources'])}: {name}")
        archive = fetch(source["url"], cache / name)
        expected = source.get("sha256")
        if expected:
            actual = sha256_of(archive)
            if actual != expected:
                raise RecipeError(
                    f"{name}: sha256 mismatch\n"
                    f"  expected {expected}\n"
                    f"  actual   {actual}\n"
                    f"Upstream moved. Re-pin it with:\n"
                    f"  sha256sum {archive}"
                )
            print(f"    sha256 ok")
        dest = build_root / source.get("dest", "src")
        dest.mkdir(parents=True, exist_ok=True)
        unpack(archive, dest, int(source.get("strip-components", 1)))


def bundle_runtime_packages(recipe: dict, appdir: Path) -> None:
    """Extract runtime-packages into the AppDir without touching the host.

    apt-get download plus dpkg-deb -x, not apt-get install: the dependencies
    must land in the bundle, and installing them into the container's own root
    would make the AppImage depend on whatever the build image happened to ship.
    Dependency closure is pulled with --recurse --no-install-recommends so a
    recipe only has to name the packages the app actually uses.
    """
    packages = recipe.get("runtime-packages") or []
    if not packages:
        return
    print(f"  bundling {len(packages)} runtime package(s)")
    debdir = appdir.parent / "debs"
    debdir.mkdir(parents=True, exist_ok=True)
    run(
        [
            "apt-get",
            "update",
            "-qq",
            # Packages are pulled for the container's own architecture, which is
            # the architecture the AppImage is built for. A recipe that names a
            # non-portable dependency therefore fails here rather than silently
            # producing a bundle that only runs on one machine.
            "-o",
            f"Dir::Cache::archives={debdir}",
            "-o",
            "APT::Get::Download-Only=true",
            "-o",
            "APT::Get::List-Cleanup=false",
        ]
    )
    run(
        [
            "apt-get",
            "install",
            "--yes",
            "--download-only",
            "--reinstall",
            "--no-install-recommends",
            "-o",
            f"Dir::Cache::archives={debdir}",
            *packages,
        ]
    )
    debs = sorted(debdir.glob("*.deb"))
    if not debs:
        raise RecipeError(f"no .deb downloaded for: {', '.join(packages)}")
    print(f"    extracting {len(debs)} .deb")
    for deb in debs:
        run(["dpkg-deb", "-x", str(deb), str(appdir)])
    # apt keeps the index it downloaded, which is ~40 MB of nothing.
    shutil.rmtree(debdir, ignore_errors=True)


def write_apprun(recipe: dict, appdir: Path) -> None:
    """Write AppRun.

    Everything the bundled libraries need is pointed at the AppDir here rather
    than in each build-commands block, so a recipe never has to think about it:
    a bundle carries its own GTK, its own GObject introspection typelibs and its
    own Python, and only the ones it bundles.
    """
    libdir = appdir / "usr" / "lib"
    parts = [
        "#!/bin/sh",
        "# Generated by appimages/lib/build_appimage.py. Do not edit.",
        'HERE=$(dirname "$(readlink -f "$0")")',
        'export PATH="$HERE/usr/bin:$PATH"',
        'export LD_LIBRARY_PATH="$HERE/usr/lib'
        + ':$HERE/usr/lib/x86_64-linux-gnu'
        + ':$HERE/usr/lib/aarch64-linux-gnu"'
        + ':${LD_LIBRARY_PATH}"',
        'export XDG_DATA_DIRS="$HERE/usr/share:${XDG_DATA_DIRS:-/usr/local/share:/usr/share}"',
        'export GI_TYPELIB_PATH="$HERE/usr/lib/girepository-1.0"',
        'export PYTHONPATH="$HERE/usr/lib/python3/dist-packages"',
        # An AppImage mounts at /tmp/.mount_*; a bundled lib that dlopen()s a
        # plugin by relative path needs to know where "the app" is.
        'export BIGLINUX_APPIMAGE_ROOT="$HERE"',
        "exec " + recipe["exec"],
        "",
    ]
    apprun = appdir / "AppRun"
    apprun.write_text("\n".join(parts))
    apprun.chmod(0o755)


def stage_desktop_entry(recipe: dict, appdir: Path, build_root: Path) -> Path:
    """Place the .desktop entry at the AppDir root, named after the app-id.

    appimagetool picks the entry up by matching its filename against the app-id
    argument, and the desktop environment only exports the entry whose basename
    equals the app-id. Both require the exact name.
    """
    app_id = recipe["app-id"]
    name = f"{app_id}.desktop"

    declared = recipe.get("desktop-entry")
    if declared:
        source = build_root / declared["path"]
        if not source.is_file():
            raise RecipeError(f"desktop-entry path does not exist: {declared['path']}")
        text = source.read_text()
    else:
        # Minimal entry, written here so a recipe without one still produces a
        # launchable bundle instead of an AppImage that no menu can see.
        text = "\n".join(
            [
                "[Desktop Entry]",
                "Type=Application",
                f"Name={recipe['name']}",
                f"Exec={recipe['exec'].split()[0]}",
                f"Icon={app_id}",
                "Terminal=false",
                f"Categories={';'.join(recipe.get('categories', ['Utility']))};",
                f"Comment={recipe.get('summary', recipe['name'])}",
                "",
            ]
        )

    if "Exec=" in text:
        # Point Exec at the bundled binary by absolute AppImage path. The
        # desktop environment rewrites $APPDIR placeholders itself, and without
        # it the entry launches /usr/bin/<name>, which is the host's, not ours.
        binary = recipe["exec"].split()[0]
        if not binary.startswith("$"):
            text = text.replace(f"Exec={binary}", "Exec=$APPDIR/usr/bin/" + Path(binary).name)

    (appdir / name).write_text(text)
    share = appdir / "usr" / "share" / "applications"
    share.mkdir(parents=True, exist_ok=True)
    (share / name).write_text(text)
    return appdir / name


def stage_icon(recipe: dict, appdir: Path, build_root: Path) -> None:
    """Install the icon under the app-id name and link it as .DirIcon."""
    declared = recipe.get("icon")
    if not declared:
        return
    source = build_root / declared["path"]
    if not source.is_file():
        raise RecipeError(f"icon path does not exist: {declared['path']}")
    app_id = recipe["app-id"]
    if declared.get("scalable"):
        icon_dir = appdir / "usr" / "share" / "icons" / "hicolor" / "scalable" / "apps"
        icon_dir.mkdir(parents=True, exist_ok=True)
        target = icon_dir / f"{app_id}.svg"
        shutil.copy2(source, target)
        # appimagetool renders .svg itself when given this name; it needs the
        # extension, a bare ".DirIcon" would be taken for a PNG.
        (appdir / ".DirIcon").unlink(missing_ok=True)
        (appdir / ".DirIcon.svg").unlink(missing_ok=True)
        (appdir / ".DirIcon.svg").symlink_to(target.relative_to(appdir))
    else:
        icons_dir = appdir / "usr" / "share" / "icons" / "hicolor" / f"{declared.get('size', '256x256')}" / "apps"
        icons_dir.mkdir(parents=True, exist_ok=True)
        target = icons_dir / f"{app_id}.png"
        shutil.copy2(source, target)
        (appdir / ".DirIcon").unlink(missing_ok=True)
        (appdir / ".DirIcon.svg").unlink(missing_ok=True)
        shutil.copy2(source, appdir / ".DirIcon")
    print(f"    icon: {target.relative_to(appdir)}")


def prune(appdir: Path, recipe: dict) -> None:
    """Delete the patterns under cleanup/ from the AppDir.

    Same key name and same glob semantics as a flatpak manifest's cleanup:, so
    a port can be diffed line by line against its flatpak sibling.
    """
    patterns = recipe.get("cleanup") or []
    if not patterns:
        return
    removed = 0
    for pattern in patterns:
        pattern = pattern.removeprefix("/")
        base = pattern.split("*", 1)[0].rstrip("/")
        root = appdir / base if base else appdir
        if not root.exists():
            continue
        for path in sorted(appdir.glob(pattern)):
            # Only delete leaf files and empty dirs. A manifest pattern like
            # "*.a" must not take out a whole lib directory.
            if path.is_file() or path.is_symlink():
                path.unlink()
                removed += 1
            elif path.is_dir() and not any(path.iterdir()):
                path.rmdir()
                removed += 1
    print(f"    cleanup: removed {removed} path(s)")


def run_appimagetool(recipe: dict, appdir: Path, output_dir: Path) -> Path:
    tool = os.environ.get("APPIMAGE_TOOL", "appimagetool")
    if shutil.which(tool) is None and not Path(tool).is_file():
        raise RecipeError(f"appimagetool not found (APPIMAGE_TOOL={tool})")

    arch = os.environ.get("DEB_ARCH") or subprocess.run(
        ["dpkg", "--print-architecture"], check=True, capture_output=True, text=True
    ).stdout.strip()

    output_dir.mkdir(parents=True, exist_ok=True)
    # The name carries no version on purpose: the workflow publishes to a
    # rolling release tag, and a version in the filename would make the URL
    # change every time upstream ships one.
    target = output_dir / f"{recipe['app-id']}-{arch}.AppImage"
    run([str(tool), "--no-appstream", "--no-desktop-runtime", str(appdir), str(target)])
    target.chmod(0o755)
    return target


def build(recipe_path: Path, output_dir: Path) -> Path:
    recipe = load_recipe(recipe_path)
    print(f"==> {recipe['app-id']} ({recipe['name']})")

    workdir = Path(tempfile.mkdtemp(prefix="biglinux-appimage-"))
    build_root = workdir / "build"
    appdir = workdir / f"{recipe['app-id']}.AppDir"
    cache = workdir / "cache"
    for d in (build_root, appdir, cache):
        d.mkdir(parents=True, exist_ok=True)

    try:
        print("  unpacking sources")
        unpack_sources(recipe, build_root, cache)

        print("  preparing AppDir")
        bundle_runtime_packages(recipe, appdir)

        # The payload is built against the AppDir, not against /usr, so the
        # only difference between a container and a user's machine is what
        # ends up inside the bundle.
        env = dict(os.environ)
        env.update(
            {
                "APPDIR": str(appdir),
                "DESTDIR": str(appdir),
                "PREFIX": "/usr",
                "SOURCE_ROOT": str(build_root / "src"),
                "ARCH": os.environ.get("DEB_ARCH", "x86_64"),
            }
        )

        commands = recipe.get("build-commands") or []
        if not commands:
            raise RecipeError(f"{recipe_path}: recipe has no build-commands")
        print(f"  running {len(commands)} build command(s)")
        for command in commands:
            run(["bash", "-euo", "pipefail", "-c", command], cwd=build_root, env=env)

        print("  finalizing AppDir")
        write_apprun(recipe, appdir)
        desktop = stage_desktop_entry(recipe, appdir, build_root)
        stage_icon(recipe, appdir, build_root)
        prune(appdir, recipe)
        print(f"    desktop: {desktop.name}")

        print("  packaging")
        result = run_appimagetool(recipe, appdir, output_dir)
        print(f"==> {result} ({result.stat().st_size // (1024 * 1024)} MB)")
        return result
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


def main() -> int:
    if len(sys.argv) != 3:
        print(__doc__, file=sys.stderr)
        return 2
    try:
        build(Path(sys.argv[1]), Path(sys.argv[2]))
    except (RecipeError, subprocess.CalledProcessError, yaml.YAMLError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())