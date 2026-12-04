import {
  CartridgeIcon,
  GamepadIcon,
  LayersIcon,
  MonitorIcon,
  ShieldIcon,
  TerminalIcon,
} from "@/components/icons";
import { Section } from "@/components/section";

const features = [
  {
    icon: CartridgeIcon,
    title: "The emulators are already there",
    body: "RetroArch, EmulationStation-DE and RetroDECK install themselves on first boot through flatpak's own preinstall API. Nothing is baked into the image or the ISO, so they update like any other app and stay uninstalled if you remove them.",
    detail:
      "org.libretro.RetroArch · org.es_de.emulationstation-de · net.retrodeck.retrodeck",
    accent: "text-borealis-cyan",
    rule: "from-borealis-cyan/80 to-borealis-blue/20",
  },
  {
    icon: GamepadIcon,
    title: "Pads just work",
    body: "Aurora's base already carries Universal Blue's prebuilt controller akmods, so the Xbox wireless dongle driver is there and matched to the shipped kernel. Generic USB gamepads get real udev rules, Input Remapper is enabled for per-device mappings, and AntiMicroX covers pads that report no layout at all.",
    detail: "kmod-xone · game-devices-udev · input-remapper · antimicrox",
    accent: "text-borealis-pink",
    rule: "from-borealis-pink/80 to-borealis-violet/20",
  },
  {
    icon: MonitorIcon,
    title: "A desk that belongs under a TV",
    body: "HDMI-CEC, so the TV remote and the box wake each other. A ~/ROMs folder per system for every new account, named the way the front-ends expect. And plain Plasma underneath, not a locked-down console session.",
    detail: "libcec · ~/ROMs/nes … ~/ROMs/snes · Plasma 6",
    accent: "text-borealis-amber",
    rule: "from-borealis-amber/80 to-borealis-pink/20",
  },
  {
    icon: TerminalIcon,
    title: "It runs on machines without Vulkan",
    body: "On a machine with no Vulkan driver, a black window with no menu is a bug. On first login Borealis points RetroArch at its OpenGL driver, once, in place, without touching the rest of your config.",
    detail: 'video_driver = "gl" · /usr/share/vulkan/icd.d/',
    accent: "text-borealis-green",
    rule: "from-borealis-green/80 to-borealis-cyan/20",
  },
  {
    icon: ShieldIcon,
    title: "Still an Aurora, still signed",
    body: "Everything Aurora gives you is intact: signed images, atomic updates, bootable rollbacks, Secure Boot enrollment, ujust recipes and the whole Universal Blue toolbox.",
    detail: "cosign · bootc · rpm-ostree rollback · ujust",
    accent: "text-borealis-violet",
    rule: "from-borealis-violet/80 to-borealis-blue/20",
  },
  {
    icon: LayersIcon,
    title: "Two channels and a MacBook",
    body: "stable follows Aurora weekly, latest follows it daily, and macbook is the same image with the Broadcom Wi-Fi and FaceTime HD drivers for the 2012-2017 Air. All three are x86_64 only.",
    detail: "borealis:stable · borealis:latest · borealis:macbook",
    accent: "text-borealis-blue",
    rule: "from-borealis-blue/80 to-borealis-green/20",
  },
];

export function Features() {
  return (
    <Section
      id="desktop"
      eyebrow="What you get"
      title="A retrogaming desk with a maintenance story"
      lede="Borealis is a thin overlay on Aurora DX. The emulators, the pad support and the few settings a couch machine needs are the part worth having in the image; the rest is left to upstream, which is what keeps updates boring."
    >
      <div className="grid gap-5 sm:grid-cols-2 lg:grid-cols-3">
        {features.map(({ icon: Icon, title, body, detail, accent, rule }) => (
          <article
            key={title}
            className="group relative overflow-hidden rounded-3xl border border-line bg-surface/60 p-6 transition duration-300 hover:-translate-y-1 hover:border-white/15 hover:bg-surface-2/70 hover:shadow-2xl hover:shadow-borealis-violet/10"
          >
            <div
              aria-hidden="true"
              className={`absolute inset-x-6 top-0 h-px bg-gradient-to-r ${rule} opacity-80`}
            />
            <div
              className={`inline-flex rounded-2xl border border-white/10 bg-white/5 p-3 ${accent}`}
            >
              <Icon />
            </div>
            <h3 className="mt-5 text-lg font-semibold tracking-tight">{title}</h3>
            <p className="mt-2 text-sm leading-relaxed text-fog">{body}</p>
            <p className="mt-5 break-words rounded-xl border border-white/5 bg-ink/60 px-3 py-2 font-mono text-[11px] leading-relaxed text-fog/60">
              {detail}
            </p>
          </article>
        ))}
      </div>
    </Section>
  );
}
