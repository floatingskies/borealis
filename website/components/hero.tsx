import { ArrowDownIcon, GithubIcon } from "@/components/icons";
import { asset } from "@/lib/asset";

export function Hero() {
  return (
    <section id="top" className="relative isolate overflow-hidden">
      <div aria-hidden="true" className="pointer-events-none absolute inset-0 -z-10">
        <div className="absolute inset-0 bg-grid opacity-70 [mask-image:radial-gradient(ellipse_at_top,black,transparent_72%)]" />
        <div className="absolute -top-56 left-1/2 h-[560px] w-[840px] -translate-x-1/2 rounded-full bg-borealis-violet/25 blur-[130px]" />
        <div className="absolute -left-32 top-32 h-[360px] w-[360px] rounded-full bg-borealis-cyan/20 blur-[110px]" />
        <div className="absolute -right-28 top-10 h-[320px] w-[320px] rounded-full bg-borealis-pink/20 blur-[110px]" />
      </div>

      <div className="mx-auto flex w-full max-w-4xl flex-col items-center gap-6 px-5 pb-20 pt-16 text-center sm:px-6 md:pb-28 md:pt-24">
        <img
          src={asset("/brand/logo.png")}
          alt="Borealis: a pixel-art whale curled inside an aurora swirl"
          width={462}
          height={480}
          className="h-40 w-auto drop-shadow-[0_0_70px_rgba(109,74,255,0.5)] md:h-56"
        />

        <p className="rounded-full border border-white/10 bg-white/5 px-4 py-1.5 text-[11px] uppercase tracking-[0.2em] text-fog">
          Aurora DX · KDE Plasma 6 · retrogaming
        </p>

        <h1 className="text-balance text-5xl font-extrabold tracking-tight md:text-7xl">
          Borealis
        </h1>

        <p className="max-w-2xl text-balance text-lg leading-relaxed text-fog md:text-xl">
          Aurora, rebuilt for the couch. RetroArch, EmulationStation-DE and RetroDECK
          are a first boot away, Xbox and generic USB controllers already work, and the
          desktop underneath is plain Plasma 6 on a signed, updateable Fedora Atomic
          base.
        </p>

        <div className="flex w-full flex-col justify-center gap-3 pt-2 sm:w-auto sm:flex-row">
          <a
            href="#install"
            className="inline-flex items-center justify-center gap-2 rounded-xl bg-gradient-to-r from-borealis-violet to-borealis-cyan px-6 py-3 text-sm font-semibold text-white shadow-lg shadow-borealis-violet/25 transition-transform hover:scale-[1.02] active:scale-[0.99]"
          >
            Get Borealis
            <ArrowDownIcon className="h-4 w-4" />
          </a>
          <a
            href="https://github.com/floatingskies/borealis"
            className="inline-flex items-center justify-center gap-2 rounded-xl border border-line bg-surface/60 px-6 py-3 text-sm font-semibold text-white transition-colors hover:border-white/25"
          >
            <GithubIcon className="h-4 w-4" />
            Browse the repo
          </a>
        </div>

        <p className="text-xs text-fog/70">
          Free, MIT licensed, rebuilt daily from Aurora&apos;s latest channel.
        </p>
      </div>
    </section>
  );
}
