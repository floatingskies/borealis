import { ArrowRightIcon, DownloadIcon } from "@/components/icons";
import { Section } from "@/components/section";

export function Install() {
  return (
    <Section
      id="install"
      eyebrow="Install"
      title="One command, or one USB stick"
      lede="Borealis is a bootable container. If you already run a Fedora Atomic desktop you can rebase into it in place; otherwise boot the live ISO and install it like any other Fedora."
    >
      <div className="grid gap-4 lg:grid-cols-2">
        <article className="min-w-0 rounded-2xl border border-line bg-surface/60 p-6">
          <h3 className="text-lg font-semibold">Switch an existing system</h3>
          <p className="mt-2 text-sm leading-relaxed text-fog">
            Works from Kinoite, Aurora or Bazzite. Rebasing replaces the system image
            and leaves <span className="font-mono text-white/80">/home</span> alone.
          </p>
          <pre className="mt-5 overflow-x-auto rounded-xl border border-line bg-ink/80 p-4 font-mono text-[12.5px] leading-relaxed text-borealis-cyan">
            <code>{`sudo bootc switch \\
  ghcr.io/floatingskies/borealis:latest \\
  --enforce-container-sigpolicy
systemctl reboot`}</code>
          </pre>
          <p className="mt-4 text-xs leading-relaxed text-fog/70">
            Use <span className="font-mono">:stable</span> instead of{" "}
            <span className="font-mono">:latest</span> for the weekly channel, or{" "}
            <span className="font-mono">:macbook</span> on a 2012-2017 MacBook Air. Every
            channel is x86_64 only: Aurora DX publishes no arm64 image.
          </p>
        </article>

        <article className="min-w-0 rounded-2xl border border-line bg-surface/60 p-6">
          <h3 className="text-lg font-semibold">Or start from the live ISO</h3>
          <p className="mt-2 text-sm leading-relaxed text-fog">
            Boot it from a USB stick, try the desktop, and pick{" "}
            <span className="text-white/85">Install to Disk</span>. Anaconda offers to
            enroll the Universal Blue Secure Boot key along the way.
          </p>
          <div className="mt-5 flex flex-col gap-3 sm:flex-row">
            <a
              href="https://github.com/floatingskies/borealis/releases"
              className="inline-flex items-center justify-center gap-2 rounded-xl bg-white px-5 py-3 text-sm font-semibold text-ink transition-colors hover:bg-white/85"
            >
              <DownloadIcon className="h-4 w-4" />
              Download the ISO
            </a>
            <a
              href="https://github.com/floatingskies/borealis#building-locally"
              className="inline-flex items-center justify-center gap-2 rounded-xl border border-line px-5 py-3 text-sm font-semibold text-white transition-colors hover:border-white/25"
            >
              Build it yourself
              <ArrowRightIcon className="h-4 w-4" />
            </a>
          </div>
          <p className="mt-5 text-xs leading-relaxed text-fog/70">
            Every ISO ships with a <span className="font-mono">-CHECKSUM</span> file and a
            cosign signature, and the images themselves are signed with the key in the
            repo.
          </p>
        </article>
      </div>
    </Section>
  );
}
