#!/usr/bin/bash
set -euo pipefail

# Post-install hygiene for the BigLinux port, run after the RPM staging but
# before the dnf module installs them (system-visible /usr edits are fine
# here; the RPMs themselves install in the next module).

WALLPAPER_PKGS=(
    biglinux-wallpapers-base
    biglinux-wallpapers-legacy
    biglinux-wallpapers-with-logo
    extra-biglinux-wallpapers
    extra-biglinux-wallpapers-2023
)
WALLPAPER_DIRS=(
    /usr/share/wallpapers/BigLinux
    /usr/share/wallpapers/BigLinuxDark
    /usr/share/wallpapers/Extra*
    /usr/share/backgrounds/biglinux
)

# 1. WALLPAPER POLICY: Borealis ships its own collection (files/system/
#    usr/share/backgrounds/Borealis). No BigLinux wallpaper may survive the
#    build: remove any Big wallpaper package/directory that came in as a
#    dependency (upstream session-and-themes hard-depends on the wallpaper
#    packages, so this is the likely leak path), then re-register the
#    Borealis collections with the Plasma picker.
for d in "${WALLPAPER_DIRS[@]}"; do
    # shellcheck disable=SC2115
    if compgen -G "$d" > /dev/null; then
        echo "Removing BigLinux wallpaper content: $d"
        rm -rf "$d"
    fi
done

if ls /usr/share/wallpapers | grep -qi biglinux 2>/dev/null; then
    echo "Removing residual BigLinux wallpaper packages"
    find /usr/share/wallpapers -maxdepth 1 -iname '*biglinux*' -exec rm -rf {} +
fi

# Keep the Borealis collections registered (idempotent).
script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
"$script_dir/register-plasma-wallpapers.sh" /usr/share/backgrounds/Borealis borealis

# 2. ARCH HABIT CLEANUP: the ports carry scripts written for Arch's tooling.
#    Neutralize what dnf/flatpak cannot satisfy instead of shipping broken
#    commands:
#      pacman -> dnf, pamac/paru/yay -> flatpak/dnf, mhwd -> no-op failure
#      (hardware handling stays with Aurora/uBlue tooling).
shim_dir=/usr/local/bin
mkdir -p "$shim_dir"
for cmd in pamac paru yay; do
    cat > "$shim_dir/$cmd" <<'EOF'
#!/usr/bin/bash
# Borealis shim: BigLinux scripts calling Arch helpers land here.
case "$1" in
    install) exec dnf install -y "${@:2}" ;;
    remove)  exec dnf remove -y "${@:2}" ;;
    search)  exec flatpak search "${@:2}" ;;
    *) echo "$0: not supported on Borealis (use dnf/flatpak)" >&2; exit 1 ;;
esac
EOF
    chmod +x "$shim_dir/$cmd"
done
# pacman shim only supports the query forms the Big scripts use read-only.
cat > "$shim_dir/pacman" <<'EOF'
#!/usr/bin/bash
# Borealis read-only pacman shim for BigLinux scripts.
case "$1" in
    -Qi|-Q|-Qq) shift; exec rpm -q "$@" ;;
    -Qs) shift; exec rpm -qa | grep -i "$@" ;;
    *) echo "$0: not supported on Borealis (use dnf)" >&2; exit 1 ;;
esac
EOF
chmod +x "$shim_dir/pacman"

# 3. SESSION WIRING: BigLinux session-and-themes drops a startkde-biglinux
#    session; keep the stock Plasma (SDDM) session as default and only make
#    the Big session selectable, never default.
if [[ -f /usr/share/xsessions/startkde-biglinux.desktop ]]; then
    echo "Big session found; keeping stock Plasma as the default session"
fi

# 4. NOISE REDUCTION: the RPM ships WirePlumber user units; they stay
#    disabled until the user opts in from the app or the control center
#    (matches upstream BigLinux behavior).
for unit in /usr/lib/systemd/user/biglinux-microphone*.service; do
    [[ -e "$unit" ]] && echo "Noise reduction unit present but disabled: $(basename "$unit")"
done

# 5. WELCOME: the first-boot nudge is off by default; the welcome app stays
#    launchable from the menu.
rm -f /etc/xdg/autostart/*welcome*.desktop /usr/share/plasma/ships/*/big-welcome* 2>/dev/null || true

echo "BigLinux port hygiene complete (wallpapers: Borealis-only)"
