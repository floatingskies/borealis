#!/usr/bin/bash
# Runs as the user at each login (via /etc/xdg/autostart). If the first-boot
# Flatpak install has completed, tells the user their default apps are ready —
# once per user (marker under ~/.config), so it never nags on later logins.
# If the install is still running, this exits silently and a later login
# notifies. Autostart is asynchronous, so nothing ever blocks the session.
set -euo pipefail

marker="${HOME}/.config/borealis-flatpaks-notified"
[[ -e "${marker}" ]] && exit 0
[[ -e /var/lib/borealis/flatpaks.done ]] || exit 0

# Count the entries the first-boot manager installs, so the message stays true
# when the list changes and never names an app that is no longer in it.
count=0
if [[ -r /etc/flatpak/install ]]; then
    while IFS= read -r line || [[ -n "${line}" ]]; do
        line="${line%%#*}"
        line="${line//[[:space:]]/}"
        [[ -n "${line}" ]] && count=$((count + 1))
    done < /etc/flatpak/install
fi

if ((count > 0)); then
    body="Your ${count} default apps finished installing — they are in the app menu."
else
    body="Your default apps finished installing — they are in the app menu."
fi

# Let the session bus settle before calling notify-send.
sleep 3
if command -v notify-send >/dev/null 2>&1; then
    notify-send -a Borealis "Borealis apps installed" "${body}" || true
fi
: > "${marker}"
