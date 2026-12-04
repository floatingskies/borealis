#!/usr/bin/env bash

# Borealis shows no login banner.
#
# Aurora prints /usr/share/ublue-os/motd/template.md through `ublue-motd` (glow
# plus envsubst) from this profile.d hook, and the fish greeting in
# /usr/share/fish/vendor_conf.d/fish_greeting.fish does the same. Both are
# overridden here with an empty hook rather than deleted, so the upstream files
# stay in the image for anyone who wants them back: `ublue-motd` still prints the
# banner when it is run by hand.
#
# The branding that used to be in the banner is in `fastfetch` now, which every
# interactive shell runs anyway (see /usr/share/ublue-os/fastfetch.jsonc).
