# Template for biglinux/bbv-webpy.
#
# Verified against the installed package (bbv-webpy 0.70-6): it is the classic
# web.py framework (module name `web`, provides python-webpy upstream) ported
# so bigbashview's server can run it. Files install into the versioned
# python sitelib; the spec uses %python3_sitelib so Fedora's current python
# is targeted.
Name:           bbv-webpy
Version:        0.70
Release:        1%{?dist}
Summary:        web.py framework as required by bigbashview

License:        Public Domain
URL:            https://github.com/biglinux/bbv-webpy
Source0:        %{url}/archive/refs/heads/main.tar.gz
BuildArch:      noarch

Requires:       python3
Requires:       python3-cheroot
Requires:       python3-multipart

%description
The web.py microframework, repackaged by BigLinux for BigBashView's built-in
HTTP server. Provides the python `web` module.

%prep
%setup -q -c

%install
# Upstream tree layout: web/ (the python module). Install into python3 sitelib.
mkdir -p %{buildroot}%{python3_sitelib}
for src in web; do
    [ -d "$src" ] && cp -a "$src" %{buildroot}%{python3_sitelib}/
done
# Fallback: repo root carries the module files directly.
if [ ! -d %{buildroot}%{python3_sitelib}/web ]; then
    find . -maxdepth 3 -type d -name web -exec cp -a {} %{buildroot}%{python3_sitelib}/ \;
fi

%files
%{python3_sitelib}/web/
