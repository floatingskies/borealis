#!/usr/bin/env python3
"""
Sync flatpaks/modules/mpv.yml into the converter manifests.

flatpak-builder 1.4.10 supports neither a module-level `patches:` key nor a
manifest-level `includes:` list. Both are accepted by the YAML parser, both
produce only a "Unknown property ... for type BuilderManifest" warning, and both
leave the app silently unpatched / unbuilt. So the module cannot be shared by
reference; it has to be inlined.

flatpaks/modules/mpv.yml stays the single source of truth and this script
inlines it, so the two copies cannot drift. Run it after editing the module:

    python3 flatpaks/modules/sync-mpv.py
"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent      # flatpaks/
SOURCE = ROOT / "modules" / "mpv.yml"
TARGETS = [
    ROOT / "br.com.biglinux.audio.converter.yml",
    ROOT / "br.com.biglinux.converter.yml",
]
MARKER = "  # >>> BEGIN inlined from flatpaks/modules/mpv.yml"
END = "  # <<< END inlined from flatpaks/modules/mpv.yml"

# The module body, dedented from the top-level "modules:" list into a list that
# sits at the same indent as the target manifest's own modules.
def module_body() -> str:
    import yaml

    data = yaml.safe_load(SOURCE.read_text())
    mods = data["modules"]
    names = [m.get("name") for m in mods]
    if "mpv" not in names:
        sys.exit(f"flatpaks/modules/mpv.yml has no module named 'mpv' (found {names})")
    # The whole set is inlined, in order, because they are a dependency chain:
    # mpv links both libass and libplacebo, and libplacebo comes before mpv.
    text = yaml.safe_dump(mods, sort_keys=False, default_flow_style=False, width=100)
    # Source paths are relative to this file's own directory
    # (flatpaks/modules/), but the inlined copy lives in flatpaks/ itself, so
    # "../patches/..." has to lose a level or flatpak-builder looks for
    # flatpaks/../patches and fails with "Can't find file at (null)".
    text = text.replace("path: ../patches/", "path: patches/")
    return text.rstrip("\n")


def indent(block: str) -> str:
    """Indent a dumped list to sit as a sibling of the manifest's own modules.

    Two spaces, not four: `modules:` is a top-level key, so its sequence items
    are at 2. Over-indenting makes the list a nested block and the whole
    manifest stops parsing.
    """
    return "\n".join(("  " + l) if l.strip() else l for l in block.split("\n"))


def main() -> int:
    if not SOURCE.exists():
        sys.exit(f"missing {SOURCE}")
    body = indent(module_body())

    for target in TARGETS:
        if not target.exists():
            sys.exit(f"missing {target}")
        text = target.read_text()

        # Drop any previous inlined copy, and any leftover includes: key.
        if MARKER in text:
            head, _, rest = text.partition(MARKER)
            _, _, tail = rest.partition(END)
            text = head + tail
        text = "\n".join(
            l for l in text.split("\n")
            if not l.startswith("includes:")
            and l.strip() != "- modules/mpv.yml"
            and not l.strip().startswith("# libmpv for the preview")
        )
        text = re_sub_once_blank(text)

        # Put it first in the modules list, so libmpv exists before anything
        # links against it.
        anchor = "modules:\n"
        idx = text.index(anchor) + len(anchor)
        block = f"{MARKER}\n{body}\n{END}\n\n"
        text = text[:idx] + block + text[idx:]
        target.write_text(text)
        print(f"synced {target.name}")
    return 0


def re_sub_once_blank(text: str) -> str:
    """Collapse the blank lines left where includes: used to be."""
    out = []
    for line in text.split("\n"):
        if not line.strip() and out and not out[-1].strip():
            continue
        out.append(line)
    return "\n".join(out)


if __name__ == "__main__":
    raise SystemExit(main())
