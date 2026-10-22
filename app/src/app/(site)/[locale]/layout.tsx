import type { Metadata } from "next";
import { Inter } from "next/font/google";
import { notFound } from "next/navigation";
import { hasLocale, NextIntlClientProvider } from "next-intl";
import { getTranslations, setRequestLocale } from "next-intl/server";
import { routing } from "@/i18n/routing";
import { SiteHeader } from "@/components/SiteHeader";
import { SiteFooter } from "@/components/SiteFooter";
import { JsonLd } from "@/components/JsonLd";
import { organizationLd, websiteLd } from "@/lib/jsonld";
import { ROBOTS_META, SITE_URL } from "@/lib/seo";
import "../../globals.css";

/**
 * One grotesk for headings and UI (design_system.md §2). Loaded through
 * next/font so it is self-hosted: no third-party request, no layout shift, and
 * nothing to consent to before it loads.
 */
const inter = Inter({
  subsets: ["latin"],
  display: "swap",
  variable: "--font-inter",
});

export function generateStaticParams() {
  return routing.locales.map((locale) => ({ locale }));
}

export async function generateMetadata({
  params,
}: {
  params: Promise<{ locale: string }>;
}): Promise<Metadata> {
  const { locale } = await params;
  const t = await getTranslations({ locale, namespace: "meta" });

  // Title and description here are the DEFAULT for any page that does not set
  // its own. Alternates are deliberately NOT set here: this block used to
  // hardcode `{ nl: "/", en: "/en" }`, which was right for the home page and
  // would have been wrong for all thirteen pages S-2 added. Each page builds its
  // own from `lib/metadata.ts`.
  return {
    // Every relative url in any page's metadata resolves against this. It is the
    // same constant the canonicals, the sitemap and the JSON-LD are built from,
    // so there is exactly one place the site's own address is written down.
    metadataBase: new URL(SITE_URL),
    title: t("title"),
    description: t("description"),
    // Repeated per page by `pageSeo`, and set here as well so a page that ships
    // without calling it still inherits the right answer. On the fly.dev preview
    // host this is what keeps the staging copy out of Google.
    robots: ROBOTS_META,
  };
}

export default async function LocaleLayout({
  children,
  params,
}: {
  children: React.ReactNode;
  params: Promise<{ locale: string }>;
}) {
  const { locale } = await params;
  if (!hasLocale(routing.locales, locale)) notFound();

  // Required for static rendering of a localized route.
  setRequestLocale(locale);

  const t = await getTranslations({ locale, namespace: "nav" });

  // The two nodes every page shares. They live in the layout rather than in
  // nine pages so the company's address is stated once, and every page's own
  // Service / FAQPage / CreativeWork node can just reference it by @id.
  const tc = await getTranslations({ locale, namespace: "contact" });
  const tm = await getTranslations({ locale, namespace: "meta" });
  const siteNodes = [
    organizationLd({
      company: tc("company"),
      street: tc("street"),
      postcode: tc("postcode"),
      phone: tc("phoneHref").replace(/^tel:/, ""),
      email: tc("email"),
      description: tm("description"),
    }),
    websiteLd(locale),
  ];

  return (
    // The `lang` attribute is derived from the route, never hardcoded. The site
    // we replace ships `<html lang="en">` on Dutch pages (known issue #3); this
    // is the line that makes that bug impossible to carry forward.
    <html lang={locale} className={inter.variable}>
      <body className="min-h-dvh antialiased">
        <NextIntlClientProvider>
          {/* Keyboard users reach the content without tabbing the whole nav. */}
          <a
            href="#main"
            className="sr-only focus:not-sr-only focus:absolute focus:left-4 focus:top-4 focus:z-[100] focus:rounded-full focus:bg-ink focus:px-5 focus:py-3 focus:text-sm focus:text-white"
          >
            {t("skipToContent")}
          </a>
          <JsonLd nodes={siteNodes} />
          <SiteHeader />
          <main id="main">{children}</main>
          <SiteFooter />
        </NextIntlClientProvider>
      </body>
    </html>
  );
}
