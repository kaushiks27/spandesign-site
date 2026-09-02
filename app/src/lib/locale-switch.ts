import { pathnames, routing, type Locale } from "../i18n/routing.ts";

/**
 * Given the url the visitor is actually on, work out which entry of the routing
 * table it is, so the language toggle can ask for the same page in the other
 * language.
 *
 * WHY THIS EXISTS INSTEAD OF next-intl's `usePathname()`.
 *
 * That hook does the same reverse lookup internally, and on this routing table
 * it gets three pages wrong. The Dutch project url is a bare `/[slug]`, because
 * WordPress published every project at the site root and S-2 kept those urls
 * byte for byte. So `/referenties`, `/over-ons` and `/privacyverklaring` are all
 * single-segment Dutch paths that the dynamic template also matches, and the
 * hook resolved them to `/project/[slug]` rather than to their own static
 * entries.
 *
 * That misfire is older than this slice. S-3's toggle handled the project
 * template by filling in `params.slug ?? ""`, so on the references page the
 * empty slug produced `/` and the language switch quietly sent the visitor to
 * the home page instead of to the English references page. It went unnoticed
 * because landing on a real page does not look like a bug. S-5's rendered-link
 * check turned the same misfire into a visible 404, which is how it surfaced.
 *
 * So the lookup happens here, where the ordering is explicit and testable:
 * STATIC ENTRIES ARE TRIED FIRST, EXACTLY, and only then the dynamic template.
 * That ordering is the whole fix, and `locale-switch.test.ts` walks all 53
 * published paths in both languages so a fourth collision cannot slip in when
 * someone adds a page.
 */

type Href =
  | Exclude<keyof typeof pathnames, "/project/[slug]">
  | { pathname: "/project/[slug]"; params: { slug: string } };

/** Strip the locale prefix and any trailing slash, leaving the localized path. */
export function stripLocale(path: string, locale: Locale): string {
  let out = path;
  const prefix = `/${locale}`;
  if (out === prefix) out = "/";
  else if (out.startsWith(`${prefix}/`)) out = out.slice(prefix.length);
  out = out.replace(/\/+$/, "");
  return out === "" ? "/" : out;
}

/**
 * The routing-table entry for a published path, or null when nothing matches
 * (an unknown url, which the page itself 404s).
 */
export function internalHrefFor(path: string, locale: Locale): Href | null {
  const candidate = stripLocale(path, locale);

  // The hook hands us two different shapes depending on the page, and the
  // difference is not documented anywhere: on the DEFAULT locale, which is
  // unprefixed, a prerendered page reports its INTERNAL route ("/about"), while
  // a prefixed English page reports the PUBLISHED path ("/en/about"). Matching
  // only the published form resolved every English page and mis-resolved every
  // Dutch one, sending "/over-ons" into the project template as slug "about".
  //
  // So both forms are accepted. They cannot collide: a key and a localized
  // value that differ point at the same entry anyway, and where they are equal
  // there is nothing to disambiguate.

  // 1. Static entries, exact match, before anything dynamic. This ordering is
  //    the fix for the three Dutch pages the dynamic template also matches.
  for (const [key, value] of Object.entries(pathnames)) {
    if (key === "/project/[slug]") continue;
    const published = typeof value === "string" ? value : value[locale];
    if (published === candidate || key === candidate) return key as Href;
  }

  // 2. The one dynamic entry, in either form: "/references/[slug]" localized,
  //    or "/project/[slug]" internal.
  for (const template of [pathnames["/project/[slug]"][locale], "/project/[slug]"]) {
    const prefix = template.replace("[slug]", "");
    if (!candidate.startsWith(prefix)) continue;
    const slug = candidate.slice(prefix.length);
    if (slug && !slug.includes("/")) {
      return { pathname: "/project/[slug]", params: { slug } };
    }
  }

  return null;
}

export const LOCALES = routing.locales;
