#!/usr/bin/bash
set -euo pipefail

# Settings -> About this System reads /etc/xdg/kcm-about-distrorc, and Aurora
# ships that file naming itself: Name=Aurora, LogoPath=system-logo.png and no
# version at all.
#
# The version is taken from the image's own /usr/lib/os-release rather than
# written into the file here, because this recipe follows Aurora's latest
# channel: the day the base moves to Fedora 46, a hard-coded "45" would be a
# lie in the About page. VERSION_ID is the number alone; the full build string
# (latest-45.20261204.1) is what `ostree` and fastfetch show.

. /usr/lib/os-release

if [[ -z "${VERSION_ID:-}" ]]; then
    echo "configure-about: /usr/lib/os-release has no VERSION_ID" >&2
    exit 1
fi

install -d -m 755 /etc/xdg
cat >/etc/xdg/kcm-about-distrorc <<EOF
[General]
Name=Borealis
Version=${VERSION_ID}
LogoPath=/usr/share/pixmaps/system-logo.png
Website=https://github.com/floatingskies/borealis
EOF

echo "configure-about: About this System shows Borealis ${VERSION_ID}"
