#!/usr/bin/bash
set -euo pipefail

# Fetches the BigLinux RPM ports built by the "BigLinux RPM Builds" workflow
# from this repository's rpm-packages branch into files/dnf/, the directory
# the BlueBuild dnf module resolves bare *.rpm entries against. The publish
# job of that workflow normalizes every RPM to its package name
# (bigbashview.rpm, ...), so this stays a dumb fetch.
#
# Every RPM listed in recipes/features/biglinux.yml must be present
# afterwards, otherwise this fails loudly (see the repo's build rules).
#
# Override for local testing:
#   BIGLINUX_RPM_SOURCE=/path/to/dir ./fetch-biglinux-rpms.sh

DEST="/buildcontext/files/dnf"
BASE="https://raw.githubusercontent.com/floatingskies/borealis/rpm-packages/rpms"
PACKAGES=(
    bigsudo
    geticons
    bbv-webpy
    bbv-framework
    bigbashview
    bigcontrolcenter
    bigfetch
    big-store
    noise-reduction-pipewire
    noise-ladspa-filters
    biglinux-themes
    bigicons-papient
    biglinux-icons-material
    biglinux-plasma-applets
    biglinux-extra-apps
    big-multimedia-tools
    borealis-sddm-theme
    borealis-plymouth-theme
)

mkdir -p "$DEST"

if [[ -n "${BIGLINUX_RPM_SOURCE:-}" ]]; then
    echo "Copying BigLinux RPMs from $BIGLINUX_RPM_SOURCE"
    for pkg in "${PACKAGES[@]}"; do
        cp -f "$BIGLINUX_RPM_SOURCE/${pkg}.rpm" "$DEST/"
    done
else
    for pkg in "${PACKAGES[@]}"; do
        echo "Fetching $pkg ..."
        curl -fsSL --retry 3 "$BASE/${pkg}.rpm" -o "$DEST/${pkg}.rpm"
    done
fi

missing=()
for pkg in "${PACKAGES[@]}"; do
    [[ -s "$DEST/${pkg}.rpm" ]] || missing+=("$pkg")
done
if ((${#missing[@]})); then
    echo "error: missing BigLinux RPMs (has the 'BigLinux RPM Builds' workflow" \
         "run successfully?): ${missing[*]}" >&2
    exit 1
fi

echo "Staged ${#PACKAGES[@]} BigLinux RPMs into $DEST"
