# Template for the BigLinux greeting + welcome pair:
#   biglinux/bigfetch         (shell greeting; verified files:
#       /usr/bin/bigfetch, /usr/share/bigfetch/ascii|de.sh|gpu.sh|
#       resolution.sh, /usr/share/fortune/bigfetch-ptbr*)
#   biglinux/biglinux-welcome (GTK4 python first-boot guide; verified deps:
#       gtk4 python polkit zenity python-yaml; user unit biglinux-welcome)
Name:           bigfetch
Version:        0.0.0
Release:        1%{?dist}
Summary:        BigLinux shell greeting and welcome app

License:        GPL-3.0-or-later
URL:            https://github.com/biglinux
Source0:        %{url}/bigfetch/archive/refs/heads/main.tar.gz#/bigfetch.tar.gz
Source1:        %{url}/biglinux-welcome/archive/refs/heads/main.tar.gz#/welcome.tar.gz
BuildArch:      noarch

Requires:       fortune-mod
Requires:       gtk4
Requires:       python3
Requires:       python3-yaml
Requires:       zenity
Requires:       polkit

%description
The BigLinux terminal greeting (bigfetch) and the graphical first-boot
welcome application (biglinux-welcome, opt-in — the autostart entry is
removed by the image build).

%prep
%setup -q -c -T
mkdir -p bigfetch welcome
tar -xf %{_sourcedir}/bigfetch.tar.gz -C bigfetch --strip-components=1
tar -xf %{_sourcedir}/welcome.tar.gz -C welcome --strip-components=1

%install
cp -a bigfetch/usr/. %{buildroot}%{_prefix}/
[ -d welcome/usr ] && cp -a welcome/usr/. %{buildroot}%{_prefix}/
# First-boot nudge off by default on Borealis (aurora-overrides removes the
# autostart too); the tool stays launchable from the menu.
rm -f %{buildroot}%{_sysconfdir}/xdg/autostart/*welcome*.desktop

%files
%{_bindir}/bigfetch
%{_datadir}/bigfetch/
%{_datadir}/fortune/bigfetch-ptbr*
%{_bindir}/biglinux-welcome
%{_userunitdir}/biglinux-welcome.service
%{_datadir}/applications/org.biglinux.welcome.desktop
%{_datadir}/applications/*.desktop
