const stack = [
  "RetroArch",
  "EmulationStation-DE",
  "RetroDECK",
  "libretro cores",
  "Input Remapper",
  "AntiMicroX",
  "game-devices-udev",
  "kmod-xone",
  "HDMI-CEC",
  "~/ROMs",
  "Plasma 6",
  "Flatpak",
  "bootc",
  "BlueBuild",
  "cosign",
];

const dots = [
  "bg-borealis-cyan",
  "bg-borealis-pink",
  "bg-borealis-violet",
  "bg-borealis-green",
  "bg-borealis-amber",
  "bg-borealis-blue",
];

export function StackStrip() {
  return (
    <div id="stack" className="scroll-mt-28 border-y border-white/5 bg-surface/50">
      <div className="mx-auto w-full max-w-6xl px-5 py-8 sm:px-6">
        <p className="text-center text-[11px] uppercase tracking-[0.22em] text-fog/70">
          In the image, or installed by it on first boot
        </p>
        <ul className="mt-5 flex flex-wrap justify-center gap-2">
          {stack.map((name, index) => (
            <li
              key={name}
              className="inline-flex items-center gap-2 rounded-full border border-line bg-white/[0.04] px-3.5 py-1.5 font-mono text-[12px] text-fog transition-colors hover:border-white/20 hover:text-white"
            >
              <span className={`h-1.5 w-1.5 rounded-full ${dots[index % dots.length]}`} />
              {name}
            </li>
          ))}
        </ul>
      </div>
    </div>
  );
}
