import { ArrowRightIcon, GithubIcon } from "@/components/icons";
import { asset } from "@/lib/asset";

export function Cta() {
  return (
    <section id="get" className="border-t border-white/5 py-16 md:py-20">
      <div className="mx-auto w-full max-w-6xl px-5 sm:px-6">
        <div className="relative overflow-hidden rounded-[2.5rem] border border-white/10 bg-gradient-to-br from-borealis-violet/25 via-surface-2 to-borealis-cyan/20 p-8 md:p-12">
          <div
            aria-hidden="true"
            className="pointer-events-none absolute -right-20 -top-24 h-64 w-64 rounded-full bg-borealis-pink/25 blur-[90px]"
          />
          <div
            aria-hidden="true"
            className="pointer-events-none absolute inset-0 bg-stars opacity-40"
          />

          <div className="relative flex flex-col items-start gap-8 md:flex-row md:items-center md:justify-between">
            <div className="flex items-start gap-5">
              <img
                src={asset("/brand/mark.png")}
                alt=""
                width={56}
                height={56}
                className="hidden h-14 w-14 drop-shadow-[0_0_36px_rgba(34,211,238,0.45)] sm:block"
              />
              <div>
                <h2 className="text-balance text-2xl font-bold tracking-tight md:text-3xl">
                  Take it for a spin
                </h2>
                <p className="mt-2 max-w-xl text-sm leading-relaxed text-fog">
                  Rebase an existing Fedora Atomic desktop in one command, or boot the
                  live ISO from a USB stick and try the plasma first. Both take a few
                  minutes and leave your home directory alone.
                </p>
              </div>
            </div>

            <div className="flex w-full flex-col gap-3 sm:w-auto sm:flex-row">
              <a
                href="#install"
                className="inline-flex items-center justify-center gap-2 rounded-2xl bg-white px-6 py-3 text-sm font-semibold text-ink transition-colors hover:bg-white/90"
              >
                Get Borealis
                <ArrowRightIcon className="h-4 w-4" />
              </a>
              <a
                href="https://github.com/floatingskies/borealis"
                className="inline-flex items-center justify-center gap-2 rounded-2xl border border-white/20 bg-white/5 px-6 py-3 text-sm font-semibold text-white transition-colors hover:border-white/35"
              >
                <GithubIcon className="h-4 w-4" />
                Star on GitHub
              </a>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
