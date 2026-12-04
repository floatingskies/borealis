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
  },
  {
    icon: GamepadIcon,
    title: "Pads just work",
    body: "Aurora's base already carries Universal Blue's prebuilt controller akmods, so the Xbox wireless dongle driver is there and matched to the shipped kernel. Generic USB gamepads get real udev rules, Input Remapper is enabled for per-device mappings, and AntiMicroX covers pads that report no layout at all.",
    detail: "kmod-xone · game-devices-udev · input-remapper · antimicrox",
  },
  {
    icon: MonitorIcon,
    title: "A desk that belongs under a TV",
    body: "HDMI-CEC, so the TV remote and the box wake each other. A ~/ROMs folder per system for every new account, named the way the front-ends expect. And plain Plasma underneath, not a locked-down console session.",
    detail: "libcec · ~/ROMs/nes … ~/ROMs/snes · Plasma 6",
  },
  {
    icon: TerminalIcon,
    title: "It runs on machines without Vulkan",
    body: "On a machine with no Vulkan driver, a black window with no menu is a bug. On first login Borealis points RetroArch at its OpenGL driver, once, in place, without touching the rest of your config.",
    detail: "video_driver = \"gl\" · /usr/share/vulkan/icd.d/",
  },
  {
    icon: ShieldIcon,
    title: "Still an Aurora, still signed",
    body: "Everything Aurora gives you is intact: signed images, atomic updates, bootable rollbacks, Secure Boot enrollment, ujust recipes and the whole Universal Blue toolbox.",
    detail: "cosign · bootc · rpm-ostree rollback · ujust",
  },
  {
    icon: LayersIcon,
    title: "Two channels and a MacBook",
    body: "stable follows Aurora weekly, latest follows it daily, and macbook is the same image with the Broadcom Wi-Fi and FaceTime HD drivers for the 2012-2017 Air. All three are x86_64 only.",
    detail: "borealis:stable · borealis:latest · borealis:macbook",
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
      <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
        {features.map(({ icon: Icon, title, body, detail }) => (
          <article
            key={title}
            className="group rounded-2xl border border-line bg-surface/60 p-6 transition-colors hover:border-white/20 hover:bg-surface-2/60"
          >
            <div className="inline-flex rounded-xl border border-white/10 bg-white/5 p-2.5 text-borealis-cyan">
              <Icon />
            </div>
            <h3 className="mt-4 text-lg font-semibold">{title}</h3>
            <p className="mt-2 text-sm leading-relaxed text-fog">{body}</p>
            <p className="mt-4 break-words font-mono text-[11px] leading-relaxed text-fog/60">
              {detail}
            </p>
          </article>
        ))}
      </div>
    </Section>
  );
}
