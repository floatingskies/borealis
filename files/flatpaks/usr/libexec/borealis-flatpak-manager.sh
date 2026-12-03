#!/usr/bin/bash
# Installs the Borealis default Flatpaks on first boot. The live ISO boots this
# same image, so it also populates the live session and every freshly installed
# system.
#
# Configure by editing /etc/flatpak/install and /etc/flatpak/remove (one app-id
# per line; '#' comments and blank lines are ignored).
#
# A stamp is written under /var, so this runs once per image. /var is reset by
# `bootc switch` (rebase), which is intentional: after rebasing to a new base,
# the default Flatpaks are installed again automatically.
#
# Apps are installed one at a time so one bad entry (a renamed or retired
# app-id) cannot stop the rest from installing. The stamp is only written when
# every app succeeded; otherwise systemd retries the whole list in the
# background, and apps that already made it are skipped on the next run.
set -euo pipefail

INSTALL_LIST=/etc/flatpak/install
REMOVE_LIST=/etc/flatpak/remove
STAMP=/var/lib/borealis/flatpaks.done

[[ -f "${INSTALL_LIST}" ]] || {
    echo "borealis-flatpak-manager: no ${INSTALL_LIST}, nothing to do"
    exit 0
}
[[ -e "${STAMP}" ]] && exit 0

ids=()
while IFS= read -r line || [[ -n "${line}" ]]; do
    line="${line%%\#*}"
    line="${line//[[:space:]]/}"
    [[ -n "${line}" ]] && ids+=("${line}")
done < "${INSTALL_LIST}"
if [[ ${#ids[@]} -eq 0 ]]; then
    echo "borealis-flatpak-manager: ${INSTALL_LIST} has no entries, nothing to do"
    exit 0
fi

flatpak remote-add --if-not-exists --system flathub https://flathub.org/repo/flathub.flatpakrepo

# Optional convergence list: uninstall anything listed here.
if [[ -f "${REMOVE_LIST}" ]]; then
    while IFS= read -r line || [[ -n "${line}" ]]; do
        line="${line%%\#*}"
        line="${line//[[:space:]]/}"
        [[ -n "${line}" ]] && flatpak uninstall --system --noninteractive "${line}" >/dev/null 2>&1 || true
    done < "${REMOVE_LIST}"
fi

failed=()
installed=0
for id in "${ids[@]}"; do
    if flatpak info --system "${id}" >/dev/null 2>&1; then
        echo "borealis-flatpak-manager: ${id} is already installed"
        continue
    fi
    if flatpak install --system --noninteractive --assumeyes flathub "${id}"; then
        installed=$((installed + 1))
    else
        echo "borealis-flatpak-manager: failed to install ${id}" >&2
        failed+=("${id}")
    fi
done

if [[ ${#failed[@]} -gt 0 ]]; then
    echo "borealis-flatpak-manager: ${#failed[@]} app(s) failed (${failed[*]}), leaving the stamp unset so systemd retries" >&2
    exit 1
fi

mkdir -p "$(dirname "${STAMP}")"
touch "${STAMP}"
echo "borealis-flatpak-manager: installed ${installed} flatpak(s) (${STAMP})"
