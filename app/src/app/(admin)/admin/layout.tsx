import type { Metadata } from "next";
import { Inter } from "next/font/google";
import "../../globals.css";

/**
 * A second root layout, for the pages that are not the website.
 *
 * `src/app/[locale]/layout.tsx` is the public site's root and renders its own
 * `<html>`. `/admin` sits outside that tree on purpose (it has no second
 * language and no locale prefix), and a route outside every other root layout
 * needs one of its own. Next supports exactly this: sibling route groups may
 * each carry a root layout as long as they do not share one.
 *
 * It reuses the site's tokens and typeface so the page Michael corrects a score
 * on looks like the site it belongs to, and so nothing here needs its own
 * colours.
 */

const inter = Inter({ subsets: ["latin"], display: "swap", variable: "--font-inter" });

export const metadata: Metadata = {
  title: "Leads",
  // This page lists people's names and phone numbers. It must never be indexed,
  // and it must not follow links out of itself into an analytics referrer.
  robots: { index: false, follow: false, nocache: true },
};

export default function AdminLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="nl" className={inter.variable}>
      <body className="min-h-dvh bg-paper-off antialiased">{children}</body>
    </html>
  );
}
