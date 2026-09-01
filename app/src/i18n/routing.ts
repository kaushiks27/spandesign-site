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

/**
 * Internal route -> the URL each locale actually publishes (S-2).
 *
 * Two rules decided this map, and both are load-bearing.
 *
 * 1. **Every Dutch URL is byte-identical to the WordPress URL it replaces.**
 *    Those pages carry the site's entire Google history. An identical URL needs
 *    no 301 at all, so nothing is lost in a redirect hop. Checked against the
 *    scraped nav in `site_text/*.md`: /spanplafond/, /akoestische-oplossingen/,
 *    /gespannen-wanden/, /lichtarmaturen-en-objecten/, /over-ons/, /faq/,
 *    /downloads/, /contact/. Do not "tidy" any of these.
 *
 * 2. **English URLs carry English keywords**, because an English search for
 *    "stretch ceiling" has nothing to match in a Dutch slug.
 *
 * Why the internal names are structured (`/product/x`, `/branch/x`) while the
 * external ones are flat: next-intl localizes a pathname TEMPLATE, never a
 * dynamic parameter's VALUE. A single `/branches/[branch]` entry would have
 * published `/en/sectors/zwembad`. Giving each page a literal entry is what lets
 * the two languages differ. `Pathnames` is `Record<string, ...>` in the
 * installed next-intl, so literal keys are legal here; the dynamic route files
 * under `app/[locale]/product/[product]` still serve them.
 *
 * The branch keys match `BRANCHES` in `lib/content.ts` and the product keys
 * match `PRODUCTS`, so a typo cannot silently create an orphan page.
 */
export const pathnames = {
  "/": "/",

  "/product/spanplafond": { nl: "/spanplafond", en: "/stretch-ceiling" },
  "/product/akoestisch": {
    nl: "/akoestische-oplossingen",
    en: "/acoustic-solutions",
  },
  "/product/gespannen-wand": { nl: "/gespannen-wanden", en: "/stretched-walls" },
  "/product/licht": {
    nl: "/lichtarmaturen-en-objecten",
    en: "/light-objects",
  },

  "/branch/zwembad": { nl: "/branches/zwembad", en: "/sectors/swimming-pool" },
  "/branch/kantoor": { nl: "/branches/kantoor", en: "/sectors/office" },
  "/branch/school": { nl: "/branches/school", en: "/sectors/school" },
  "/branch/hotel-horeca": {
    nl: "/branches/hotel-horeca",
    en: "/sectors/hotel-hospitality",
  },
  "/branch/museum-cultuur": {
    nl: "/branches/museum-cultuur",
    en: "/sectors/museum-culture",
  },
  "/branch/zorg": { nl: "/branches/zorg", en: "/sectors/healthcare" },

  "/about": { nl: "/over-ons", en: "/about" },
  "/faq": { nl: "/faq", en: "/faq" },
  "/downloads": { nl: "/downloads", en: "/downloads" },
  "/contact": { nl: "/contact", en: "/contact" },
} as const;

export const routing = defineRouting({
  locales: ["nl", "en"],
  defaultLocale: "nl",
  localePrefix: "as-needed",
  localeDetection: false,
  pathnames,
});

export type Locale = (typeof routing.locales)[number];
export type AppPathname = keyof typeof pathnames;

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

/**
 * The same endonyms shortened for the narrow header.
 *
 * At 375px the full labels plus the S-2 mobile menu button pushed the header
 * cluster to 375.72px, which made the whole document scroll horizontally by one
 * pixel on a phone. These are shown only below `sm`; the full endonym above
 * stays the accessible name at every width, so a visitor who cannot read the
 * current language still hears "Nederlands" or "English".
 */
export const LOCALE_LABELS_SHORT: Record<Locale, string> = {
  nl: "NL",
  en: "EN",
};
