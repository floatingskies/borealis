#!/usr/bin/env bash

# ublue's /etc/profile.d/brew.sh, with one condition added at the front:
# Homebrew only goes on the PATH of an interactive, non-root shell.
#
# The login manager starts a session with a non-interactive login shell as
# xdm_t, and this file used to call `brew` there. The prefix lives under a
# user's home, so that call is an SELinux denial on every login, in the journal
# as:
#
#   AVC denied { execute } ... comm="wayland-session" name="brew" ...
#     scontext=...:xdm_t ... tcontext=...:user_home_t ... permissive=0
#
# A login shell that is not going to be typed into has no use for Homebrew, and
# root has no use for a per-user prefix at all. `$-` contains `i` only in an
# interactive shell.
#
# The body below the condition is upstream's own, and so is its reasoning: the
# system binaries stay ahead of Homebrew's, which is why it greps PATH out of
# `brew shellenv` and appends the prefix itself instead of prepending it. Only
# the PATH test is spelled differently: a literal substring test, where upstream
# compares against a regex that is quoted and so never matches (and against a
# path without the dot).
if [[ $- == *i* ]] &&
    [[ "$(/usr/bin/id -u)" != 0 ]] &&
    [[ -z "${HOMEBREW_PREFIX:-}" ]] &&
    [[ -d /home/linuxbrew/.linuxbrew ]] &&
    [[ "$PATH" != *"/home/linuxbrew/.linuxbrew"* ]]; then
  eval "$(/home/linuxbrew/.linuxbrew/bin/brew shellenv | grep -Ev '\bPATH=')"
  HOMEBREW_PREFIX="${HOMEBREW_PREFIX:-/home/linuxbrew/.linuxbrew}"
  export PATH="${PATH}:${HOMEBREW_PREFIX}/bin:${HOMEBREW_PREFIX}/sbin"
fi
