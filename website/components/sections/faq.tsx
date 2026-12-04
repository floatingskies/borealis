import { PlusIcon } from "@/components/icons";
import { Section } from "@/components/section";

const questions = [
  {
    q: "Is this Bazzite?",
    a: "It is the Bazzite idea applied to a retrogaming machine on Aurora's base: the emulators and the controller support belong in the image, not in a tutorial. Bazzite ships its own kernel, Steam and a Gaming Mode session for modern PC games; Borealis keeps Aurora's kernel, Plasma and tooling and aims at emulation instead.",
  },
  {
    q: "Does Steam work on it?",
    a: "Not out of the box, and by design: there is no Steam, Lutris, Gamescope, MangoHud or Gamemode in the image. If you want Steam as well, install it as a Flatpak (`flatpak install flathub com.valvesoftware.Steam`). For a machine that boots straight into Steam, use Bazzite.",
  },
  {
    q: "How do updates work?",
    a: "The image rebuilds daily on the latest channel and weekly on stable. Updates stage in the background and land on reboot, and the previous deployment stays on disk, so a bad boot is one entry in the boot menu away from being undone.",
  },
  {
    q: "Where do my ROMs go?",
    a: "In ~/ROMs/<system>, one folder per system, named the way EmulationStation-DE names it: nes, snes, gba, psx, and so on. The folders are created for every new account, and RetroDECK uses the same directory. Nothing in the image ships or downloads games.",
  },
  {
    q: "Do I need a Vulkan-capable GPU?",
    a: "RetroDECK does, by design. RetroArch and EmulationStation-DE do not: if the machine has no Vulkan driver at all, Borealis rewrites RetroArch's video driver to OpenGL once, on first login, and leaves the rest of your config alone.",
  },
  {
    q: "Do my settings survive a rebase?",
    a: "Yes. /home is never touched, and the image deliberately sets almost nothing system-wide: one KWin compositing key, the sound theme and the wallpaper. Fonts, animations and the rest are whatever you set in System Settings.",
  },
  {
    q: "Why did my login screen go black before?",
    a: "Older builds truncated the login manager's config file and forced KWin's compositor backend. Both are gone: the greeter config is now a drop-in that never truncates the packaged file, and the only KWin setting is allow-tearing. CI fails if either old pattern comes back.",
  },
  {
    q: "Can I build my own?",
    a: "Yes. It is a BlueBuild repo: fork it, edit the feature files under recipes/features/, and run ./build-image.sh borealis-stable.yml. The README documents the rules the overlay follows.",
  },
];

export function Faq() {
  return (
    <Section
      id="faq"
      eyebrow="FAQ"
      title="Questions worth answering once"
    >
      <div className="divide-y divide-white/5 overflow-hidden rounded-2xl border border-line bg-surface/40">
        {questions.map((question) => (
          <details key={question.q} className="group px-6 py-5">
            <summary className="flex cursor-pointer list-none items-center justify-between gap-4 text-base font-medium marker:hidden">
              {question.q}
              <PlusIcon className="h-4 w-4 shrink-0 text-fog transition-transform group-open:rotate-45" />
            </summary>
            <p className="mt-3 max-w-3xl text-sm leading-relaxed text-fog">{question.a}</p>
          </details>
        ))}
      </div>
    </Section>
  );
}
