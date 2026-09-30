# Placeholder template for biglinux/big-rust-components.
#
# Upstream confirmed empty on GitHub (2026-09-30). Kept here so the
# big-rust-components RPM can be produced as soon as upstream publishes
# code; fill in real fields then. Last checked: 2026-09-30.

Name:           big-rust-components
Version:        0.0.0
Release:        1%{?dist}
Summary:        Placeholder: upstream biglinux/big-rust-components is empty

License:        MIT
URL:            https://github.com/biglinux/big-rust-components
Source0:        %{url}/archive/refs/heads/main.tar.gz
BuildArch:      noarch

%description
Placeholder package. The upstream repository is currently empty; this spec
exists so the CI matrix and the RPM manifest stay stable until upstream
publishes its Rust components. It builds an empty payload.

%prep
# Upstream tarball is empty (404 on archive); never fail the parse/build.
mkdir -p %{_builddir}/big-rust-components-placeholder
cd %{_builddir}/big-rust-components-placeholder

%install
mkdir -p %{buildroot}%{_datadir}/doc/big-rust-components
echo "Upstream biglinux/big-rust-components is empty." \
    > %{buildroot}%{_datadir}/doc/big-rust-components/README

%files
%{_datadir}/doc/big-rust-components/
