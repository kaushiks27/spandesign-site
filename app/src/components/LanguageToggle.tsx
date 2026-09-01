"use client";

import { useLocale, useTranslations } from "next-intl";
import { useParams } from "next/navigation";
import { getPathname, usePathname } from "@/i18n/navigation";
import {
  LOCALE_LABELS,
  LOCALE_LABELS_SHORT,
  routing,
  type Locale,
} from "@/i18n/routing";

/**
 * Header language switch (locked default L15).
 *
 * Two things here are deliberate and easy to break.
 *
 * 1. `usePathname` comes from `@/i18n/navigation`, so it returns the pathname
 *    WITHOUT the locale prefix. Feeding that to `getPathname` re-adds the right
 *    prefix for the target locale, which is what keeps the visitor on the page
 *    they were reading instead of sending them to the home page.
 *
 * 2. These are plain `<a>` elements, not next-intl's `<Link>`. `Link` sets
 *    `forcePrefix` whenever it is given an explicit `locale` prop, which
 *    defeats `localePrefix: "as-needed"` and renders the Dutch link as `/nl`.
 *    That URL only 307s back to `/`, so it looks harmless, but it costs a
 *    redirect hop and publishes a second Dutch URL for every page. `getPathname`
 *    has no such override, so it yields the real `/`. A language switch is a
 *    full document load anyway, so nothing is lost by using an anchor.
 */
export function LanguageToggle() {
  const t = useTranslations("nav");
  const pathname = usePathname();
  const params = useParams<{ slug?: string }>();
  const active = useLocale() as Locale;

  // S-3: on a project page `usePathname` returns the TEMPLATE
  // ("/project/[slug]"), and `getPathname` needs the slug to fill it. Without
  // this the toggle would publish a literal "[slug]" in the other language's
  // URL. Every other page is a static template and passes through as before.
  const href =
    pathname === "/project/[slug]"
      ? { pathname, params: { slug: params.slug ?? "" } }
      : pathname;

  return (
    <nav aria-label={t("languageLabel")}>
      <ul className="flex items-center gap-1">
        {routing.locales.map((locale) => {
          const isActive = locale === active;
          return (
            <li key={locale}>
              <a
                href={getPathname({ href, locale })}
                hrefLang={locale}
                lang={locale}
                aria-current={isActive ? "true" : undefined}
                className={[
                  "inline-block rounded-full px-2.5 py-1.5 text-sm font-medium transition-colors sm:px-3",
                  "focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-current",
                  isActive
                    ? "bg-foreground text-background"
                    : "text-foreground/70 hover:text-foreground",
                ].join(" ")}
              >
                {/* Endonym, from the routing config: readable to a visitor who
                    cannot read the language currently on screen.

                    Shown as "NL"/"EN" below `sm` and in full above it. The
                    accessible name is the full endonym at every width, so
                    nothing is lost to a screen reader. Measured reason: the full
                    labels plus the mobile menu button put the header cluster at
                    375.72px in a 375px viewport, one pixel of horizontal scroll
                    on every page. */}
                <span aria-hidden="true" className="sm:hidden">
                  {LOCALE_LABELS_SHORT[locale]}
                </span>
                <span aria-hidden="true" className="hidden sm:inline">
                  {LOCALE_LABELS[locale]}
                </span>
                <span className="sr-only">{LOCALE_LABELS[locale]}</span>
              </a>
            </li>
          );
        })}
      </ul>
    </nav>
  );
}
