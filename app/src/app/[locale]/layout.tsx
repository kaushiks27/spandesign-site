import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { hasLocale, NextIntlClientProvider } from "next-intl";
import { getTranslations, setRequestLocale } from "next-intl/server";
import { routing } from "@/i18n/routing";
import { LanguageToggle } from "@/components/LanguageToggle";
import "../globals.css";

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

  return (
    // The `lang` attribute is derived from the route, never hardcoded. The site
    // we replace ships `<html lang="en">` on Dutch pages (known issue #3); this
    // is the line that makes that bug impossible to carry forward.
    <html lang={locale}>
      <body className="min-h-dvh antialiased">
        <NextIntlClientProvider>
          <header className="mx-auto flex w-full max-w-5xl items-center justify-between px-6 py-5">
            <span className="text-sm font-semibold tracking-tight">SPANdesign</span>
            <LanguageToggle />
          </header>
          <main className="mx-auto w-full max-w-5xl px-6 pb-24">{children}</main>
        </NextIntlClientProvider>
      </body>
    </html>
  );
}
