# Template for biglinux/geticons.
#
# Verified via the repo tarball (codeload main): Rust project with Cargo.toml
# + Makefile, installs /usr/bin/geticons. No runtime deps beyond glibc.
# "CLI tool to get icons on Linux and other Freedesktop systems" — used by
# bbv-framework and the Big apps to resolve window icons.
Name:           geticons
Version:        1.2.5
Release:        1%{?dist}
Summary:        CLI tool to resolve desktop icons on Freedesktop systems

License:        GPL-3.0-or-later
URL:            https://github.com/biglinux/geticons
Source0:        %{url}/archive/refs/heads/main.tar.gz

ExclusiveArch:  %{rust_arches}

BuildRequires:  cargo
BuildRequires:  rust
BuildRequires:  make

%description
Command-line helper that looks up application icons through the freedesktop
icon spec, used by BigBashView apps to match windows with menu icons.

%prep
%setup -q -c

%build
export CARGO_HOME="$PWD/.cargo-home"
cargo build --release

%install
export CARGO_HOME="$PWD/.cargo-home"
install -Dm0755 target/release/geticons %{buildroot}%{_bindir}/geticons

%files
%{_bindir}/geticons
%license LICENSE
%doc README.md
