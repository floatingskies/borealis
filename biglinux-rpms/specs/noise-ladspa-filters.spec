# Template for the Ladspa neural filter plugins the noise reductor loads:
#   biglinux/gtcrn-ladspa                    (Rust GTCRN, MIT, deps: onnxruntime)
#   biglinux/deepfilternet-ladspa            (Rust DeepFilterNet, gcc-libs only)
#   biglinux/deepfilternet-quantized-ladspa  (int8-quantized variant)
#
# Verified against the repo DB: gtcrn-ladspa links onnxruntime (Fedora has it);
# the deepfilternet builds are self-contained.
Name:           noise-ladspa-filters
Version:        0.0.0
Release:        1%{?dist}
Summary:        Neural Ladspa voice filters (GTCRN / DeepFilterNet) for PipeWire

License:        MIT AND Apache-2.0
URL:            https://github.com/biglinux
Source0:        %{url}/gtcrn-ladspa/archive/refs/heads/main.tar.gz#/gtcrn-ladspa.tar.gz
Source1:        %{url}/deepfilternet-ladspa/archive/refs/heads/main.tar.gz#/deepfilternet-ladspa.tar.gz
Source2:        %{url}/deepfilternet-quantized-ladspa/archive/refs/heads/main.tar.gz#/deepfilternet-quantized-ladspa.tar.gz

ExclusiveArch:  %{rust_arches}

BuildRequires:  cargo
BuildRequires:  rust
BuildRequires:  gcc
BuildRequires:  onnxruntime-devel
Requires:       onnxruntime
Requires:       pipewire

%description
Ladspa plugin builds of the ultra-lightweight GTCRN and DeepFilterNet speech
enhancement models, as shipped by BigLinux. PipeWire's filter-chain loads
these .so files directly; the noise-reduction-pipewire package wires them
into the microphone path and provides the user interface.

%prep
%setup -q -c -T
for a in gtcrn-ladspa deepfilternet-ladspa deepfilternet-quantized-ladspa; do
    mkdir -p "$a" && tar -xf "%{_sourcedir}/$a.tar.gz" -C "$a" --strip-components=1
done

%build
export CARGO_HOME="$PWD/.cargo-home"
for d in */; do
    (cd "$d" && cargo build --release --manifest-path Cargo.toml)
done

%install
mkdir -p %{buildroot}%{_libdir}/ladspa
for so in */target/release/*.so; do
    install -m 0755 "$so" %{buildroot}%{_libdir}/ladspa/
done

%files
%{_libdir}/ladspa/*.so
