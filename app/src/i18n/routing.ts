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

  /**
   * S-3. `/referenties` is the WordPress URL, byte for byte. Every project's
   * Dutch URL is ALSO byte-identical to WordPress, which published each one at
   * the site root (`/zwembad-aquamar-katwijk/`), so the Dutch template is a
   * bare `/[slug]`. That is safe because next-intl matches static templates
   * before dynamic ones (`getSortedPathnames` in the installed 4.14.1), so
   * `/faq` still resolves to the FAQ; an unknown slug reaches the project page
   * and 404s there. English nests under `/references/` because it has no
   * history to keep.
   */
  "/references": { nl: "/referenties", en: "/references" },
  "/project/[slug]": { nl: "/[slug]", en: "/references/[slug]" },

  "/about": { nl: "/over-ons", en: "/about" },
  "/faq": { nl: "/faq", en: "/faq" },
  "/downloads": { nl: "/downloads", en: "/downloads" },
  "/contact": { nl: "/contact", en: "/contact" },

  /**
   * S-5. The only page here with no WordPress ancestor, so rule 1 does not
   * apply and rule 2 does: the Dutch slug is the word a Dutch visitor looks for
   * in a footer, the English slug is the English one.
   */
  "/privacy": { nl: "/privacyverklaring", en: "/privacy" },
} as const;

export const routing = defineRouting({
  locales: ["nl", "en"],
  defaultLocale: "nl",
  localePrefix: "as-needed",
  localeDetection: false,
  /**
   * S-5. next-intl sets a `NEXT_LOCALE` cookie by default, and this site was
   * setting one on every visit to `/`. With `localeDetection: false` nothing
   * ever reads it: the language comes from the url, which is the whole point of
   * L15. A cookie that is written and never read is not a privacy problem so
   * much as a claim we would then have to make on the privacy page about
   * something that does nothing.
   *
   * So it is off, and `/privacyverklaring` can say the site sets no cookies at
   * all and be exactly true. Verified by `curl -I`, not by reading this line
   * (L9): the response carries no `set-cookie` header in either language.
   */
  localeCookie: false,
  pathnames,
});

export type Locale = (typeof routing.locales)[number];
/**
 * The static pages: everything a component can link to with a bare string.
 * The one dynamic template is excluded on purpose, because next-intl's `Link`
 * needs `{ pathname, params }` for it and a bare "/project/[slug]" would
 * publish a literal "[slug]" in the URL. Use `ProjectPathname` for that.
 */
export type AppPathname = Exclude<keyof typeof pathnames, ProjectPathname>;
export type ProjectPathname = "/project/[slug]";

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
