# Template for the portable extra BigLinux tools, merged into one RPM:
#   biglinux/biglinux-webapps                (GTK4 webkitgtk webapp manager;
#       deps: gtk4 libadwaita webkitgtk-6.0 openssl gettext xdg-utils
#       desktop-file-utils imagemagick p7zip)
#   biglinux/biglinux-systemd-swap           (Rust hybrid swap manager;
#       bins: systemd-swap pre-systemd-swap; deps: systemd-libs util-linux)
#   biglinux/bigsearch                       (Rust live desktop search)
#   biglinux/kde-service-menu-reimage        (Dolphin service menu; shell)
#   biglinux/biglinux-settings               (GTK4 op-mode switchers; deps:
#       gtk4 python polkit zenity)
#   biglinux/biglinux-config                 (BBV control center panels; deps:
#       bigbashview kdialog bigcontrolcenter-base)
#
# DROPPED on purpose (Arch-coupled, verified from repo DB):
#   - biglinux-driver-manager: hard-depends on mhwd-biglinux (Manjaro's
#     hardware tool) — meaningless on Fedora; hardware handling stays with
#     Aurora/uBlue tooling.
#   - biglinux-improve-compatibility: replaces system libjpeg/wxGTK3 with
#     Arch-shim packages (openssl-1.1, execstack, start-stop-daemon) — unsafe
#     and pointless on Fedora.
#   - bigcontrolcenter-base: depends on pamac/paru/yay/pacman/pacman-mirrors
#     and mhwd; its useful ssh/adduser helper scripts are folded into the
#     bigcontrolcenter RPM instead.
Name:           biglinux-extra-apps
Version:        0.0.0
Release:        1%{?dist}
Summary:        BigLinux extra tools (webapps, swap manager, search, settings)

License:        GPL-3.0-or-later
URL:            https://github.com/biglinux
Source0:        %{url}/biglinux-webapps/archive/refs/heads/main.tar.gz#/webapps.tar.gz
Source1:        %{url}/biglinux-systemd-swap/archive/refs/heads/main.tar.gz#/systemd-swap.tar.gz
Source2:        %{url}/kde-service-menu-reimage/archive/refs/heads/main.tar.gz#/reimage.tar.gz
Source3:        %{url}/biglinux-settings/archive/refs/heads/main.tar.gz#/settings.tar.gz
Source4:        %{url}/biglinux-config/archive/refs/heads/main.tar.gz#/config.tar.gz
Source5:        %{url}/bigsearch/archive/refs/heads/main.tar.gz#/bigsearch.tar.gz

ExclusiveArch:  %{rust_arches}

BuildRequires:  cargo
BuildRequires:  rust
BuildRequires:  systemd-rpm-macros
Requires:       bigbashview
Requires:       bigcontrolcenter
Requires:       gtk4
Requires:       libadwaita
Requires:       webkitgtk6.0
Requires:       python3
Requires:       python3-gobject
Requires:       zenity
Requires:       polkit
Requires:       kdialog
Requires:       ImageMagick
Requires:       p7zip
Requires:       xdg-utils
Requires:       systemd

%description
Portable extra BigLinux tools: the WebApps web-app manager (with the default
webapp .desktop set for new users), the systemd hybrid-swap manager, the
BigSearch desktop search, the GTK4 operation-mode settings switchers, the
BigLinux KDE config panels and the ReImage Dolphin service menu.

%prep
%setup -q -c -T
for a in webapps systemd-swap reimage settings config bigsearch; do
    mkdir -p "$a" && tar -xf "%{_sourcedir}/$a.tar.gz" -C "$a" --strip-components=1
done

%build
# Rust pieces if present.
if [ -d bigsearch ] && [ -f bigsearch/Cargo.toml ]; then
    (cd bigsearch && CARGO_HOME="$PWD/.cargo-home" cargo build --release) || true
fi

%install
for d in webapps systemd-swap reimage settings config; do
    [ -d "$d/usr" ] && cp -a "$d/usr/." "%{buildroot}/usr/"
    [ -d "$d/etc" ] && cp -a "$d/etc/." "%{buildroot}/etc/"
done
[ -f bigsearch/target/release/bigsearch ] && \
    install -Dm0755 bigsearch/target/release/bigsearch %{buildroot}%{_bindir}/bigsearch
# The webapps default-webapp .desktop files reference Brave paths; rebrand to
# firefox (Borealis default) so first-login webapps actually work.
find %{buildroot}%{_sysconfdir}/skel -name '*.desktop' -exec sed -i \
    -e 's|/usr/bin/brave|/usr/bin/firefox|g' \
    -e 's|brave-|firefox-|g' \
    -e 's|Exec=brave|Exec=firefox|g' \
    {} + 2>/dev/null || true
# systemd-swap ships its service with Arch paths; Borealis manages zram via
# the base image, so ship the units but keep them disabled (unit is listed in
# the systemd disable set of aurora-overrides.yml).

%files
%{_bindir}/systemd-swap
%{_bindir}/pre-systemd-swap
%{_bindir}/bigsearch
%{_unitdir}/systemd-swap.service
%{_unitdir}/pre-systemd-swap.service
%{_sysconfdir}/systemd/swap.conf
%{_bindir}/*
%{_datadir}/biglinux/
%{_datadir}/applications/*.desktop
%{_datadir}/kservices5/ServiceMenus/*.desktop
%{_sysconfdir}/skel/.local/share/applications/*.desktop
%{_sysconfdir}/xdg/menus/applications-merged/
