#!/usr/bin/bash
set -euo pipefail

# Rebrands the ported BigLinux SDDM and Plymouth themes to Borealis.
# Invoked at RPM build time from both borealis-*-theme.spec files (path
# relative to the spec's %{_sourcedir} which is staged from this repo) and
# usable standalone against an installed system for experimentation.
#
# Usage:
#   generate-borealis-theme-assets.sh [--sddm] [--plymouth] [--destdir DIR]
#
#   --sddm       rebrand the SDDM themes (rename to "borealis", point the
#                background at the Borealis collection, swap logos/colors)
#   --plymouth   recolor + rename the plymouth animation frames
#   --destdir    buildroot prefix (default / for standalone use)
#
# BRANDING SOURCES (all baked into the image, nothing downloaded):
#   background  /usr/share/backgrounds/Borealis/borealis-snow-forest.jpg
#               (the same artwork plasmalogin.conf and the desktop default
#               already use, so boot -> login -> desktop feels continuous)
#   logo        /usr/share/pixmaps/system-logo.png (Borealis distributor logo
#               shipped by system-files.yml)
#   accent      Borealis blue #1d6fb8-ish (matches ANSI_COLOR in os-release)

sddm=0
plymouth=0
destdir=/
while (($#)); do
    case "$1" in
        --sddm) sddm=1 ;;
        --plymouth) plymouth=1 ;;
        --destdir) destdir="$2"; shift ;;
        *) echo "usage: $0 [--sddm] [--plymouth] [--destdir DIR]" >&2; exit 1 ;;
    esac
    shift
done
# Default: do both.
if ((sddm == 0 && plymouth == 0)); then sddm=1; plymouth=1; fi

bg="$destdir/usr/share/backgrounds/Borealis/borealis-snow-forest.jpg"
logo="$destdir/usr/share/pixmaps/system-logo.png"

# ----- SDDM ----------------------------------------------------------------
if ((sddm)); then
    themes_root="$destdir/usr/share/sddm/themes"
    if [[ ! -d "$themes_root/biglinux-image" ]]; then
        echo "error: upstream sddm themes not found under $themes_root" \
             "(run from the borealis-sddm-theme spec or install first)" >&2
        exit 1
    fi
    if [[ ! -f "$bg" ]]; then
        echo "error: Borealis background missing: $bg" >&2
        exit 1
    fi

    # The canonical theme is the rebranded copy of biglinux-image (the
    # upstream default look). The other variants stay Big-named but also get
    # the Borealis background, so no variant can flash Big artwork.
    rm -rf "$themes_root/borealis"
    cp -a "$themes_root/biglinux-image" "$themes_root/borealis"

    # Background: upstream theme.conf points at a Big wallpaper; replace it.
    sddm_wall="$destdir/usr/share/sddm/wallpaper/image.png"
    mkdir -p "$(dirname "$sddm_wall")"
    if command -v magick >/dev/null 2>&1; then
        magick "$bg" -resize '1920x1080^' -gravity center -extent 1920x1080 "$sddm_wall"
    elif command -v convert >/dev/null 2>&1; then
        convert "$bg" -resize '1920x1080^' -gravity center -extent 1920x1080 "$sddm_wall"
    else
        cp "$bg" "$sddm_wall"
    fi

    # theme.conf: Borealis identity + dark-friendly colors.
    cat > "$themes_root/borealis/theme.conf" <<'EOF'
[General]
type=image
color=#1a1d29
highlight_color=#1d6fb8
selected_color=#1d6fb8
selected_fg_color=#ffffff
fontSize=11
font="Intel One Mono"
auto_background=/usr/share/sddm/wallpaper/image.png
EOF

    # metadata.desktop: rename the theme.
    sed -i \
        -e 's/^Name=.*/Name=Borealis/' \
        -e 's/^Description=.*/Description=Borealis login (BigLinux theme engine)/' \
        -e 's/^Author=.*/Author=Borealis (theme engine by BigLinux)/' \
        -e 's/^Theme-Id=.*/Theme-Id=borealis/' \
        "$themes_root/borealis/metadata.desktop"

    # Logo swap wherever the QML references a Big logo asset.
    if [[ -f "$logo" ]]; then
        find "$themes_root" -type f \( -name '*.qml' -o -name '*.conf' \) -exec sed -i \
            -e 's|logo[^"]*\.png|/usr/share/pixmaps/system-logo.png|g' \
            {} + 2>/dev/null || true
    fi

    # Strip any remaining "BigLinux" welcome strings in user-visible QML.
    find "$themes_root/borealis" -type f -name '*.qml' -exec sed -i \
        -e 's/BigLinux/Borealis/g' \
        {} + 2>/dev/null || true

    echo "SDDM rebranded: theme 'borealis' active (background from Borealis collection)"
fi

# ----- Plymouth -------------------------------------------------------------
if ((plymouth)); then
    theme_dir="$destdir/usr/share/plymouth/themes"
    src="$theme_dir/biglinux"
    dst="$theme_dir/borealis"
    if [[ ! -f "$src/animated-boot.script" ]]; then
        echo "error: upstream plymouth theme not found under $src" \
             "(run from the borealis-plymouth-theme spec or install first)" >&2
        exit 1
    fi

    rm -rf "$dst"
    mv "$src" "$dst"
    mv "$dst/biglinux.plymouth" "$dst/borealis.plymouth"

    # Theme descriptor: rename + keep the script engine wiring.
    sed -i \
        -e 's/^Name=.*/Name=borealis/' \
        -e 's/^Description=.*/Borealis boot animation/' \
        -e "s|themes/biglinux/|themes/borealis/|g" \
        "$dst/borealis.plymouth"

    # Recolor BigLinux brand colors in the frame PNGs to Borealis blue.
    # Verified upstream frame palette (histogram of the 800x648 frames):
    # transparent background plus three accent colors —
    #   #2D85C6 (Big blue), #04BACC (cyan), #1A9EC9 (mid blue)
    # all remapped to the Borealis accent #1C6EB8; anti-aliased variants
    # are caught by the 12% fuzz. Animation mechanics are untouched.
    if command -v magick >/dev/null 2>&1; then conv=magick
    elif command -v convert >/dev/null 2>&1; then conv=convert
    else
        echo "error: ImageMagick (magick/convert) required to recolor frames" >&2
        exit 1
    fi
    find "$dst/animation" -type f -name '*.png' | while read -r frame; do
        "$conv" "$frame" \
            -fill '#1C6EB8' -fuzz 12% -opaque '#2D85C6' \
            -fill '#1C6EB8' -fuzz 12% -opaque '#04BACC' \
            -fill '#1C6EB8' -fuzz 12% -opaque '#1A9EC9' \
            "$frame"
    done

    echo "Plymouth rebranded: theme 'borealis' (frames recolored)"
fi
