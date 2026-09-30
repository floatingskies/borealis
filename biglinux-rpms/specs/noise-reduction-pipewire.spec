# Template for biglinux/biglinux-noise-reduction-pipewire (the noise reductor).
#
# Verified against the installed package (26.04.28-1709) and repo tree:
#   bins:   /usr/bin/biglinux-microphone  /usr/bin/biglinux-microphone-cli
#           (GTK4/libadwaita GUI + CLI; the Rust crates build via cargo)
#   units:  /usr/lib/systemd/user/biglinux-microphone.service
#           /usr/lib/systemd/user/biglinux-microphone-output.service
#           /usr/lib/systemd/user/filter-chain.service.d/10-biglinux-rt.conf
#   assets: /usr/share/biglinux-microphone/ (illustrations), .desktop,
#           plasma applet, po/
#   deps:   pipewire>=1.4 wireplumber>=0.5 gtcrn-ladspa swh-plugins
#           gtk4>=4.20 libadwaita>=1.8 libpipewire glib2 cairo
#           optional: deepfilternet-ladspa inotify-tools plasma-workspace
#           qt6-declarative kirigami libplasma plasma5support
Name:           noise-reduction-pipewire
Version:        0.0.0
Release:        1%{?dist}
Summary:        BigLinux microphone noise reduction for PipeWire

License:        GPL-3.0-or-later
URL:            https://github.com/biglinux/biglinux-noise-reduction-pipewire
Source0:        %{url}/archive/refs/heads/main.tar.gz

ExclusiveArch:  %{rust_arches}

BuildRequires:  cargo
BuildRequires:  rust
BuildRequires:  gcc
BuildRequires:  gtk4-devel
BuildRequires:  libadwaita-devel
BuildRequires:  glib2-devel
Requires:       pipewire >= 1.4
Requires:       wireplumber >= 0.5
Requires:       pipewire-plugin-libpipewire
Requires:       gtcrn-ladspa
Requires:       swh-plugins
Requires:       gtk4
Requires:       libadwaita
Requires:       glib2
Requires:       cairo
# Optional upstream, wired as recommends so the UI exposes the model pickers:
Recommends:     deepfilternet-ladspa
Recommends:     inotify-tools
Recommends:     plasma-workspace
Provides:       biglinux-microphone
Conflicts:      biglinux-microphone

%description
Real-time microphone noise reduction built on GTCRN (and optionally
DeepFilterNet) Ladspa models, integrated as a PipeWire filter chain with
WirePlumber units and a GTK4/libadwaita control window (on/off, model,
equalizer, gate, voice changer, calibration). This is the "noise reductor"
that BigLinux ships in its control center. Units stay disabled until enabled
from the app or the control center, matching upstream.

%prep
%setup -q -c

%build
export CARGO_HOME="$PWD/.cargo-home"
cargo build --release

%install
export CARGO_HOME="$PWD/.cargo-home"
# GUI + CLI binaries from the cargo workspace bins.
for bin in biglinux-microphone biglinux-microphone-cli; do
    install -Dm0755 "target/release/$bin" "%{buildroot}%{_bindir}/$bin" \
        || cargo install --path . --root "%{buildroot}%{_prefix}" --bin "$bin"
done
# Integration assets that live in the repo tree (FHS-shaped when present).
for sub in bin share etc lib; do
    [ -d "usr/$sub" ] && cp -a "usr/$sub/." "%{buildroot}/usr/$sub/"
done

%files
%{_bindir}/biglinux-microphone
%{_bindir}/biglinux-microphone-cli
%{_userunitdir}/biglinux-microphone.service
%{_userunitdir}/biglinux-microphone-output.service
%{_userunitdir}/filter-chain.service.d/
%{_datadir}/biglinux-microphone/
%{_datadir}/applications/br.com.biglinux.microphone.desktop
%{_datadir}/icons/hicolor/*/apps/*.svg
%{_datadir}/plasma/plasmoids/*microphone*/
%doc README.md
