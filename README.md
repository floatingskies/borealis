# Borealis

![bluebuild build badge](https://github.com/floatingskies/borealis/actions/workflows/build-daily.yml/badge.svg)

Borealis is [Aurora DX](https://ublue-os.github.io/#aurora) — the KDE Plasma 6
image from [Universal Blue](https://universal-blue.org) — rebuilt as a
**retrogaming and desktop** system in the spirit of
[Bazzite](https://bazzite.gg), using [BlueBuild](https://blue-build.org).

Bazzite's approach is: take Fedora Atomic, put the gaming stack in the image
instead of in a tutorial, and let the desktop be a normal desktop. Borealis does
that on Aurora's base, aimed at retrogaming rather than at modern PC games: the
emulators arrive on first boot, controllers work, and everything above them is
plain Plasma 6 with Aurora's own maintenance, ujust recipes, Secure Boot chain
and update/rollback story.

It is a thin overlay on purpose. The rule for anything in this repo is: **if
Aurora already does it, or owns the file, Borealis does not touch it.**

## What is baked in

**The retrogaming host layer.** The emulators are Flatpaks (see below), so the
image itself carries what they talk to on the host: `libcec` for HDMI-CEC,
`game-devices-udev` for pad permissions, `input-remapper` and `antimicrox` for
the pads that need mapping, and `evtest`/`vulkan-tools` for working out what the
machine actually has. Every package list uses `skip-unavailable`, so a package
that Fedora retires cannot fail a build.

**There is no Steam here.** No Steam, Lutris, Gamescope, MangoHud, Gamemode,
GOverlay, vkBasalt or Heroic. Modern PC gaming needs Bazzite's kernel, gaming
session and handheld tooling; this image is for emulators, and Steam as a
Flatpak is one `flatpak install` away for anyone who wants both.

**Controller support.** Aurora DX already ships Universal Blue's prebuilt
controller akmods, so `kmod-xone` (Xbox wireless dongle, USB) is in the base
image and matched to the kernel the base ships. Borealis does not layer its own
copy: a second `kmod-xone` is a hard dnf conflict (`already installed`), and
upstream's current `kmod-xpadneo` requires an `xpadneo-kmod-common` version that
its repo does not publish, so an akmods module here failed the build before it
ever reached the package list. On the host side, `game-devices-udev` brings the
udev rules and uaccess tags that let a generic USB HID gamepad be read without
root, `input-remapper` is enabled for per-device mappings, and `antimicrox`
handles pads that report no layout at all. Xbox pads over USB and Bluetooth also
use Fedora's in-kernel `xpad` driver.

**Retrogaming.** RetroArch, EmulationStation-DE, RetroDECK, Flatseal and
Warehouse install on first boot through flatpak's own preinstall API — nothing
is baked into the image or the ISO, and the apps update normally afterwards. New
users get a `~/ROMs/<system>` skeleton that all three front-ends scan, with a
README explaining the layout. No ROMs are shipped or downloaded.

**Machines without Vulkan.** RetroDECK needs Vulkan by design; RetroArch does
not. If the machine has no Vulkan ICD at all, `retro-video-fallback.sh` rewrites
`video_driver` to `gl` in that user's RetroArch config once, on first login, and
touches nothing else — the same "detect, adjust once, never force" rule the
login screen follows.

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
default `LOGO`, so Settings → About uses it. The same mark replaces the distro
branding Aurora ships: its pixmaps (`system-logo`, the `fedora-logo` banners and
`aurora-banner.svg`), the icon theme's distribution logo (`distributor-logo`,
which `auroralogo-*` and `start-here` point at) and the logo in the Plasma
startup splash. Builds never resize artwork, so every slot gets a copy rendered
at the size it draws, or an SVG wrapping that render.

Both Plasma look-and-feel packages are covered, not just the dark one: `Aurora
Light` is a package of its own with its own splash vector, so it gets the same
asset and boots with the Borealis mark too. The thumbnails the Global Theme
picker draws come from `contents/previews/` in those packages - Aurora's own
desktop screenshots - so the copies here are those screenshots with the Borealis
mark where the app launcher sits in the panel, plus a splash thumbnail drawn
from the Borealis splash.

The Plasma splash is patched by its asset, not by its code: Aurora's
`Splash.qml` draws `contents/splash/images/aurora_logo.svgz`, so that one file
is what this image replaces. The plymouth spinner watermark is pre-rendered at
the size the theme draws, and `/etc/plymouth/plymouthd.conf` names that theme
(`spinner`) as the boot splash. Fedora's own default is `bgrt`, which ships no
artwork and simply draws whatever image the BIOS provides: on a machine whose
firmware has none that is a black screen with the boot messages in grey and the
throbber, and no Borealis logo. Naming the theme is what puts the watermark on the screen; the file was there,
unused, until it did.

## The login shell, the About page and the updates

**No login banner.** Aurora prints its MOTD (`/usr/share/ublue-os/motd`, drawn
by `ublue-motd`) from `/etc/profile.d/ublue-motd.sh` and again from fish's
`fish_greeting`. Both hooks are overridden with an empty one: `ublue-motd` still
prints the banner if you run it, but opening a terminal no longer does. The
branding that used to live in the banner lives in `fastfetch`, which every
interactive shell already runs.

**fastfetch draws the mark.** `/usr/share/ublue-os/fastfetch.jsonc` is Aurora's
config with one change: the logo is `/usr/share/ublue-os/borealis-ansi-logo.txt`,
the Borealis mark as truecolour half-block ANSI art - two source pixels per
character cell, 24-bit colour each. It is generated from
`files/branding/borealis-logo.png` the way chafa would, at build time, so
nothing has to render an image at login and no libchafa is needed at runtime.
The image line next to it reads `borealis-dx:<tag>`: `/usr/libexec/borealis/image-info.sh`
prints that, because `/usr/share/ublue-os/image-info.json` still says
`aurora-dx` and `uupd` reads that same file to update the system, so it is not
the place to rename anything. Aurora's own popularity counters (its weekly user
and Bazaar install numbers) are not in this config either; they are numbers
about Aurora, not about this image.

**About this System says Borealis.** Aurora ships `/etc/xdg/kcm-about-distrorc`
naming itself and with no version at all. `configure-about.sh` writes that file
from the image's own `/usr/lib/os-release`, so the page reads `Borealis` and
`45`, and the number follows the base when it moves to the next Fedora instead
of being a hard-coded lie.

**brew is not updated by `uupd`.** `uupd` decides which account to run
`brew update` as by looking at the owner of the Homebrew prefix, not at who owns
the Cellar. Where those differ - a prefix extracted by `brew-setup.service` and
repaired by hand, for instance - every run ends with
`Error: /home/linuxbrew/.linuxbrew/Cellar is not writable` and `uupd` exits 1,
which is the "Some System Updates Failed" notification. `/etc/uupd/config.json`
turns that module off and `features/updates.yml` enables the `brew-update` timer
that ships in the image instead; it runs as the desktop user, which is the
account that owns the Cellar. System and Flatpak updates stay with `uupd`.

## Older hardware

`features/low-end.yml` is the same shape as Floatblue's `low-end` feature, with
a Plasma payload and a retrogaming exception list:

| Piece | What it does |
| --- | --- |
| zram | `min(ram / 2, 4096)` of zstd-compressed swap in RAM instead of disk thrashing |
| earlyoom | kills the largest offender at 5% free memory, and is told to keep the compositor |
| tuned | the tuning engine, enabled here; `power-profiles-daemon` is not installed and Plasma's power settings talk to Aurora's `tuned-ppd` |
| journald caps | 128M on disk, 64M in RAM, so logs cannot eat a small disk |
| sysctl | `swappiness=10`, `page-cluster=0`, `vfs_cache_pressure=50`, `fq` + `bbr` |
| modprobe | the secureblue-derived module blacklist, minus every module a controller, Flatpak, disc image, share or VM needs |

`systemd-oomd` is masked in that feature: it and earlyoom watch the same memory
margin, and earlyoom is the one with the avoid/prefer lists in
`/etc/default/earlyoom`.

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

3. **The greeter account had no shadow entry.** This one is not a setting this
   repo wrote: Plasma Login Manager runs its greeter as the static user
   `plasmalogin`, declared in `/usr/lib/passwd` rather than created by
   systemd-sysusers, and `bootc-sysusers-shadow-sync.service` rebuilds
   `/etc/shadow` and `/etc/gshadow` from sysusers on every boot. With no entry
   there, `pam_unix` cannot do account management for it
   (`user@966.service: Main process exited, code=exited, status=224/PAM`), the
   greeter's own `systemd --user` never starts, and the screen stays black —
   with or without a greeter theme, which is why changing the theme never fixed
   it. Fedora ships a workaround, but it runs once and leaves a stamp in `/etc`,
   so on a machine that booted any other image before this one it is skipped
   (`unmet condition check`) and never runs again. `greeter-shadow.sh` runs after
   the sysusers sync and before the display manager, on every boot, and only
   appends the missing `plasmalogin` line; it never rewrites or removes an entry,
   so real passwords are untouched. `plasma-setup`, Aurora's first-run wizard,
   has the same missing entry and is deliberately not given one: it is not a
   login screen, and the next section stops it from taking the boot at all.

`validate-recipes.yml` fails the build if either pattern comes back.

Both files come from the image, so rebasing to a build with this fix replaces
them. Only a *local* copy you edited yourself would survive in `/etc`; if you
made one, delete it (`/etc/xdg/kwinrc`, or a `[Greeter]` group you added to
`/etc/plasmalogin.conf`) so the fixed version takes over.

## The first-run wizard, and the greeter's login shell

Aurora DX boots into KDE's Plasma Setup, the "Make Plasma yours" wizard, before
the login manager, and it does that by autologging the static `plasma-setup`
account into a Plasma session. That is right on a fresh install and wrong on a
machine that already has a user: here the account has no shadow entry (see
above), so every boot logs `Autologin failed!` and stops there, and with the
account made loggable it would get through and put the wizard in front of you
instead of your login screen.

The wizard's own switch for this is the `/etc/plasma-setup-done` flag file,
which it creates when you finish it and which makes `plasma-setup.service` skip
itself. `plasma-setup-off.sh` creates that flag, and deletes the
`99-plasma-setup.conf` autologin that bootutil left in
`/etc/plasmalogin.conf.d/` (and in `/etc/sddm.conf.d/` on bases that still use
SDDM), from `borealis-plasma-setup-off.service`, ordered before the wizard and
the display manager. Plasma Setup stays installed and stays in the application
menu; this only keeps it off the boot.

The login manager also starts its session through a non-interactive login
shell running as `xdm_t`, and ublue's `/etc/profile.d/brew.sh` called `brew` in
every login shell. The Homebrew prefix lives under a user's home, so that call
is an SELinux denial on every login (`AVC denied { execute } … name="brew" …`,
with `scontext=…:xdm_t`). The copy this image ships is upstream's script with one
condition in front of it: `$-` must contain `i`, so only an interactive shell,
and never root, puts Homebrew on the PATH. `validate-recipes.yml` fails if that
condition goes away.

## The image

The image is an overlay on Aurora DX following its image channels.

`ghcr.io/floatingskies/borealis:stable` tracks Aurora's stable stream and is
rebuilt weekly on Tuesdays. `ghcr.io/floatingskies/borealis:latest` tracks
Aurora's latest stream and is rebuilt daily. Both are rechunked with
[chunkah](https://github.com/coreos/chunkah) into at most 256 layers before they
are pushed, so an update downloads only the layers that changed. Rechunking
needs podman, so the build workflows use it as the build driver.

There is no arm64 image, and that is a property of the base rather than an
omission: Aurora DX is published for x86_64 only, so there is no ARM base to
overlay, and an ARM build would have to start from a different (GNOME or stock
Kinoite) base and would no longer be this image. Raspberry Pi boards, Apple
Silicon, ARM laptops and ARM handhelds cannot run Borealis.

### MacBooks

`ghcr.io/floatingskies/borealis:macbook` is the same image for the Intel MacBook
Air (2012-2017): the retrogaming stack, plus the Broadcom BCM4322/BCM4360 Wi-Fi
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
the Universal Blue Secure Boot key along the way. Those ISOs are built with the
same installer toolchain as Universal Blue's own images, and are published with
the checksums, the cosign signature and the provenance attestation attached.

Each ISO is its own dated release, named after the day it was built and the
channel it contains:

| Release | Built | From |
| --- | --- | --- |
| `iso-<date>-latest` | daily, after the daily image build | `borealis:latest` |
| `iso-<date>-macbook` | daily, after the daily image build | `borealis-macbook:latest` |
| `iso-<date>-stable` | weekly (Tuesday), after the weekly image build | `borealis:stable` |

The ISO jobs run from `build-daily.yml` and `build-weekly.yml` through the
reusable `build-iso.yml`, so an ISO can only be published for an image that was
actually built and pushed. A push or a pull request rebuilds the image but does
not produce an ISO; re-running the same day's workflow replaces that day's
release instead of adding a duplicate. The workflow can also be dispatched by
hand, where the default input builds the `latest` ISO only.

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
| `low-end.yml` | zram, earlyoom, tuned, the journald caps, the sysctl knobs and the module blacklist |
| `updates.yml` | who updates what: `uupd` for the system and Flatpaks, the packaged brew timer for brew |
| `branding.yml` | the logo, Aurora's pixmaps and distro icons, the Plasma splash, the plymouth watermark and the About page |
| `retro.yml` | the retrogaming host packages and controller tooling |
| `desktop.yml` | the login screen, the default wallpaper and the boot wizard |
| `flatpaks.yml` | first-boot Flatpaks (`preinstall.d`, flatpak's own API) |
| `emulation.yml` | the `~/ROMs` skeleton and the non-Vulkan fallback |
| `macbook.yml` | Intel MacBook Air hardware support |

Static files live under `files/` and get copied verbatim into the image by the
`system-files` feature. Shell scripts referenced by recipes sit in
`files/scripts/` (build time) or `files/system/usr/libexec/borealis/` (run time,
in the session). `files/branding/` holds the sizes rendered from the artwork
(`pixmaps/`, `icons/` and the splash), because builds never resize or download
artwork. The installer folder is the titanoboa live ISO builder, and the GitHub
workflows validate the recipes, build the images and the ISOs, and publish the
releases.

Every recipe in `recipes/` is a Borealis channel and every feature it includes
exists. The floatfin and floatite recipes that used to live here referenced
feature files that had already been deleted; they were removed instead of
rewritten, because propping them up would mean maintaining a second GNOME
product line from this repo.

`website/` is the Borealis site, built the way Aurora's own site is: Next.js
(App Router), React, Tailwind CSS v4, exported statically. The design mixes the
two sites it sits between: Aurora's palette and starfield in the hero, and
Bazzite's shape language around it - a floating pill header, chunky rounded
cards with an accent colour each, a framed desktop shot under the hero and a
gradient call-to-action band above the FAQ. `cd website && bun
install && bun run dev` gives you the dev server, and `bun run build` writes
`out/`, which is plain HTML and can be served by any static host. Brand and
wallpaper images there are downscaled copies of the artwork in `files/`.

`deploy-website.yml` publishes `website/out` to GitHub Pages on every push to
`main` that touches the site. A project site is served from `/<repository>`, and
a static export cannot discover that at runtime, so the workflow passes it as
`NEXT_PUBLIC_BASE_PATH` and every asset URL goes through `website/lib/asset.ts`.
Set the repository's Pages source to **GitHub Actions** once; the site then
lands at `https://floatingskies.github.io/borealis/`.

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
- Never override what Aurora owns. Its fonts and developer package list stay
  Aurora's, and a file Aurora ships is only replaced where branding needs it
  (pixmaps, icon theme, splash, login banner hooks, fastfetch config, About
  page) or where a section of this README says so. Two owners for one file is
  how an overlay drifts and breaks on the next upstream update.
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
