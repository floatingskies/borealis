# Template for a Borealis-branded port of biglinux/sddm-theme-biglinux.
#
# The theme QML/components/scripts come from upstream (master branch,
# verified via codeload 2026-09-30: sddm-theme-biglinux/usr/ tree, five
# theme variants: biglinux, biglinux-image, biglinux-image-3d,
# biglinux-parallax, biglinux-pong; deps: sddm plasma-keyboard).
#
# BRANDING POLICY: every BigLinux artwork reference is replaced at build
# time by files/scripts/generate-borealis-theme-assets.sh:
#   - the login background becomes a Borealis collection wallpaper
#     (borealis-snow-forest.jpg, same one plasmalogin.conf already ships)
#   - BigLinux logos in the themes are replaced by the Borealis logo
#   - theme.conf / metadata.desktop are rewritten to Borealis names/colors
# The plymouth arch-rebrand script in this repo reuses the same helper.
Name:           borealis-sddm-theme
Version:        0.0.0
Release:        1%{?dist}
Summary:        Borealis SDDM login theme (BigLinux engine, Borealis branding)

License:        GPL-3.0-or-later
URL:            https://github.com/biglinux/sddm-theme-biglinux
Source0:        %{url}/archive/refs/heads/master.tar.gz
BuildArch:      noarch

Requires:       sddm
Requires:       plasma-keyboard
# Borealis artwork the rebrand step copies from the image tree:
#   /usr/share/backgrounds/Borealis/*  and the distributor logo pixmaps.

%description
The BigLinux SDDM login themes (breeze-based, image/parallax/3d variants)
rebuilt for Borealis: identical engine and QML, but Borealis branding —
the background comes from the Borealis wallpaper collection baked into the
image, the BigLinux logo is replaced by the Borealis logo, and the theme
names, welcome text and accent colors read Borealis.

%prep
%setup -q -c

%install
# Theme engine from upstream (FHS-shaped tree).
cp -a %{_builddir}/*/sddm-theme-biglinux/usr/. %{buildroot}%{_prefix}/

# Borealis rebrand (background, logos, names, colors). Idempotent; fails
# loudly if the Borealis collection is missing from the build context.
bash "%{_sourcedir}/../../files/scripts/generate-borealis-theme-assets.sh" \
    --destdir "%{buildroot}"

# Upstream ships libalpm (pacman) hooks; not used on Fedora.
rm -rf %{buildroot}%{_datadir}/libalpm

# The sddm-fix.service and wallpaper-sync user units are Big-specific
# plumbing for their avatar/wallpaper handover; keep them installed but
# disabled (Borealis sets the login background statically via
# /etc/plasmalogin.conf and the rebranded theme.conf).
rm -f %{buildroot}%{_sysconfdir}/sddm.conf.d/zz-biglinux.conf

# Point SDDM at the rebranded theme system-wide.
mkdir -p %{buildroot}%{_sysconfdir}/sddm.conf.d
cat > %{buildroot}%{_sysconfdir}/sddm.conf.d/40-borealis-theme.conf <<'EOF'
[Theme]
Current=borealis
EOF

%files
%{_sysconfdir}/sddm.conf.d/40-borealis-theme.conf
%{_bindir}/sddm-fix
%{_unitdir}/sddm-fix.service
%{_userunitdir}/sddm-wallpaper.path
%{_userunitdir}/sddm-wallpaper.service
%{_datadir}/sddm/scripts/Xsetup-big
%{_datadir}/sddm/scripts/sortphrases
%{_datadir}/sddm/scripts/verify-llvmpipe
%{_datadir}/sddm/themes/borealis/
%{_datadir}/sddm/wallpaper/
%{_datadir}/sddm/themes/biglinux*/
%{_datadir}/locale/*/LC_MESSAGES/sddm-theme-biglinux.*
