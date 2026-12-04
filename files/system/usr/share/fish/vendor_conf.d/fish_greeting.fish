# Borealis shows no login banner; see /etc/profile.d/ublue-motd.sh for why.
#
# fish calls this function instead of its built-in greeting, so an empty body
# suppresses Aurora's MOTD here too without touching the upstream script.
function fish_greeting
end
