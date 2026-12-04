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
    <header className="sticky top-0 z-50 px-4 pt-3 sm:px-6 sm:pt-4">
      <div className="mx-auto flex h-16 w-full max-w-6xl items-center justify-between gap-4 rounded-2xl border border-white/10 bg-ink/75 px-3 shadow-lg shadow-black/20 backdrop-blur-xl sm:px-4">
        <a href="#top" className="flex items-center gap-2.5">
          <span className="rounded-xl bg-gradient-to-br from-borealis-violet/40 to-borealis-cyan/30 p-px">
            <img
              src={asset("/brand/mark.png")}
              alt=""
              width={32}
              height={32}
              className="h-8 w-8 rounded-[11px] bg-ink/80 p-0.5"
            />
          </span>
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
            className="inline-flex items-center gap-2 rounded-xl border border-line px-3 py-2 text-sm text-fog transition-colors hover:border-white/25 hover:text-white"
          >
            <GithubIcon className="h-4 w-4" />
            <span className="hidden sm:inline">GitHub</span>
          </a>
          <a
            href="#install"
            className="rounded-xl bg-gradient-to-r from-borealis-violet to-borealis-cyan px-4 py-2 text-sm font-semibold text-white shadow-lg shadow-borealis-violet/25 transition-transform hover:scale-[1.02]"
          >
            Get it
          </a>
        </div>
      </div>
    </header>
  );
}
