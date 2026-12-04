import { GithubIcon } from "@/components/icons";
import { asset } from "@/lib/asset";

const links = [
  { href: "https://github.com/floatingskies/borealis", label: "Repository" },
  { href: "https://github.com/floatingskies/borealis/releases", label: "Releases" },
  { href: "https://docs.getaurora.dev", label: "Aurora docs" },
  { href: "https://bazzite.gg", label: "Bazzite" },
  { href: "https://blue-build.org", label: "BlueBuild" },
];

export function Footer() {
  return (
    <footer className="relative mt-8 border-t border-white/5 bg-surface/40">
      <div
        aria-hidden="true"
        className="absolute inset-x-0 top-0 h-px bg-gradient-to-r from-transparent via-borealis-violet/60 to-transparent"
      />
      <div className="mx-auto flex w-full max-w-6xl flex-col gap-8 px-5 py-14 sm:px-6 md:flex-row md:items-start md:justify-between">
        <div className="max-w-sm">
          <div className="flex items-center gap-2.5">
            <img src={asset("/brand/mark.png")} alt="" width={28} height={28} className="h-7 w-7" />
            <span className="text-sm font-semibold uppercase tracking-[0.22em]">
              Borealis
            </span>
          </div>
          <p className="mt-4 text-sm leading-relaxed text-fog">
            A personal remix of Aurora DX, built with BlueBuild and signed with cosign.
            An unofficial project, not affiliated with Universal Blue, KDE or the Fedora
            Project.
          </p>
        </div>

        <nav aria-label="Elsewhere" className="flex flex-col gap-2 text-sm">
          {links.map((link) => (
            <a
              key={link.href}
              href={link.href}
              className="text-fog transition-colors hover:text-white"
            >
              {link.label}
            </a>
          ))}
        </nav>

        <a
          href="https://github.com/floatingskies/borealis"
          className="inline-flex h-10 w-10 items-center justify-center rounded-xl border border-line text-fog transition-colors hover:border-borealis-cyan/50 hover:text-white"
          aria-label="Borealis on GitHub"
        >
          <GithubIcon />
        </a>
      </div>
      <div className="border-t border-white/5 px-5 py-5 text-center text-xs text-fog/60 sm:px-6">
        MIT licensed · built with Next.js and Tailwind, the way Aurora and Bazzite build
        theirs
      </div>
    </footer>
  );
}
