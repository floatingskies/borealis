# borealis.dev (website)

The Borealis site, built the same way [Aurora's own
site](https://github.com/get-aurora-dev/aurora-web) is: Next.js (App Router),
React, Tailwind CSS v4, and a static export, so the output is plain
HTML/CSS/JS with no server component.

```
bun install
bun run dev      # http://127.0.0.1:3000
bun run build    # writes out/
bun run preview  # serve out/ on :3000
```

Content lives in the section components under `components/sections/`. Brand
assets in `public/brand/` are downscaled from `../borealis logo.png`, and
`public/wallpapers/` from the collection in
`../files/system/usr/share/backgrounds/Borealis/`; regenerate them with
ImageMagick if the artwork changes.

## GitHub Pages

`.github/workflows/deploy-website.yml` builds this folder and publishes `out/`
on every push to `main` that touches the site. Two things make a static export
work from a subdirectory:

- **The base path.** A project site is served from
  `https://<user>.github.io/<repository>`, and a static export cannot discover
  that at runtime. The workflow passes `NEXT_PUBLIC_BASE_PATH` (from
  `actions/configure-pages`) into `next.config.mjs`, which sets `basePath` and
  `assetPrefix`. Every hand-written asset URL goes through `asset()` in
  `lib/asset.ts` so it picks up the same prefix; `next/font` and `/_next/` are
  handled by Next itself.
- **`.nojekyll`.** In `public/`, so Pages serves the `_next/` directory instead
  of running it through Jekyll.

`SITE_URL` is the origin only (`https://<user>.github.io`), used for the social
preview image; the base path is already part of the asset URL. Locally and on a
root or custom-domain deployment both variables are unset and the site is served
from `/`.

One-time setup: in the repository settings, set **Pages → Build and deployment
→ Source** to **GitHub Actions**. Nothing else needs configuring; the workflow
uses the Pages deployment API, not a `gh-pages` branch.
