import { GithubIcon } from "@/components/icons";
import { asset } from "@/lib/asset";

const links = [
  { href: "#stack", label: "Stack" },
  { href: "#desktop", label: "Desktop" },
  { href: "#install", label: "Install" },
  { href: "#faq", label: "FAQ" },
];

export function SiteHeader() {
  return (
    <header className="sticky top-0 z-50 border-b border-white/5 bg-ink/80 backdrop-blur-md">
      <div className="mx-auto flex h-16 w-full max-w-6xl items-center justify-between gap-4 px-5 sm:px-6">
        <a href="#top" className="flex items-center gap-2.5">
          <img src={asset("/brand/mark.png")} alt="" width={32} height={32} className="h-8 w-8" />
          <span className="text-sm font-semibold uppercase tracking-[0.22em]">Borealis</span>
        </a>

        <nav className="hidden items-center gap-7 text-sm text-fog md:flex">
          {links.map((link) => (
            <a key={link.href} href={link.href} className="transition-colors hover:text-white">
              {link.label}
            </a>
          ))}
        </nav>

        <div className="flex items-center gap-2">
          <a
            href="https://github.com/floatingskies/borealis"
            aria-label="Borealis on GitHub"
            className="inline-flex items-center gap-2 rounded-lg border border-line px-3 py-2 text-sm text-fog transition-colors hover:border-white/25 hover:text-white"
          >
            <GithubIcon className="h-4 w-4" />
            <span className="hidden sm:inline">GitHub</span>
          </a>
          <a
            href="#install"
            className="rounded-lg bg-white px-3.5 py-2 text-sm font-semibold text-ink transition-colors hover:bg-white/85"
          >
            Get it
          </a>
        </div>
      </div>
    </header>
  );
}
