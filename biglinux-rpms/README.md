# biglinux-rpms

RPM ports of the BigLinux software stack for Borealis (Fedora Atomic / bootc).
BigLinux upstream ships Arch `PKGBUILD`s; here every package is a Fedora
`.spec` built by [rpm-software-management/mock](https://github.com/rpm-software-management/mock)
in GitHub CI and published as workflow artifacts plus a rolling
[`rpm-packages` branch](https://github.com/floatingskies/borealis/tree/rpm-packages)
that the image build consumes (the fetch script stages them into `files/dnf/`
and the dnf module installs them as local packages).

## Verification status

These specs are not guesses: dependencies and file lists were extracted from
a live BigLinux system (this project is developed on BigLinux) and from the
official repo database (`https://repo.biglinux.com.br/stable/x86_64/`), then
cross-checked against the GitHub trees. Install-path claims (`/usr/bin/...`,
user units, asset dirs) come from `pacman -Ql` of the actually-installed
packages. What is *not* yet verified: whether each upstream tree builds
cleanly under Fedora's toolchain — that is what the CI matrix is for, one
mock job per spec.

## What is ported

| RPM spec | Upstream | Verified against |
|---|---|---|
| bigsudo.spec | biglinux/bigsudo (master branch) | 7.0.1: bins bigsudo/gksu/gksu-base |
| geticons.spec | biglinux/geticons | 1.2.5: Rust CLI, /usr/bin/geticons |
| bbv-webpy.spec | biglinux/bbv-webpy | 0.70: python `web` module, deps cheroot+multipart |
| bbv-framework.spec | biglinux/bbv-framework | 2025_04_12: assets under /usr/share/bigbashview/framework/ |
| bigbashview.spec | biglinux/bigbashview | 3.8.1: pyside6/gtk dual backend, lato font |
| bigcontrolcenter.spec | biglinux/bigcontrolcenter (+ -base folded in) | 2026_02_25: GTK3 (not GTK4!), real bin list |
| bigfetch.spec | biglinux/bigfetch + biglinux-welcome | greeting paths + welcome user unit |
| big-store.spec | biglinux/big-store | 23.09.29: pacman->dnf/flatpak sed port |
| noise-reduction-pipewire.spec | biglinux/biglinux-noise-reduction-pipewire | 26.04.28: bins biglinux-microphone(-cli), user units, onnxruntime+swh-plugins |
| noise-ladspa-filters.spec | gtcrn-ladspa, deepfilternet-ladspa (+ -quantized) | gtcrn links onnxruntime (in Fedora) |
| biglinux-themes.spec | biglinux-session-and-themes + big-theme-colloided-adwaita + kvantum-theme-libadwaita | 26.08.07 dep list minus wallpaper packages |
| bigicons-papient.spec | biglinux/bigicons-papient | 26.09.10: no deps |
| biglinux-icons-material.spec | biglinux/biglinux-icons-material | repo tree |
| biglinux-plasma-applets.spec | plasma-appsmenu-biglinux, biglinux-plasmoids, plasma6-applets-window-buttons | installed names plasma-appsmenu-biglinux / plasma-applet-window-buttons |
| biglinux-extra-apps.spec | webapps, systemd-swap, bigsearch, reimage, settings, config | real dep lists |
| big-multimedia-tools.spec | big-video-converter, big-audio-converter, bigocrpdf, bigcam | GTK4+python-gobject (NOT bigbashview) |
| borealis-sddm-theme.spec | biglinux/sddm-theme-biglinux (master) | theme QML from upstream; Borealis background/logo/names applied at build |
| borealis-plymouth-theme.spec | biglinux/plymouth-theme-biglinux | script engine + 179 frames; Big accents #2D85C6/#04BACC/#1A9EC9 recolored to Borealis #1C6EB8 |
| big-rust-components.spec | biglinux/big-rust-components | confirmed empty upstream; placeholder |

## Login & boot branding

The two `borealis-*-theme` specs port the BigLinux **theme engines** (the
breeze-based SDDM greeter QML and the Plymouth script animation) but swap
every piece of BigLinux artwork for Borealis' own, at RPM build time, via
[files/scripts/generate-borealis-theme-assets.sh](../files/scripts/generate-borealis-theme-assets.sh):

- SDDM: the login background is regenerated from the baked-in Borealis
collection (`borealis-snow-forest.jpg`, the same art as the desktop and
plasma-login defaults), theme names/ids become `borealis`, accent colors go
to Borealis blue, and the QML welcome strings are rewritten.
- Plymouth: the verified upstream accent palette (`#2D85C6`, `#04BACC`,
`#1A9EC9` — extracted from the actual frame histograms) is recolored to
Borealis `#1C6EB8`, the theme is renamed, and `plymouthd.defaults` selects
it.

The rebrand script ran successfully against the real installed themes during
development; the recolor and background generation are verified output, not
speculation.

## What is NOT ported, and why

- **Wallpapers** (`biglinux-wallpapers-*`, `extra-biglinux-wallpapers-*`):
  policy — Borealis keeps its own collection. The blocker is real: upstream
  `biglinux-session-and-themes` *hard-depends* on the wallpaper packages, so
  the port drops those deps in the spec and `install-biglinux.sh` deletes
  anything Big-wallpaper-shaped that still slips in.
- **biglinux-driver-manager**: verified hard-dep on `mhwd-biglinux`
  (Manjaro's hardware tool); meaningless on Fedora.
- **biglinux-improve-compatibility**: verified it *replaces* Arch system
  libs (libjpeg, wxGTK3, openssl-1.1 shims, execstack) — unsafe and
  pointless on Fedora.
- **bigcontrolcenter-base** as a separate RPM: verified deps are
  pamac/paru/yay/pacman/pacman-mirrors/mhwd; its useful ssh/adduser helper
  scripts are folded into the bigcontrolcenter RPM, and Arch-only store
  commands are shimmed to dnf/flatpak by `install-biglinux.sh`.
- **Custom kernels, calamares, pamac, plymouth/grub themes, Deepin-era
  leftovers**: out of scope by design.

## Workflow

1. Check the upstream repo (`https://github.com/biglinux/<name>`) — the
   `pkgbuild/PKGBUILD` is the source of truth for paths and deps. Note some
   repos still use `master` (bigsudo) instead of `main`.
2. Edit the matching `.spec` here; keep file lists aligned with the verified
   manifests (a live BigLinux box or `pacman -Ql` output is the reference).
3. `workflow_dispatch` the **BigLinux RPM Builds** workflow (optionally with
   `only: <name-filter>`) and watch that spec's mock job.
4. The `rpm-packages` branch refreshes automatically; the image picks the
   RPMs up on its next build (the daily build also triggers on this
   workflow's success).

## Rebuilding the RPMs by hand

```bash
# one RPM, host arch
./biglinux-rpms/scripts/build-rpm.sh biglinux-rpms/specs/bigbashview.spec

# everything, in containers
for spec in biglinux-rpms/specs/*.spec; do
  ./biglinux-rpms/scripts/build-rpm.sh "$spec" --mock
done
```
