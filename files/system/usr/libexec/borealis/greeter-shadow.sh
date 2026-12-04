#!/usr/bin/bash
set -euo pipefail

# Plasma Login Manager runs its greeter as the static user `plasmalogin`, which
# is declared in /usr/lib/passwd (ostree's altfiles) instead of being created by
# systemd-sysusers, so nothing writes it into the mutable /etc/shadow and
# /etc/gshadow. pam_unix then cannot do account management for it, and this is
# what a "black login screen" actually looks like in the journal:
#
#   unix_chkpwd[2943]: could not obtain user info (plasmalogin)
#   systemd[1]: user@966.service: Main process exited, code=exited, status=224/PAM
#
# The greeter's own systemd --user never starts, so kwin_wayland and the greeter
# never start either: no login screen, just a black console. Nothing to do with
# theming, which is why changing the greeter's config never fixed it.
#
# Fedora ships a workaround for exactly this
# (fedora-kinoite-plasmalogin-workaround.service), but it runs once and leaves a
# stamp file in /etc behind, while bootc-sysusers-shadow-sync.service rebuilds
# /etc/shadow and /etc/gshadow from sysusers on *every* boot. On a machine that
# booted any earlier image the stamp already exists, so the workaround is
# skipped ("unmet condition check ConditionPathExists") and the entry never comes
# back. This script runs after that sync and before the display manager, every
# boot, and only appends a line that is missing: it never rewrites, reorders or
# removes an existing entry, so a real password set on any account survives.
#
# `!*` is a locked password. The greeter logs in through pam_permit and never
# with a password, so a locked hash is exactly right and the account stays
# unusable for an interactive login.
#
# `plasma-setup` (Aurora's first-run wizard) has the same missing entry and is
# deliberately not fixed here: its autologin failing only costs an error line,
# the login manager falls back to the greeter, and repairing it would start
# Aurora's out-of-box wizard on machines that already have a user.

add_missing() {
    local file="$1" user="$2" entry="$3"

    if [[ ! -e "$file" ]]; then
        # Never create a credentials file with the default umask.
        ( umask 077; : >"$file" )
        chmod 000 "$file"
    fi

    if grep -q "^${user}:" "$file"; then
        return 0
    fi

    printf '%s\n' "$entry" >>"$file"
    echo "greeter-shadow: added the ${user} entry to ${file}"
}

add_missing /etc/shadow plasmalogin 'plasmalogin:!*:::::::'
add_missing /etc/gshadow plasmalogin 'plasmalogin:!*::'
