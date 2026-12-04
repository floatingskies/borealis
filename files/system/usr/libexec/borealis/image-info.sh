#!/usr/bin/bash
set -euo pipefail

# What fastfetch prints as the image name.
#
# The stock /usr/bin/ublue-image-info.sh reads "image-name" out of
# /usr/share/ublue-os/image-info.json, and that file says aurora-dx because
# Aurora is the image this one is built on top of. The same file is what uupd
# and the rest of the Universal Blue tooling read, so rewriting it to claim
# another repository is how an image stops being updatable; the name this image
# shows in the shell is this script's job instead.
#
# The tag and the signed/unsigned marker are still the real values: image-tag
# from the same file, and the marker from whether the booted deployment is a
# signed one.

info=/usr/share/ublue-os/image-info.json

tag="$(jq -r '.["image-tag"] // empty' "$info" 2>/dev/null || true)"
[[ -n "$tag" ]] || tag=latest

booted="$(rpm-ostree status --booted 2>/dev/null || true)"

printf 'borealis-dx:%s' "$tag"
if [[ "$booted" == *signed* ]]; then
    printf ' 🔐'
else
    printf ' \033[5m🔓\033[0m'
fi
