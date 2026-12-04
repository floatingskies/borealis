// GitHub Pages serves a project site from https://<user>.github.io/<repo>, so
// every site-absolute URL has to carry that prefix. The Pages workflow passes
// it as NEXT_PUBLIC_BASE_PATH; it is empty for the dev server and for a
// deployment at the root of a domain.
const basePath = process.env.NEXT_PUBLIC_BASE_PATH ?? "";

/** Prefixes a site-absolute path ("/brand/logo.png") with the base path. */
export function asset(path: string): string {
  return `${basePath}${path}`;
}
