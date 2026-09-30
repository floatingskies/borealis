# Template for biglinux/bigicons-papient (icon theme based on Papirus,
# Fluent and BigLinux Material). Repo root is FHS-shaped: usr/share/icons.
Name:           bigicons-papient
Version:        0.0.0
Release:        1%{?dist}
Summary:        BigLinux Papient icon theme

License:        GPL-3.0-or-later
URL:            https://github.com/biglinux/bigicons-papient
Source0:        %{url}/archive/refs/heads/main.tar.gz
BuildArch:      noarch

Requires:       hicolor-icon-theme

%description
The BigLinux "Papient" icon theme: a blend of Papirus, Fluent and BigLinux
Material icon styles, shipped with light and dark variants plus HiDPI
(@2x) directories.

%prep
%setup -q -c

%install
cp -a %{_builddir}/*/usr/. %{buildroot}%{_prefix}/

%post
if command -v gtk-update-icon-cache >/dev/null 2>&1; then
    for dir in %{_datadir}/icons/bigicons-papient*; do
        gtk-update-icon-cache --quiet --force "$dir" 2>/dev/null || true
    done
fi

%files
%{_datadir}/icons/bigicons-papient/
%{_datadir}/icons/bigicons-papient-light/
%{_datadir}/icons/bigicons-papient-dark/
%{_datadir}/icons/bigicons-papient@2x/
%{_datadir}/icons/bigicons-papient-light@2x/
%{_datadir}/icons/bigicons-papient-dark@2x/
%license COPYING LICENSE
%doc README.md
