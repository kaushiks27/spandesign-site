import { getPathname } from "@/i18n/navigation";
import { routing } from "@/i18n/routing";

/** Anything `getPathname` accepts: a plain pathname, or `{ pathname, params }` for a dynamic route such as a project page. */
type Href = Parameters<typeof getPathname>[0]["href"];

/**
 * hreflang for one page, both languages.
 *
 * This has to be computed per page rather than set once in the layout: the
 * layout used to hardcode `{ nl: "/", en: "/en" }`, which was correct for the
 * home page and wrong for every page S-2 added. Building it from `getPathname`
 * means the alternates are always the URLs the routing config actually
 * publishes, including the translated English slugs.
 *
 * S-5 makes these absolute against the real domain. Until then they are
 * root-relative, which is valid and points at the right pages.
 */
export function localeAlternates(href: Href) {
  const languages: Record<string, string> = {};
  for (const locale of routing.locales) {
    languages[locale] = getPathname({ href, locale });
  }
  return { languages };
}
