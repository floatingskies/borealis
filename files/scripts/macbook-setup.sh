#!/usr/bin/bash
set -euo pipefail

# Intel MacBook Air (2012-2017) extras that Universal Blue's akmods do not
# cover. The Broadcom Wi-Fi driver (wl) comes from the akmods module in
# features/macbook.yml; this script handles the FaceTime HD camera and the two
# module quirks the panel and the codec need.
#
# The camera akmod is not part of ublue-os/akmods, so it is compiled here
# against the kernel the image ships, with akmods doing the build as its own
# user. Installing it with -tsflags=noscripts keeps the package's %post from
# running akmodsbuild as root: akmodsbuild refuses to run as root and dnf5
# treats the failed scriptlet as a failed transaction. The old version worked
# around that by hiding OSTREE_VERSION from /etc/os-release for the duration of
# the install; that hack is gone, the scriptlets are simply not run.

fedora_version="$(rpm -E %fedora)"

# akmods needs the headers of the kernel that ships in the image.
dnf install -y akmods kmodtool kernel-devel-matched

if ! dnf install -y --setopt=tsflags=noscripts akmod-facetimehd; then
    # Universal Blue images already carry RPM Fusion; adding it is only a
    # fallback for a base that does not.
    dnf install -y \
        "https://mirrors.rpmfusion.org/free/fedora/rpmfusion-free-release-${fedora_version}.noarch.rpm" \
        "https://mirrors.rpmfusion.org/nonfree/fedora/rpmfusion-nonfree-release-${fedora_version}.noarch.rpm"
    dnf install -y --setopt=tsflags=noscripts akmod-facetimehd ||
        echo "warning: akmod-facetimehd is not available for Fedora ${fedora_version}; the camera is skipped"
fi

# A missing camera driver must not fail the image, so only build when the akmod
# sources actually landed.
if [[ -f /usr/src/akmods/facetimehd-kmod.spec ]]; then
    mkdir -p /run/akmods
    shopt -s nullglob
    kernels=(/usr/lib/modules/*)
    shopt -u nullglob
    if (( ${#kernels[@]} == 0 )); then
        echo "error: no kernel found under /usr/lib/modules" >&2
        exit 1
    fi
    for kernel in "${kernels[@]}"; do
        kernel_version="$(basename "$kernel")"
        akmods --force --kernels "$kernel_version" --kmod facetimehd ||
            echo "warning: could not build the FaceTime HD driver for ${kernel_version}"
    done
    rm -rf /run/akmods
fi

# applesmc and bcm5974 drive the fans, the backlight and the trackpad; loading
# them explicitly keeps the machine usable even when udev misses them.
cat >/etc/modules-load.d/borealis-macbook.conf <<'EOF'
applesmc
bcm5974
EOF

# The codec clicks and pops on these machines when it is power saved.
cat >/etc/modprobe.d/borealis-macbook.conf <<'EOF'
options snd_hda_intel power_save=0
EOF

echo "macbook: camera driver and module quirks applied"
