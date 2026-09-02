import type { Metadata } from "next";
import { getPathname } from "@/i18n/navigation";
import { routing, type Locale } from "@/i18n/routing";
import { absoluteUrl, ROBOTS_META, SITE_URL } from "@/lib/seo";

/** Anything `getPathname` accepts: a plain pathname, or `{ pathname, params }` for a dynamic route such as a project page. */
type Href = Parameters<typeof getPathname>[0]["href"];

/**
 * hreflang for one page, both languages, plus `x-default`.
 *
 * This has to be computed per page rather than set once in the layout: the
 * layout used to hardcode `{ nl: "/", en: "/en" }`, which was correct for the
 * home page and wrong for every page S-2 added. Building it from `getPathname`
 * means the alternates are always the urls the routing config actually
 * publishes, including the translated English slugs.
 *
 * S-5 made them absolute. Google treats a relative hreflang as valid, but the
 * pair also has to be RECIPROCAL to count at all (technique 3 in
 * `seo_aeo_research.md`), and reciprocity is checked by url: the English page
 * must name the exact same Dutch url the Dutch page names for itself. Absolute
 * urls built from one origin constant is what guarantees they match, rather
 * than hoping two resolvers agree.
 *
 * `x-default` is the Dutch page. `localeDetection` is off, Dutch is the default
 * locale, and Dutch is what the business speaks, so a visitor whose language we
 * do not publish should get Dutch, not English.
 */
export function localeAlternates(href: Href, locale: Locale) {
  const languages: Record<string, string> = {};
  for (const other of routing.locales) {
    languages[other] = absoluteUrl(getPathname({ href, locale: other }));
  }
  languages["x-default"] = languages[routing.defaultLocale];

  return {
    canonical: absoluteUrl(getPathname({ href, locale })),
    languages,
  };
}

/**
 * The whole head block for one page: title, description, canonical, hreflang,
 * Open Graph, Twitter card, robots.
 *
 * One function rather than each page assembling its own, because the failure
 * mode of per-page metadata is not a crash, it is a page that quietly ships a
 * canonical pointing at a different page, or no OG image, and nobody notices
 * until a link posted in a WhatsApp group renders as a grey box. Nine pages
 * calling one function is nine pages that cannot disagree.
 *
 * `image` is a path under /public. Every page passes a real photograph of a real
 * room rather than a generated card: the site's first job is to look expensive
 * in ten seconds, and that job starts in the link preview, before the page.
 */
export function pageSeo(input: {
  href: Href;
  locale: Locale;
  title: string;
  description: string;
  /** Path under /public, e.g. `/pages/product-spanplafond.jpg`. */
  image?: string;
  /** `article` for a completed project, `website` for everything else. */
  type?: "website" | "article";
}): Metadata {
  const alternates = localeAlternates(input.href, input.locale);
  const image = `${SITE_URL}${input.image ?? "/hero/hero-poster.jpg"}`;

  return {
    title: input.title,
    description: input.description,
    alternates,
    robots: ROBOTS_META,
    openGraph: {
      type: input.type ?? "website",
      siteName: "SPANdesign",
      title: input.title,
      description: input.description,
      url: alternates.canonical,
      locale: input.locale === "nl" ? "nl_NL" : "en_GB",
      images: [{ url: image, alt: input.title }],
    },
    twitter: {
      card: "summary_large_image",
      title: input.title,
      description: input.description,
      images: [image],
    },
  };
}
