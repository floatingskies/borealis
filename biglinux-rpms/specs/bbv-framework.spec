# Template for biglinux/bbv-framework.
#
# Verified against the installed package (bbv-framework 2025_04_12-0059):
# pure asset package, everything lives under
# /usr/share/bigbashview/framework/ (css/beer-ui, alpine.js, html fragments,
# locale). Depends only on bigbashview + geticons at runtime.
Name:           bbv-framework
Version:        0.0.0
Release:        1%{?dist}
Summary:        UI framework assets for BigBashView apps

License:        MIT
URL:            https://github.com/biglinux/bbv-framework
Source0:        %{url}/archive/refs/heads/main.tar.gz
BuildArch:      noarch

Requires:       bigbashview
Requires:       geticons

%description
HTML/CSS/JS framework (Beer CSS, Alpine.js, BigLinux styling, translation
fragments) that BigBashView applications source for their interfaces.

%prep
%setup -q -c

%install
# Repo layout: usr/share/bigbashview/framework/... (FHS-shaped).
cp -a %{_builddir}/*/usr/. %{buildroot}%{_prefix}/

%files
%{_datadir}/bigbashview/framework/
