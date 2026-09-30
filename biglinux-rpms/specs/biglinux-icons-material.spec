# Template for biglinux/biglinux-icons-material (Material icon theme,
# light + dark variants). Repo root is FHS-shaped: usr/share/icons.
Name:           biglinux-icons-material
Version:        0.0.0
Release:        1%{?dist}
Summary:        BigLinux Material icon theme

License:        GPL-3.0-or-later
URL:            https://github.com/biglinux/biglinux-icons-material
Source0:        %{url}/archive/refs/heads/main.tar.gz
BuildArch:      noarch

Requires:       hicolor-icon-theme

%description
The BigLinux Material icon theme with light and dark variants, matching the
Material look of the BigLinux desktop.

%prep
%setup -q -c

%install
cp -a %{_builddir}/*/usr/. %{buildroot}%{_prefix}/

%post
if command -v gtk-update-icon-cache >/dev/null 2>&1; then
    for dir in %{_datadir}/icons/biglinux-icons-material*; do
        gtk-update-icon-cache --quiet --force "$dir" 2>/dev/null || true
    done
fi

%files
%{_datadir}/icons/biglinux-icons-material/
%{_datadir}/icons/biglinux-icons-material-dark/
%license COPYING LICENSE
%doc README.md
