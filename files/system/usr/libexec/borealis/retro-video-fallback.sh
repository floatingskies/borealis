#!/usr/bin/bash
set -euo pipefail

# Some machines have no Vulkan driver at all: old Intel iGPUs, virtual machines,
# a GPU whose driver failed to load. RetroArch's config on a fresh Flatpak can
# ask for the Vulkan driver there, and what the user gets is a black window with
# no menu and no way back - the same class of failure this image's login screen
# used to have, so it gets the same treatment: detect, adjust once, never force.
#
# Run from borealis-retro-video.desktop as the logging-in user, in the session.
# It only ever edits that user's RetroArch config, it only touches the video
# driver the config actually asks for Vulkan on, and it writes a marker so a
# later choice by the user is never overridden.
#
# RetroDECK is not covered: it needs a Vulkan-capable GPU by design. On a machine
# without one, RetroArch and EmulationStation-DE are the working front-ends.

marker="$HOME/.config/borealis-retro-video.done"
mkdir -p "${marker%/*}"
[[ -e "$marker" ]] && exit 0

cfg="$HOME/.var/app/org.libretro.RetroArch/config/retroarch/retroarch.cfg"

# A RetroArch that has never been started has no config to read yet. Leave it
# alone; the next login tries again.
[[ -f "$cfg" ]] || exit 0

shopt -s nullglob
icds=(/usr/share/vulkan/icd.d/*.json)
shopt -u nullglob

if (( ${#icds[@]} > 0 )); then
    : >"$marker"
    exit 0
fi

driver="$(sed -nE 's/^[[:space:]]*video_driver[[:space:]]*=[[:space:]]*"?([A-Za-z0-9_-]+)"?.*$/\1/p' "$cfg" | tail -n 1)"
if [[ "$driver" != "vulkan" ]]; then
    # Already on something else, whether by default or by the user's choice.
    : >"$marker"
    exit 0
fi

# Rewrite only the video_driver line, in place, so the rest of the file - all of
# the user's other settings - is untouched. The temporary file sits next to the
# config so the rename stays on the same filesystem.
tmp="$cfg.borealis-tmp"
sed -E 's/^([[:space:]]*video_driver[[:space:]]*=[[:space:]]*).*$/\1"gl"/' "$cfg" >"$tmp"
mv -f "$tmp" "$cfg"

: >"$marker"
echo "retro-video-fallback: no Vulkan driver here, RetroArch now uses the OpenGL driver"
