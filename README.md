# BigLinux packaging lab (WIP)

> **Work in progress.** This repo used to build a Fedora image (`big-fedora`)
> and live ISOs from it. Those components are being removed: the point of the
> repo is now to be the place where BigLinux apps get packaged for formats a
> normal user can install, with CI doing the building.

The distro layer is gone (image recipes, the titanoboa ISO installer, the
`biglinux-rpms/` RPM tree and their workflows). What remains is the part that
was always the actual work: turning BigLinux upstream sources into something
installable.

## What is here

| Directory | What it does |
|---|---|
| `flatpaks/` | BigLinux apps as Flatpak manifests, built by `.github/workflows/build-flatpaks.yml` |
| `appimages/` | The same idea for AppImages (new, in progress) |

Both directories hold one YAML recipe per app, and both are built by a
workflow that discovers `*.yml` automatically: adding a file is all it takes
to add an app to CI. Results land in rolling releases (`flatpaks`, `appimages`)
so there is one stable download URL per format.

## State of the migration

- **Flatpaks** — working. `br.com.biglinux.bigsearch`,
  `.BigControlCenter`, `.audio.converter`, `.converter`, `.bigocrpdf` and
  `.webapps`.
- **AppImages** — scaffolding only. `appimages/lib/build_appimage.py` turns a
  recipe into an AppDir and packages it, and
  `br.com.biglinux.bigsearch.yml` is the first recipe. It has not been
  validated end to end yet, and there is no `build-appimages.yml` workflow.
- **Remaining references to the deleted image layer** — a few comments in
  `flatpaks/*.yml` and `build-flatpaks.yml` still point at `recipes/features/`
  and `files/`. They are stale comments only; nothing reads those paths.

## Layout

```
flatpaks/                 Flatpak manifests, one per app
  modules/                shared flatpak-builder modules (mpv and friends)
  patches/                patches applied to pinned upstream tarballs
  i18n/                   translation templates for the patched apps
appimages/                AppImage recipes, one per app
  lib/build_appimage.py   recipe -> AppDir -> .AppImage
.github/workflows/        the CI that builds both formats
```