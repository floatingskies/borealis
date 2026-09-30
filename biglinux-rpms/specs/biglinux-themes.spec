# Template for the BigLinux theme/session stack, merged into one RPM:
#   biglinux/biglinux-session-and-themes  (startkde-biglinux bootstrap,
#       /etc/big-default-config/*, big-theme-plasma, big-theme-apps,
#       big-wallpaper-random, detect_window_monitor, systemd user units)
#   biglinux/big-theme-colloided-adwaita  (Colloid-derived Plasma theme,
#       Kvantum BigAdwaitaRound*, Klassy decoration presets; deps adw-gtk-theme)
#   biglinux/kvantum-theme-libadwaita     (Kvantum Libadwaita-like theme)
#
# Verified against the installed session-and-themes (26.08.07-2301): real deps
# are xsettingsd kvantum klassy kvantum-qt5 plasma5-integration adw-gtk-theme
# breeze-gtk(not in Fedora) bibata-cursor-theme xdg-desktop-portal-gtk jq
# kimageformats libportal-* plus the applets: plasma-appsmenu-biglinux
# plasma-applet-window-buttons biglinux-plasmoids panel-colorizer
# window-title panel-spacer-extended.
#
# WALLPAPER POLICY: upstream depends on biglinux-wallpapers-base and
# biglinux-wallpapers-with-logo. Borealis refuses both — its own collection
# ships instead (see files/scripts/install-biglinux.sh, which also deletes
# anything Big-wallpaper-shaped that slips in as a dependency).
Name:           biglinux-themes
Version:        0.0.0
Release:        1%{?dist}
Summary:        BigLinux Plasma session and theme engine

License:        GPL-3.0-or-later
URL:            https://github.com/biglinux
Source0:        %{url}/biglinux-session-and-themes/archive/refs/heads/main.tar.gz#/session-and-themes.tar.gz
Source1:        %{url}/big-theme-colloided-adwaita/archive/refs/heads/main.tar.gz#/colloided-adwaita.tar.gz
Source2:        %{url}/kvantum-theme-libadwaita/archive/refs/heads/main.tar.gz#/kvantum-libadwaita.tar.gz
BuildArch:      noarch

Requires:       plasma-workspace
Requires:       kvantum
Requires:       klassy
Requires:       xsettingsd
Requires:       adw-gtk-theme
Requires:       adwaita-gtk2-theme
Requires:       bibata-cursor-theme
Requires:       jq
Requires:       kimageformats
Requires:       libportal-gtk3
Requires:       libportal-gtk4
Requires:       libportal-qt5
Requires:       libportal-qt6
Requires:       xdg-desktop-portal-gtk
Requires:       plasma-workspace-x11
# Applets the session engine preselects (shipped by our own biglinux RPMs
# where applicable, Fedora/KDE others):
Requires:       biglinux-plasma-applets
Recommends:     plasma6-applets-panel-colorizer
Recommends:     plasma6-applets-window-title

%description
The BigLinux session and theme engine: startkde-biglinux session bootstrap,
first-login application of /etc/big-default-config, theme preset scripts
(big-theme-plasma, big-theme-apps), the Colloid-derived BigAdwaita Plasma and
Kvantum themes, and the Kvantum Libadwaita theme. Borealis ships its own
wallpapers, so this port carries NO Big wallpaper content — the wallpaper
dependencies upstream declares are intentionally dropped here.

%prep
%setup -q -c -T
mkdir -p session-and-themes colloided-adwaita kvantum-libadwaita
tar -xf %{_sourcedir}/session-and-themes.tar.gz -C session-and-themes --strip-components=1
tar -xf %{_sourcedir}/colloided-adwaita.tar.gz -C colloided-adwaita --strip-components=1
tar -xf %{_sourcedir}/kvantum-libadwaita.tar.gz -C kvantum-libadwaita --strip-components=1

%install
# Session engine and Colloid theme are FHS-shaped trees.
for d in session-and-themes colloided-adwaita; do
    cp -a "$d/usr/." "%{buildroot}/usr/"
    [ -d "$d/etc" ] && cp -a "$d/etc/." "%{buildroot}/etc/"
done
# Wallpapers MUST NOT come in with the session engine's tree; belt and braces
# with install-biglinux.sh.
rm -rf "%{buildroot}/usr/share/wallpapers/BigLinux"* \
       "%{buildroot}/usr/share/backgrounds/biglinux"
# Kvantum libadwaita: repo root is the theme payload.
cp -a kvantum-libadwaita/usr/. "%{buildroot}/usr/" 2>/dev/null || \
    cp -a kvantum-libadwaita/. "%{buildroot}/usr/" 2>/dev/null || true

%files
%{_bindir}/startkde-biglinux
%{_bindir}/big-theme-plasma
%{_bindir}/big-theme-apps
%{_bindir}/big-wallpaper-random
%{_bindir}/detect_window_monitor
%{_datadir}/biglinux/
%{_sysconfdir}/big-default-config/
%{_userunitdir}/
%{_datadir}/Kvantum/BigAdwaitaRound*/
%{_datadir}/Kvantum/Libadwaita*/
%{_datadir}/themes/BigAdwaita*/
%{_datadir}/plasma/desktoptheme/Big*/
%{_datadir}/aurorae/themes/Big*/
%{_datadir}/color-schemes/Big*/
%{_qt6_plugindir}/org.kde.kdecoration2.kcm/
