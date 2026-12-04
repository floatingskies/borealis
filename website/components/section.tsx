import type { ReactNode } from "react";
import { cn } from "@/lib/utils";

export function Section({
  id,
  eyebrow,
  title,
  lede,
  children,
  className,
}: {
  id: string;
  eyebrow: string;
  title: string;
  lede?: string;
  children: ReactNode;
  className?: string;
}) {
  return (
    <section id={id} className={cn("border-t border-white/5 py-20 md:py-24", className)}>
      <div className="mx-auto w-full max-w-6xl px-5 sm:px-6">
        <div className="flex items-center gap-3">
          <span className="h-1.5 w-1.5 rounded-full bg-borealis-cyan shadow-[0_0_12px_rgba(34,211,238,0.9)]" />
          <p className="text-[11px] font-semibold uppercase tracking-[0.22em] text-borealis-cyan">
            {eyebrow}
          </p>
        </div>
        <h2 className="mt-4 max-w-3xl text-balance text-3xl font-bold tracking-tight md:text-4xl">
          {title}
        </h2>
        {lede ? (
          <p className="mt-4 max-w-2xl text-balance leading-relaxed text-fog">{lede}</p>
        ) : null}
        <div className="mt-10">{children}</div>
      </div>
    </section>
  );
}
