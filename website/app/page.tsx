import { Hero } from "@/components/hero";
import { Faq } from "@/components/sections/faq";
import { Features } from "@/components/sections/features";
import { Install } from "@/components/sections/install";
import { Limits } from "@/components/sections/limits";
import { StackStrip } from "@/components/sections/stack";
import { Wallpapers } from "@/components/sections/wallpapers";

export default function Home() {
  return (
    <main>
      <Hero />
      <StackStrip />
      <Features />
      <Install />
      <Wallpapers />
      <Limits />
      <Faq />
    </main>
  );
}
