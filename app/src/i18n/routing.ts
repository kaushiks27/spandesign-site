import { defineRouting } from "next-intl/routing";

/**
 * Locale routing, locked default L15: Dutch at `/`, English at `/en/`.
 *
 * `localePrefix: "as-needed"` keeps the default locale unprefixed, so `/` stays
 * Dutch and `/en` is English.
 *
 * `localeDetection: false` is deliberate and load-bearing: L15 forbids a
 * browser-language redirect. A Dutch buyer with an English browser must still
 * land on the Dutch page they clicked.
 */
export const routing = defineRouting({
  locales: ["nl", "en"],
  defaultLocale: "nl",
  localePrefix: "as-needed",
  localeDetection: false,
});

export type Locale = (typeof routing.locales)[number];

/**
 * How each language names itself. These are endonyms, so they are configuration
 * rather than copy: "English" must read "English" on the Dutch page too, or a
 * visitor who cannot read the current language cannot find their own. Keeping
 * them out of `messages/*.json` is what stops a future translator from
 * "translating" them into uselessness.
 */
export const LOCALE_LABELS: Record<Locale, string> = {
  nl: "Nederlands",
  en: "English",
};
