import type { Metadata } from "next";
import { Geist, Geist_Mono } from "next/font/google";
import { Footer } from "@/components/footer";
import { SiteHeader } from "@/components/site-header";
import { asset } from "@/lib/asset";
import "./globals.css";

const geistSans = Geist({
  subsets: ["latin"],
  variable: "--font-geist-sans",
  display: "swap",
});

const geistMono = Geist_Mono({
  subsets: ["latin"],
  variable: "--font-geist-mono",
  display: "swap",
});

// Origin only: the social-preview image is resolved against it, and the base
// path is already part of the asset URL. The Pages workflow sets SITE_URL.
const siteUrl = new URL(process.env.SITE_URL ?? "https://floatingskies.github.io");

const title = "Borealis - Aurora DX, rebuilt for retrogaming";
const description =
  "A retrogaming desk on Aurora's base: RetroArch, EmulationStation-DE and RetroDECK install on first boot, Xbox and generic USB controllers work out of the box, on top of a signed, updateable Fedora Atomic desktop.";

export const metadata: Metadata = {
  metadataBase: siteUrl,
  title,
  description,
  openGraph: {
    type: "website",
    title,
    description,
    siteName: "Borealis",
    images: [{ url: asset("/brand/logo.png"), width: 462, height: 480, alt: "Borealis" }],
  },
  twitter: {
    card: "summary_large_image",
    title,
    description,
    images: [asset("/brand/logo.png")],
  },
  icons: {
    icon: asset("/brand/icon.png"),
  },
};

export default function RootLayout({
  children,
}: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="en" className={`${geistSans.variable} ${geistMono.variable}`}>
      <body className="min-h-dvh font-sans antialiased">
        <SiteHeader />
        {children}
        <Footer />
      </body>
    </html>
  );
}
