import { ArrowDownIcon, GithubIcon } from "@/components/icons";
import { asset } from "@/lib/asset";

export function Hero() {
  return (
    <section id="top" className="relative isolate overflow-hidden">
      <div aria-hidden="true" className="pointer-events-none absolute inset-0 -z-10">
        <div className="absolute inset-0 bg-stars opacity-60 [mask-image:radial-gradient(ellipse_at_top,black,transparent_75%)]" />
        <div className="absolute inset-0 bg-grid opacity-40 [mask-image:radial-gradient(ellipse_at_top,black,transparent_70%)]" />
        <div className="absolute -top-64 left-1/2 h-[620px] w-[900px] -translate-x-1/2 rounded-full bg-borealis-violet/30 blur-[140px]" />
        <div className="absolute -left-40 top-24 h-[380px] w-[380px] rounded-full bg-borealis-cyan/20 blur-[120px]" />
        <div className="absolute -right-36 top-0 h-[360px] w-[360px] rounded-full bg-borealis-pink/20 blur-[120px]" />
      </div>

      <div className="mx-auto flex w-full max-w-4xl flex-col items-center gap-6 px-5 pb-14 pt-16 text-center sm:px-6 md:pb-20 md:pt-24">
        <img
          src={asset("/brand/logo.png")}
          alt="Borealis: a pixel-art whale curled inside an aurora swirl"
          width={462}
          height={480}
          className="h-36 w-auto drop-shadow-[0_0_80px_rgba(109,74,255,0.55)] md:h-52"
        />

        <p className="rounded-full border border-white/10 bg-white/5 px-4 py-1.5 text-[11px] uppercase tracking-[0.22em] text-fog backdrop-blur">
          Aurora DX · KDE Plasma 6 · retrogaming
        </p>

        <h1 className="text-balance text-5xl font-extrabold tracking-tight md:text-7xl">
          <span className="text-gradient">Borealis</span>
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
            className="inline-flex items-center justify-center gap-2 rounded-2xl bg-gradient-to-r from-borealis-violet via-borealis-blue to-borealis-cyan px-7 py-3.5 text-sm font-semibold text-white shadow-xl shadow-borealis-violet/30 transition-transform hover:scale-[1.02] active:scale-[0.99]"
          >
            Get Borealis
            <ArrowDownIcon className="h-4 w-4" />
          </a>
          <a
            href="https://github.com/floatingskies/borealis"
            className="inline-flex items-center justify-center gap-2 rounded-2xl border border-line bg-surface/60 px-7 py-3.5 text-sm font-semibold text-white backdrop-blur transition-colors hover:border-white/25 hover:bg-surface-2/70"
          >
            <GithubIcon className="h-4 w-4" />
            Browse the repo
          </a>
        </div>

        <p className="text-xs text-fog/70">
          Free, MIT licensed, rebuilt daily from Aurora&apos;s latest channel.
        </p>
      </div>

      {/* Bazzite puts a device shot under the hero; Aurora's sky is the shot here,
          framed the way the rest of the page is drawn. */}
      <div className="mx-auto w-full max-w-5xl px-5 pb-20 sm:px-6 md:pb-28">
        <div className="rounded-[2rem] bg-gradient-to-br from-borealis-violet/60 via-borealis-blue/30 to-borealis-pink/50 p-px shadow-[0_50px_140px_-50px_rgba(109,74,255,0.75)]">
          <div className="overflow-hidden rounded-[2rem] border border-white/5 bg-ink">
            <div className="flex items-center gap-2 border-b border-white/5 px-5 py-3">
              <span className="h-2.5 w-2.5 rounded-full bg-borealis-pink/70" />
              <span className="h-2.5 w-2.5 rounded-full bg-borealis-amber/70" />
              <span className="h-2.5 w-2.5 rounded-full bg-borealis-green/70" />
              <span className="ml-2 font-mono text-[11px] text-fog/70">
                borealis-dx · Plasma 6 · Windwaker Island
              </span>
            </div>
            <img
              src={asset("/wallpapers/windwaker-island.jpg")}
              alt="The Windwaker Island wallpaper, the Borealis desktop as it ships"
              width={1600}
              height={900}
              className="aspect-[16/9] w-full object-cover"
            />
          </div>
        </div>
      </div>
    </section>
  );
}
