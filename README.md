# Borealis

![bluebuild build badge](https://github.com/floatingskies/borealis/actions/workflows/build-daily.yml/badge.svg)

Borealis is [Aurora DX](https://ublue-os.github.io/#aurora) — the KDE Plasma 6
image from [Universal Blue](https://universal-blue.org) — rebuilt as a
**retrogaming and desktop** system in the spirit of
[Bazzite](https://bazzite.gg), using [BlueBuild](https://blue-build.org).

Bazzite's approach is: take Fedora Atomic, put the gaming stack in the image
instead of in a tutorial, and let the desktop be a normal desktop. Borealis does
that on Aurora's base. Steam, Lutris, MangoHud, Gamescope, Gamemode and the
RetroArch/EmulationStation front-ends are already there, controllers work, and
everything above them is plain Plasma 6 with Aurora's own maintenance, ujust
recipes, Secure Boot chain and update/rollback story.

It is a thin overlay on purpose. The rule for anything in this repo is: **if
Aurora already does it, or owns the file, Borealis does not touch it.**

## What is baked in

**The gaming stack.** Steam and Lutris as RPMs from RPM Fusion (so they can see
the layered MangoHud, Gamemode and Gamescope), plus `gamescope`, `gamemode`,
`mangohud` (64- and 32-bit), `goverlay`, `vkBasalt`,
`obs-studio-plugin-vkcapture`, `input-remapper`, HDMI-CEC and the 32-bit Vulkan
stack Steam's Windows games render through. Every package list uses
`skip-unavailable`, so a package that Fedora retires cannot fail a build.

**Controller support.** The `xone` (Xbox wireless dongle, USB) and `xpadneo`
(Bluetooth) kernel modules come from Universal Blue's prebuilt akmods, the same
source Bazzite uses, so nothing is compiled at build time and the modules always
match the shipped kernel. `steam-devices` adds the udev rules for DualSense and
Switch Pro pads, and Input Remapper is enabled for per-device mappings.

**Retrogaming.** RetroArch, EmulationStation-DE, Heroic, Flatseal and Warehouse
install on first boot through flatpak's own preinstall API — nothing is baked
into the image or the ISO, and the apps update normally afterwards. New users
get a `~/ROMs/<system>` skeleton that EmulationStation-DE scans, with a README
explaining the layout. No ROMs are shipped or downloaded.

**The desktop.** Plasma 6 with one compositing default that matters —
`AllowTearing=true`, the same toggle as System Settings → Display & Monitor →
"Allow tearing in fullscreen windows". Nothing else overrides KWin, KDE's fonts
or its animations. The screen stays a screen you can tune yourself.

The default wallpaper is `borealis-snow-forest.jpg` from the `Borealis`
collection baked into the image; all five images (`firewatch-tower`, `morning`,
`snow-forest`, `steeps-of-aurora`, `windwaker-island`) appear in the normal
Plasma wallpaper picker. The login screen uses the same file, and it is applied
to a new user's session exactly once, so you can change it and it stays changed.
System sounds are the classic KDE "Borealis" theme from 2004, which is the only
system-wide KDE default the image sets.

The logo is the Borealis mark from `borealis logo.png` in the repo root, shipped
as `/usr/share/pixmaps/borealis-logo.png` and named by `os-release` as the
default `LOGO`, so Settings → About uses it. The plymouth spinner watermark is
the only pre-rendered copy, at the size the theme draws.

## The login screen (and why it used to be black)

Two overrides in older versions of this repo could leave you on a black screen,
and both are gone. They are documented here because they are exactly the kind of
change this image is not allowed to make again.

1. **The greeter config was truncated.** `set-default-wallpaper.sh` wrote
   `/etc/plasmalogin.conf` from scratch with a single `[Greeter]` group. Plasma
   Login Manager (Fedora 44's default login manager, which replaces SDDM)
   keeps its greeter theme, session and user settings in that file, so the
   greeter started with no theme at all: a black screen with no way to log in.
   `configure-plasma.sh` now writes `/etc/plasmalogin.conf.d/60-borealis-wallpaper.conf`
   and only ever *appends* to the packaged file, for releases that ignore the
   drop-in directory. The packaged settings survive either way.

2. **KWin's compositor backend was forced.** `/etc/xdg/kwinrc` set
   `GLCore=true` and `OpenGLIsUnsafe=false`. `OpenGLIsUnsafe` is KWin's
   *detected* state, not a preference: forcing it made KWin take the OpenGL path
   on GPUs that cannot provide it, so the compositor refused to start. That is
   the black screen with a mouse cursor on it, including when `startplasma` was
   run from a TTY. The file now contains only `AllowTearing=true`.

`validate-recipes.yml` fails the build if either pattern comes back.

Both files come from the image, so rebasing to a build with this fix replaces
them. Only a *local* copy you edited yourself would survive in `/etc`; if you
made one, delete it (`/etc/xdg/kwinrc`, or a `[Greeter]` group you added to
`/etc/plasmalogin.conf`) so the fixed version takes over.

## The image

The image is an overlay on Aurora DX following its image channels.

`ghcr.io/floatingskies/borealis:stable` tracks Aurora's stable stream and is
rebuilt weekly on Tuesdays. `ghcr.io/floatingskies/borealis:latest` tracks
Aurora's latest stream and is rebuilt daily. Both are rechunked with
[chunkah](https://github.com/coreos/chunkah) into at most 256 layers before they
are pushed, so an update downloads only the layers that changed. Rechunking
needs podman, so the build workflows use it as the build driver.

### MacBooks

`ghcr.io/floatingskies/borealis:macbook` is the same image for the Intel MacBook
Air (2012-2017): the gaming stack, plus the Broadcom BCM4322/BCM4360 Wi-Fi
driver (`wl`, from Universal Blue's akmods), the FaceTime HD camera built
against the shipped kernel, and `i915.enable_psr=0` /
`mem_sleep_default=deep` through the `kargs` module so the panel does not
flicker and suspend works. Audio (`snd_hda_intel power_save=0`), fans,
backlight and trackpad come from the kernel. The image is amd64 only; 2018+ T2
models and Apple Silicon are not covered.

## Installing

Install any Fedora Atomic edition first (Kinoite is the easiest match) and then
switch with one command:

```
sudo bootc switch ghcr.io/floatingskies/borealis:latest --enforce-container-sigpolicy
systemctl reboot
```

That is the whole installer. Updates happen automatically in the background from
then on.

Newer users will find it easier to grab the live ISO from the
[Releases](https://github.com/floatingskies/borealis/releases) page, boot it from
a USB stick, and pick Install to Disk. The Anaconda installer offers to enroll
the Universal Blue Secure Boot key along the way. Those ISOs are built on demand
by the Build Live ISOs workflow using the same installer toolchain as Universal
Blue's own images, and are published with the checksums, the cosign signature
and the provenance attestation attached.

If you have podman on some other machine and do not want to wait on CI, this
creates an offline install ISO locally:

```
./download-iso.sh borealis stable
```

## Building locally

```
./build-image.sh borealis-stable.yml
```

This is the shared BlueBuild script from the Universal Blue templates, so either
the recipe file or its short name works. You need the bluebuild CLI
(`curl --proto '=https' --tlsv1.2 -sSf https://sh.blue-build.org | sh`).

To reproduce the CI rechunking locally, build with podman and ask bluebuild for
chunkah, since chunkah is a post-build step and refuses the default driver:

```
BB_BUILD_CHUNKAH=true bluebuild build --build-driver podman recipes/borealis-stable.yml
```

## Verifying

The images are signed with cosign. The public key sits at `cosign.pub` in the
repo, and the live ISOs carry the signature and attestation files.

The signing key must be unencrypted: cosign cannot use a passphrase-protected
key in CI, and that is what `SIGNING_SECRET` has to hold. Generate the pair with
an empty passphrase, put the private key in the repository secret, and commit
the matching public key:

```
COSIGN_PASSWORD="" cosign generate-key-pair
gh secret set SIGNING_SECRET < cosign.key
```

`cosign.key` and `cosign.private` are gitignored and must never be committed.
The build fails with `Unable to find private/public key pair` when
`SIGNING_SECRET` is unset, and image verification fails when `cosign.pub` does
not match the key in the secret. Rotating the pair replaces `cosign.pub`, so
images and ISOs signed with the previous key no longer verify; the old public
key stays readable in git history.

## How the repo is laid out

The recipes folder holds the three channel files, `borealis-latest.yml`,
`borealis-stable.yml` and `borealis-macbook.yml`, and every feature is its own
small file under `recipes/features/`. `recipes/features/borealis.yml` is the one
module list every Borealis channel builds from, so a feature can never reach one
channel and miss the others.

| Feature | What it owns |
| --- | --- |
| `system-files.yml` | cosign policy and everything under `files/system/` |
| `branding.yml` | the logo and the plymouth watermark |
| `gaming.yml` | Steam and the gaming package list, controller akmods |
| `desktop.yml` | the login screen and the default wallpaper |
| `flatpaks.yml` | first-boot Flatpaks (`preinstall.d`, flatpak's own API) |
| `emulation.yml` | the `~/ROMs` skeleton for new users |
| `macbook.yml` | Intel MacBook Air hardware support |

Static files live under `files/` and get copied verbatim into the image by the
`system-files` feature. Shell scripts referenced by recipes sit in
`files/scripts/` (build time) or `files/system/usr/libexec/borealis/` (run time,
in the session). `files/branding/` holds the sizes rendered from the artwork,
because builds never resize or download artwork. The installer folder is the
titanoboa live ISO builder, and the GitHub workflows validate the recipes, build
the images and the ISOs, and publish the releases.

Every recipe in `recipes/` is a Borealis channel and every feature it includes
exists. The floatfin and floatite recipes that used to live here referenced
feature files that had already been deleted; they were removed instead of
rewritten, because propping them up would mean maintaining a second GNOME
product line from this repo. `website/` is the static site for the separate
[Floatfin](https://github.com/floatingskies/floatfin) project and is not built,
validated or deployed by any workflow here.

## First-boot Flatpaks

The list is `files/system/usr/share/flatpak/preinstall.d/borealis.preinstall`, a
GKeyFile that flatpak's own `flatpak-preinstall.service` reads on first boot.
Nothing is baked into the image or the ISO; the apps land in `/var/lib/flatpak`,
update normally afterwards, and a user who uninstalls one is not given it back.
Editing that one file is all it takes to change what new systems get.
Note that the parser discards the whole file on a malformed line: one
`[Flatpak Preinstall <app-id>]` section per app, `Branch=stable`, `#` comments.

## Maintaining this repo

The rules, so this stays a hobby project and not a job:

- One feature is one file in `recipes/features/`, and adding a feature to the
  image is one `- from-file` line in `recipes/features/borealis.yml`.
- Never override what Aurora owns. Its MOTD, shell greeting, pixmaps, fonts and
  developer package list stay Aurora's. Two owners for one file is how an
  overlay drifts and breaks on the next upstream update.
- Never truncate a config file a package ships. Use a drop-in directory when one
  exists, append when it does not, and let the packaged defaults win otherwise.
- Never force a hardware feature on (a compositor backend, a GPU workaround).
  Detected state keys belong to the software that detects them.
- Nothing in a build may need the network unless there is no alternative, and no
  build step may write to `/var`, `/home` or the bootloader. First-boot concerns
  belong in a systemd unit or an autostart entry.
- Prefer a declarative module (`files`, `dnf`, `akmods`, `kargs`, `systemd`,
  `script`) to a shell script that reimplements it.
- Every script starts with `set -euo pipefail`, and the validate workflow runs
  shellcheck over all of them.
- The titanoboa action in the ISO workflow is pinned on purpose and should only
  be bumped together with a tested ISO build.
- If something user visible changes, update this README.

## License

MIT. Use it, change it, ask me if you want something in it.
