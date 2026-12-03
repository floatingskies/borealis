#!/usr/bin/bash
set -euo pipefail

# Sets the default Plasma wallpaper (the one seen on the live ISO and on each
# new user's first login) and points the login screen at the same image, so the
# greeter and the first desktop frame share one artwork. The filename to look
# up (under /usr/share/backgrounds) comes from the UBLUE_WALLPAPER env var set
# in the recipe.
#
# KDE/Plasma has no system-wide "default wallpaper" key like GNOME's gschema:
# each user's wallpaper lives in their own plasma config, generated at first
# login. So a one-shot per-user autostart entry applies the wallpaper exactly
# once (on the live session and on each user's first login), then never again,
# so users can change it afterwards without it being reset. The login screen
# (Plasma Login Manager on Fedora 44+) reads its wallpaper from
# /etc/plasmalogin.conf instead, which this script writes below.

wallpaper="${UBLUE_WALLPAPER:?UBLUE_WALLPAPER env var is required}"
wall="$(find /usr/share/backgrounds -type f -path '*/Borealis/*' -iname "${wallpaper}" -print -quit 2>/dev/null || true)"
if [[ -z "${wall}" ]]; then
    echo "error: wallpaper '${wallpaper}' not found under /usr/share/backgrounds" >&2
    exit 1
fi

# Login screen: /usr/share/backgrounds is world readable, so the plasmalogin
# system user can load the same flat image file the desktop uses. Using the
# file path (instead of a registered wallpaper package id) means the two can
# never drift apart.
mkdir -p /etc
{
    printf '[Greeter]\n'
    printf 'WallpaperPluginId=org.kde.image\n\n'
    printf '[Greeter][Wallpaper][org.kde.image][General]\n'
    printf 'Image=file://%s\n' "${wall}"
} > /etc/plasmalogin.conf

# First-login wallpaper: a one-shot autostart entry. The path is embedded with
# %q so spaces or shell metacharacters in it stay a single argument.
install -d /usr/libexec/borealis
{
    printf '#!/usr/bin/bash\n'
    printf 'set -euo pipefail\n'
    printf 'marker="$HOME/.config/borealis-wallpaper.done"\n'
    printf '[ -e "$marker" ] && exit 0\n'
    printf 'command -v plasma-apply-wallpaperimage >/dev/null 2>&1 || exit 0\n'
    printf 'plasma-apply-wallpaperimage %q >/dev/null 2>&1 || true\n' "${wall}"
    printf ': > "$marker"\n'
} > /usr/libexec/borealis/set-plasma-wallpaper.sh
chmod 755 /usr/libexec/borealis/set-plasma-wallpaper.sh

mkdir -p /etc/xdg/autostart
cat > /etc/xdg/autostart/borealis-wallpaper.desktop <<'EOF'
[Desktop Entry]
Type=Application
Name=Borealis default wallpaper
Exec=/usr/libexec/borealis/set-plasma-wallpaper.sh
X-KDE-autostart-phase=2
OnlyShowIn=KDE;
EOF

echo "Default wallpaper ${wall} set for the login screen and the first Plasma session"
