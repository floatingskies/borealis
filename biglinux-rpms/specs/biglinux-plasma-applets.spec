# Template for the BigLinux plasmoids, merged into one RPM:
#   biglinux/plasma-appsmenu-biglinux       (repo: org.biglinux.appsmenu;
#       installed package name: plasma-appsmenu-biglinux)
#   biglinux/biglinux-plasmoids             (org.biglinux.* utility plasmoids
#       + hicolor icons; deps: plasma-desktop)
#   biglinux/plasma6-applets-window-buttons (repo; installed as
#       plasma-applet-window-buttons, a Qt6/Kirigami C++ applet)
#
# Verified against the installed packages (24.11.26-2343 / 25.12.23-1333 /
# 0.14.0-4).
Name:           biglinux-plasma-applets
Version:        0.0.0
Release:        1%{?dist}
Summary:        BigLinux Plasma applets

License:        GPL-3.0-or-later
URL:            https://github.com/biglinux
Source0:        %{url}/plasma-appsmenu-biglinux/archive/refs/heads/main.tar.gz#/appsmenu.tar.gz
Source1:        %{url}/biglinux-plasmoids/archive/refs/heads/main.tar.gz#/plasmoids.tar.gz
Source2:        %{url}/plasma6-applets-window-buttons/archive/refs/heads/main.tar.gz#/window-buttons.tar.gz
BuildArch:      noarch

Requires:       plasma-desktop
Requires:       plasma-workspace

%description
The BigLinux plasmoid collection: the BigLinux application menu
(org.biglinux.appsmenu), the utility plasmoids (org.biglinux.*) and the
Plasma 6 window-buttons applet.

%prep
%setup -q -c -T
for a in appsmenu plasmoids window-buttons; do
    mkdir -p "$a" && tar -xf "%{_sourcedir}/$a.tar.gz" -C "$a" --strip-components=1
done

%build
# plasma6-applets-window-buttons is C++ (kdecoration-based Qt6 applet) and
# needs cmake/kde tooling; its upstream repo carries a full cmake project.
if [ -f window-buttons/CMakeLists.txt ]; then
    %cmake -S window-buttons -B window-buttons/build
    %cmake_build --build window-buttons/build
fi

%install
# plasma-appsmenu-biglinux: FHS-shaped tree with the plasmoid under
# usr/share/plasma/plasmoids/org.biglinux.appsmenu.
cp -a appsmenu/usr/. %{buildroot}%{_prefix}/
# biglinux-plasmoids: plasmoids live under base/ and assets under usr/.
cp -a plasmoids/base/org.biglinux.* %{buildroot}%{_datadir}/plasma/plasmoids/ 2>/dev/null || true
[ -d plasmoids/usr ] && cp -a plasmoids/usr/. %{buildroot}%{_prefix}/ 2>/dev/null || true
# window-buttons: build out the cmake project if present, else copy tree.
if [ -d window-buttons/build ]; then
    %cmake_install -B window-buttons/build
else
    for p in window-buttons/org.*.plasmoid window-buttons/usr/share/plasma/plasmoids/org.*; do
        [ -e "$p" ] && cp -a "$p" %{buildroot}%{_datadir}/plasma/plasmoids/
    done
fi

%files
%{_datadir}/plasma/plasmoids/org.biglinux.appsmenu/
%{_datadir}/plasma/plasmoids/org.biglinux.*/
%{_datadir}/plasma/plasmoids/org.kde.windowbuttons/
%{_datadir}/icons/hicolor/scalable/apps/*.svg
