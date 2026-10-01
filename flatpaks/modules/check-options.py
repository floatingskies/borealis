#!/usr/bin/env python3
"""
Check every -D option in flatpaks/modules/*.yml against the meson.options of
the project it belongs to.

meson only reports a bad option name or a bad value type once it is already
inside a build, so each mistake costs a full module build. All three of the
modules here were written from guesswork at least once and every guess was
wrong in a different way:

  * mpv  -Dsix=disabled          -> the option is called sixel
  * mpv  -Dcplugins=false        -> it is a feature, not a boolean
  * mpv  -Dmanpage-build=false   -> also a feature
  * libass -Dharfbuzz=disabled   -> freetype and harfbuzz are unconditional
                                   dependencies of libass, not options
  * libplacebo -Ddxgi=disabled   -> does not exist at all

So: run this before building.

Usage:
    python3 flatpaks/modules/check-options.py <src-root> [<src-root> ...]

where each <src-root> is a directory containing meson.options or
meson_options.txt, and is named after the module it configures.
"""
import pathlib
import re
import sys

import yaml

HERE = pathlib.Path(__file__).resolve().parent
MODULES = sorted(HERE.glob("*.yml"))
# meson built-ins, valid everywhere and declared in no meson_options file.
BUILTIN = {"default_library"}
OPTION_RE = re.compile(r"option\(\s*'([a-z0-9_-]+)'\s*,\s*type:\s*'([a-z]+)'", re.M)
FLAG_RE = re.compile(r"^\s*(?:-\s*)?-D([a-z0-9_-]+)=(\S+)\s*$", re.M)


def declared_options(root: pathlib.Path) -> dict[str, str] | None:
    for name in ("meson.options", "meson_options.txt"):
        path = root / name
        if path.exists():
            return dict(OPTION_RE.findall(path.read_text()))
    return None


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2

    roots = [pathlib.Path(a) for a in sys.argv[1:]]
    problems: list[str] = []
    checked = 0

    for manifest in MODULES:
        data = yaml.safe_load(manifest.read_text())
        for mod in data.get("modules", []):
            name = mod.get("name")
            opts = mod.get("config-opts", [])
            if not opts:
                continue
            # A source directory is named <module>-<version>, e.g.
            # libass-0.17.5 for the module named libass, so match the prefix
            # rather than the suffix.
            root = next((r for r in roots if r.name == name or r.name.startswith(name + "-")), None)
            if root is None or not declared_options(root):
                print(f"  {manifest.name}/{name}: no source tree given, not checked")
                continue
            declared = declared_options(root)
            for flag in FLAG_RE.findall("\n".join(opts)):
                key, value = flag
                if key in BUILTIN:
                    continue
                checked += 1
                if key not in declared:
                    problems.append(f"{name}: unknown option -{key}")
                    continue
                otype = declared[key]
                if otype == "boolean" and value not in ("true", "false"):
                    problems.append(f"{name}: -{key}={value} is a boolean, use true/false")
                elif otype == "feature" and value not in ("enabled", "disabled", "auto"):
                    problems.append(
                        f"{name}: -{key}={value} is a feature, use enabled/disabled/auto"
                    )
                elif otype == "string" and value in ("enabled", "disabled", "auto", "true", "false"):
                    problems.append(
                        f"{name}: -{key}={value} is a string (a path), not a state"
                    )
            print(f"  {manifest.name}/{name}: {len(opts)} options vs {len(declared)} declared")

    print(f"checked {checked} flags")
    for p in problems:
        print("  ERROR", p)
    if problems:
        return 1
    print("  all option names and value types are valid")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
