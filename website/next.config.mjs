/** @type {import('next').NextConfig} */
// A GitHub Pages project site lives under /<repository>, and the prefix cannot
// be discovered at runtime from a static export, so the Pages workflow passes
// it in. Unset (the dev server, a root deployment or a custom domain), the site
// is served from /.
const basePath = process.env.NEXT_PUBLIC_BASE_PATH || undefined;

const nextConfig = {
  // Static export: the build writes `out/` as plain HTML/CSS/JS, so the site
  // can be served by anything (GitHub Pages, a bucket, `python3 -m http.server`)
  // without a Node server.
  output: "export",
  images: { unoptimized: true },
  // Pages serves /about/ from about/index.html, which is what this emits.
  trailingSlash: true,
  basePath,
  assetPrefix: basePath,
};

export default nextConfig;
