# Template for biglinux/bigsudo.
#
# Verified via the repo tarball (codeload master — this repo still uses the
# master branch): shell scripts under bigsudo/usr/bin/ (bigsudo, gksu,
# gksu-base, ...), plus a DEBIAN/control in-repo. No deps.
# bigsudo wraps sudo/polkit prompts for BigBashView apps (the KDE-friendly
# privilege helper the Big tools call instead of raw sudo).
Name:           bigsudo
Version:        7.0.1
Release:        1%{?dist}
Summary:        KDE-friendly sudo wrapper used by the Big tools

License:        GPL-3.0-or-later
URL:            https://github.com/biglinux/bigsudo
# master branch: verified 2026-09-30
Source0:        %{url}/archive/refs/heads/master.tar.gz
BuildArch:      noarch

Requires:       sudo
Requires:       polkit
Requires:       kdialog

%description
The BigLinux privilege helper: wraps sudo/polkit interactions with KDE
dialogs so BigBashView applications can elevate cleanly. Provides the
bigsudo, gksu and gksu-base commands.

%prep
%setup -q -c

%install
cp -a %{_builddir}/*/bigsudo/usr/. %{buildroot}%{_prefix}/

%files
%{_bindir}/bigsudo
%{_bindir}/gksu
%{_bindir}/gksu-base
%license LICENSE
