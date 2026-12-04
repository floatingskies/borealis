import { CrossIcon } from "@/components/icons";
import { Section } from "@/components/section";

const limits = [
  {
    title: "No Steam, no Proton",
    body: "This is a retrogaming box. Modern PC games want Steam, a Windows translation layer, a gaming session and per-device TDP tooling; Bazzite does all of that properly. Borealis deliberately ships none of it, so there is no Steam, Lutris, Gamescope, MangoHud, Gamemode, handheld tuning or Gaming Mode here. Steam is one `flatpak install` away if you want it anyway.",
  },
  {
    title: "No arm64 image",
    body: "Aurora DX is published for x86_64 only, so there is no ARM base to overlay and no honest way to promise an ARM build. Raspberry Pi boards, Apple Silicon, Qualcomm laptops and ARM handhelds cannot run this image; an x86_64 mini PC or laptop is the target.",
  },
  {
    title: "No NVIDIA channel yet",
    body: "The recipes track Aurora DX, which is Intel/AMD. There is no driver baked in; on NVIDIA, start from Aurora's nvidia-open image rather than rebasing here.",
  },
];

export function Limits() {
  return (
    <Section
      id="limits"
      eyebrow="What it isn't"
      title="The honest limits"
      lede="A derivative that pretends to be everything is how a project stops being maintainable. These are the things Borealis deliberately does not do."
    >
      <ul className="grid gap-4 md:grid-cols-3">
        {limits.map((limit) => (
          <li key={limit.title} className="rounded-2xl border border-line bg-surface/40 p-6">
            <div className="inline-flex rounded-xl border border-white/10 bg-white/5 p-2 text-borealis-pink">
              <CrossIcon />
            </div>
            <h3 className="mt-4 text-base font-semibold">{limit.title}</h3>
            <p className="mt-2 text-sm leading-relaxed text-fog">{limit.body}</p>
          </li>
        ))}
      </ul>
    </Section>
  );
}
