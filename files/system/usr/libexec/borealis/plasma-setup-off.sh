#!/usr/bin/bash
set -euo pipefail

# Aurora ships KDE's Plasma Setup, the first-run wizard ("Make Plasma yours").
# plasma-setup.service runs /usr/libexec/plasma-setup-bootutil before the login
# manager on every boot until /etc/plasma-setup-done exists, and bootutil's job
# is to autologin the static `plasma-setup` user into the wizard:
#
#   [Autologin]
#   User=plasma-setup
#   Session=plasma
#
# which it writes to /etc/plasmalogin.conf.d/99-plasma-setup.conf (and to the
# SDDM equivalent for images that still use SDDM). On a machine that rebased
# onto Borealis that account has no shadow entry, so the autologin fails on
# every single boot:
#
#   unix_chkpwd: could not obtain user info (plasma-setup)
#   [PAM] acctMgmt: Authentication service cannot retrieve authentication info
#   Autologin failed!
#
# and the login manager falls back to the greeter. Now that greeter-shadow.sh
# repairs the greeter's own shadow entry the autologin would get further than
# that and land in the wizard instead: an out-of-box setup screen in front of a
# machine whose user already exists.
#
# The wizard's own idea of "done" is the flag file, so create it and remove the
# autologin configuration it left behind. Plasma Setup stays installed and stays
# in the application menu; this only keeps it off the boot.

flag=/etc/plasma-setup-done

if [[ ! -e "$flag" ]]; then
    : >"$flag"
    chmod 644 "$flag"
    echo "plasma-setup-off: created ${flag}"
fi

for conf in /etc/plasmalogin.conf.d/99-plasma-setup.conf /etc/sddm.conf.d/99-plasma-setup.conf; do
    [[ -e "$conf" ]] || continue

    # Only ever remove bootutil's own file: anything else at those paths is
    # somebody's configuration and not this script's to delete.
    if grep -qx 'User=plasma-setup' "$conf"; then
        rm -f -- "$conf"
        echo "plasma-setup-off: removed the ${conf} autologin"
    fi
done
