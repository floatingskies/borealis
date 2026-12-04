#!/usr/bin/bash
set -euo pipefail

# Runs at build time, after the wallpapers are in the image.
#
# Job 1: point the login screen at the same wallpaper the first session gets.
# Job 2: register the Borealis collection with Plasma's wallpaper picker and
#        add the one-shot entry that applies the wallpaper to a new user once.
#
# The login screen is what this script used to get wrong. The old version
# truncated /etc/plasmalogin.conf and wrote a single [Greeter] group into it.
# Plasma Login Manager (Fedora 44's default login manager) keeps its greeter
# theme, session and user settings in that file, so the greeter came up with no
# theme at all: a black screen, with no way to log in. This version writes a
# drop-in under /etc/plasmalogin.conf.d/ and only ever *appends* to the packaged
# file, so every setting Fedora ships survives.

wallpaper_name="${UBLUE_WALLPAPER:?UBLUE_WALLPAPER env var is required}"
wallpaper_dir=/usr/share/backgrounds/Borealis

wallpaper="$(find "$wallpaper_dir" -maxdepth 1 -type f -iname "$wallpaper_name" -print -quit)"
if [[ -z "$wallpaper" ]]; then
    echo "error: '$wallpaper_name' is not in $wallpaper_dir" >&2
    exit 1
fi

# Plasma only lists wallpapers that are packaged as
# /usr/share/wallpapers/<Collection>/<Id>/ with a metadata.json, so one package
# is generated per image instead of dumping loose files into the picker.
"$(dirname "${BASH_SOURCE[0]}")/register-plasma-wallpapers.sh" "$wallpaper_dir" borealis

# One KConfig snippet, used for both the drop-in and the fallback append. The
# greeter runs as the plasmalogin user before anybody logs in, so it reads the
# image straight from /usr/share/backgrounds, which is world readable, rather
# than a per-user copy it could not reach.
greeter_config="$(
    printf '[Greeter]\n'
    printf 'WallpaperPluginId=org.kde.image\n'
    printf '\n'
    printf '[Greeter][Wallpaper][org.kde.image][General]\n'
    printf 'Image=file://%s\n' "$wallpaper"
)"

# Marks the append below so a rebuild never stacks a second copy.
marker='# Borealis login wallpaper (drop-in is authoritative, this is the fallback)'

if [[ -f /etc/plasmalogin.conf || -d /usr/lib/plasmalogin ]]; then
    install -d -m 755 /etc/plasmalogin.conf.d
    printf '%s\n' "$greeter_config" > /etc/plasmalogin.conf.d/60-borealis-wallpaper.conf

    # Releases that ignore the drop-in directory still read the main file.
    # Appending (never truncating) keeps the packaged greeter theme and
    # session, and KConfig takes the last value given for a repeated key.
    if [[ -f /etc/plasmalogin.conf ]] && ! grep -qxF "$marker" /etc/plasmalogin.conf; then
        printf '\n%s\n%s\n' "$marker" "$greeter_config" >>/etc/plasmalogin.conf
    fi
else
    echo "configure-plasma: no Plasma Login Manager in this image, leaving the greeter alone"
fi

# First login only: Plasma has no system-wide default wallpaper key, so a
# one-shot autostart entry applies it and drops a marker in the user's config
# directory. A wallpaper the user picks afterwards stays picked.
install -d -m 755 /usr/libexec/borealis
chmod 755 /usr/libexec/borealis/first-login-wallpaper.sh
cat >/etc/xdg/autostart/borealis-wallpaper.desktop <<EOF
[Desktop Entry]
Type=Application
Name=Borealis default wallpaper
Comment=Apply the Borealis wallpaper on the first Plasma login, then never again
Exec=/usr/libexec/borealis/first-login-wallpaper.sh $wallpaper
X-KDE-autostart-phase=2
OnlyShowIn=KDE;
NoDisplay=true
EOF

echo "configure-plasma: login screen and first-login wallpaper use $wallpaper"
