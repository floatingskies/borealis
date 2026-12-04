const stack = [
  "RetroArch",
  "EmulationStation-DE",
  "RetroDECK",
  "libretro cores",
  "Input Remapper",
  "AntiMicroX",
  "game-devices-udev",
  "xone",
  "xpadneo",
  "HDMI-CEC",
  "~/ROMs",
  "Plasma 6",
  "Flatpak",
  "bootc",
  "BlueBuild",
  "cosign",
];

export function StackStrip() {
  return (
    <div id="stack" className="scroll-mt-24 border-y border-white/5 bg-surface/50">
      <div className="mx-auto w-full max-w-6xl px-5 py-6 sm:px-6">
        <p className="text-center text-[11px] uppercase tracking-[0.22em] text-fog/70">
          In the image, or installed by it on first boot
        </p>
        <ul className="mt-4 flex flex-wrap justify-center gap-2">
          {stack.map((name) => (
            <li
              key={name}
              className="rounded-md border border-line bg-surface-2/70 px-2.5 py-1 font-mono text-[12px] text-fog"
            >
              {name}
            </li>
          ))}
        </ul>
      </div>
    </div>
  );
}
