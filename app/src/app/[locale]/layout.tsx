import type { Metadata } from "next";
import { Inter } from "next/font/google";
import { notFound } from "next/navigation";
import { hasLocale, NextIntlClientProvider } from "next-intl";
import { getTranslations, setRequestLocale } from "next-intl/server";
import { routing } from "@/i18n/routing";
import { SiteHeader } from "@/components/SiteHeader";
import "../globals.css";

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

  return {
    title: t("title"),
    description: t("description"),
    alternates: {
      // hreflang for both routes. Absolute URLs land in S-5 with the real domain.
      languages: { nl: "/", en: "/en" },
    },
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
          <SiteHeader />
          <main id="main">{children}</main>
          <SiteFooter />
        </NextIntlClientProvider>
      </body>
    </html>
  );
}

async function SiteFooter() {
  const t = await getTranslations("footer");
  return (
    <footer className="border-t border-ink-15 bg-paper-off">
      <div className="mx-auto w-full max-w-[var(--container)] px-6 py-10 sm:px-8">
        <p className="text-sm text-ink-50">{t("rights")}</p>
      </div>
    </footer>
  );
}
