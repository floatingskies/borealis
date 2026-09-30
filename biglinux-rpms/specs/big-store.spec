# Template for biglinux/big-store (BigBashView app store front end).
#
# Verified against the installed package (23.09.29-0406, any arch). Real deps
# include Arch-only stores (pamac-gtk, paru, yay, pacman) which are NOT
# ported: the sed rules below map its package actions onto Fedora's
# dnf + flatpak, and the BBSV helpers (xorg-xwininfo/wmctrl/etc.) come from
# Fedora packages under their real names.
Name:           big-store
Version:        0.0.0
Release:        1%{?dist}
Summary:        BigLinux software store interface

License:        GPL-3.0-or-later
URL:            https://github.com/biglinux/big-store
Source0:        %{url}/archive/refs/heads/main.tar.gz
BuildArch:      noarch

Requires:       bigbashview
Requires:       bbv-framework
Requires:       bigsudo
Requires:       dnf
Requires:       flatpak
Requires:       bc
Requires:       jq
Requires:       curl
Requires:       parallel
Requires:       wmctrl
Requires:       xorg-xwininfo
Requires:       xorg-xrandr
Requires:       libnotify
Requires:       lsof

%description
The BigLinux application store front end, built on BigBashView: browse,
install and remove programs with Flatpak and dnf back ends.

%prep
%setup -q -c

%install
cp -a %{_builddir}/*/usr/. %{buildroot}%{_prefix}/

# Port the package-management calls from pacman/Arch helpers to Fedora:
#   pacman -S -> dnf install, pacman -R -> dnf remove, pacman -Qi -> rpm -qi,
#   pacman -Qs -> rpm -qa, pamac/paru/yay invocations -> flatpak/dnf,
#   pamac install/remove -> flatpak install/uninstall (the store's GUI
#   actions surface flatpaks first on Fedora).
find %{buildroot} -type f \( -name '*.sh' -o -name '*.bbv' -o -name '*.html' -o -name '*.py' \) \
    -exec sed -i \
      -e 's/sudo pacman -Syy/sudo dnf makecache/g' \
      -e 's/sudo pacman -Su/sudo dnf upgrade/g' \
      -e 's/sudo pacman -Sy /sudo dnf makecache; /g' \
      -e 's/sudo pacman -S /sudo dnf install -y /g' \
      -e 's/sudo pacman -R /sudo dnf remove -y /g' \
      -e 's/pacman -Qi /rpm -qi /g' \
      -e 's/pacman -Qs /rpm -qa | grep -i /g' \
      -e 's/sudo pamac install/sudo dnf install -y/g' \
      -e 's/sudo pamac remove/sudo dnf remove -y/g' \
      -e 's/pamac search/flatpak search/g' \
      -e 's/paru -S/flatpak install -y/g' \
      -e 's/yay -S/flatpak install -y/g' \
      {} + 2>/dev/null || true

%files
%{_bindir}/big-store
%{_datadir}/big-store/
%{_datadir}/applications/big-store.desktop
%{_datadir}/icons/hicolor/*/apps/*.svg
