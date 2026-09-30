# Template for biglinux/bigcontrolcenter and the bigcontrolcenter-base helper.
#
# Verified against the installed packages:
#   bigcontrolcenter 2026_02_25-2046 (GTK3 + python-gobject, NOT GTK4):
#     bins: bigcontrolcenter bigcontrolcenter-menu-manager
#           bigcontrolcenter-session guvcview-verify-busy waydroid-gui-big
#           + /usr/local/bin/systemsettings wrapper
#     deps include: kdialog inxi litehtml python-gobject gettext
#           xdg-desktop-portal-kde big-network-info biglinux-config
#           biglinux-settings biglinux-session-and-themes
#           bigicons-papient biglinux-driver-manager gnome-alsamixer
#   bigcontrolcenter-base 23.10.01-1038 (any): the sudo-helperscripts +
#     ssh/adduser wrappers; Arch deps (pamac/paru/yay/pacman/mhwd) are NOT
#     carried over — on Fedora those script paths are dnf/flatpak shimmed by
#     install-biglinux.sh instead.
# On Borealis bigcontrolcenter-base is merged into this RPM (upstream keeps
# them separate because Big's meta pulls base independently).
Name:           bigcontrolcenter
Version:        0.0.0
Release:        1%{?dist}
Summary:        BigLinux control center

License:        GPL-3.0-or-later
URL:            https://github.com/biglinux/bigcontrolcenter
Source0:        %{url}/archive/refs/heads/main.tar.gz
BuildArch:      noarch

Requires:       bigbashview
Requires:       python3
Requires:       python3-gobject
Requires:       gtk3
Requires:       polkit
Requires:       dbus
Requires:       kdialog
Requires:       inxi
Requires:       gettext
Requires:       xdg-desktop-portal-kde
Requires:       xdg-utils
Requires:       procps-ng
Requires:       util-linux
Requires:       hicolor-icon-theme
Requires:       big-network-info
Requires:       biglinux-settings
Requires:       biglinux-config
Requires:       biglinux-session-and-themes
Requires:       bigicons-papient
# Fedora-side equivalents of Arch's gnome-alsamixer/litehtml consumers:
Requires:       alsa-utils
Requires:       litehtml

%description
The BigLinux control center: a launcher that surfaces BigLinux's own tools
(noise reduction, session/theme switcher, hardware info, network tools) plus
quick system actions, rendered through BigBashView panels.

%prep
%setup -q -c

%install
cp -a %{_builddir}/*/bigcontrolcenter/usr/. %{buildroot}%{_prefix}/
# /usr/local/bin/systemsettings wrapper ships upstream; keep it out of the
# way of Fedora's real systemsettings (Borealis keeps the stock one).
rm -f %{buildroot}%{_prefix}/local/bin/systemsettings
rmdir %{buildroot}%{_prefix}/local/bin 2>/dev/null || true
rmdir %{buildroot}%{_prefix}/local 2>/dev/null || true
# Arch-only pacman hook dir is not used on Fedora.
rm -rf %{buildroot}%{_datadir}/libalpm

%files
%{_bindir}/bigcontrolcenter
%{_bindir}/bigcontrolcenter-menu-manager
%{_bindir}/bigcontrolcenter-session
%{_bindir}/guvcview-verify-busy
%{_bindir}/waydroid-gui-big
%{_sysconfdir}/sysctl.d/10-dmesg.conf
%{_datadir}/biglinux/bigcontrolcenter/
%{_datadir}/applications/bigcontrolcenter.desktop
%{_datadir}/xsessions/bigcontrolcenter.desktop
%{_datadir}/icons/hicolor/scalable/apps/bigcontrolcenter.svg
%{_datadir}/icons/hicolor/scalable/actions/hp_logo.svg
%{_datadir}/icons/hicolor/scalable/apps/android-usb.svg
%{_datadir}/icons/hicolor/scalable/apps/ios-usb.svg
%{_datadir}/icons/hicolor/scalable/mimetypes/flatpak-discover.svg
