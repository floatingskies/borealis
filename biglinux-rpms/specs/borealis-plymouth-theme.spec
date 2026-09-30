# Template for a Borealis-branded port of biglinux/plymouth-theme-biglinux.
#
# The plymouth *script* theme engine (animated-boot.script, 179 frame PNGs,
# biglinux.plymouth, plymouth-show-log helper) comes from upstream (main
# branch, verified via codeload 2026-09-30; deps: plymouth).
#
# BRANDING POLICY: the upstream frames animate the BigLinux logo and its
# accent colors. The build rebrands them with
# files/scripts/generate-borealis-theme-assets.sh:
#   - black background stays, BigLinux-blue accents become Borealis blue
#     (recolor of the frame PNGs, ImageMagick based)
#   - final-frame logo frames (progress-1..120) are color-mapped away from
#     BigLinux brand colors; the theme is renamed "borealis"
# A proper Borealis-drawn animation can replace the recolored frames later;
# the rebrand script is the single place to swap.
Name:           borealis-plymouth-theme
Version:        0.0.0
Release:        1%{?dist}
Summary:        Borealis boot animation (BigLinux plymouth engine, recolored)

License:        MIT
URL:            https://github.com/biglinux/plymouth-theme-biglinux
Source0:        %{url}/archive/refs/heads/main.tar.gz
BuildArch:      noarch

Requires:       plymouth
Requires:       plymouth-plugin-script
Requires:       ImageMagick

%description
Boot animation for Borealis based on the BigLinux plymouth script theme
(two-phase: intro animation then looping progress), recolored to the
Borealis brand and renamed. Set as the default theme by the image build.

%prep
%setup -q -c

%install
# Engine from upstream (FHS-shaped tree).
cp -a %{_builddir}/*/usr/. %{buildroot}%{_prefix}/

# Recolor + rename to Borealis. Idempotent; fails loudly if the frames or
# ImageMagick are missing.
bash "%{_sourcedir}/../../files/scripts/generate-borealis-theme-assets.sh" \
    --plymouth --destdir "%{buildroot}"

# Set as the system's default plymouth theme (fedora ships
# /usr/share/plymouth/plymouthd.defaults with Theme=charge).
mkdir -p %{buildroot}%{_datadir}/plymouth
cat > %{buildroot}%{_datadir}/plymouth/plymouthd.defaults <<'EOF'
# Borealis default boot theme (overrides the distro default)
[Daemon]
Theme=borealis
ShowDelay=0
DeviceTimeout=5
EOF

%files
%{_datadir}/plymouth/plymouthd.defaults
%{_bindir}/plymouth-show-log
%{_unitdir}/plymouth-show-log.service
%{_datadir}/plymouth/themes/borealis/
%doc README.md
