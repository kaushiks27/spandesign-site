import type { MetadataRoute } from "next";
import { absoluteUrl, IS_INDEXABLE } from "@/lib/seo";
import { LOCALES, pathFor, siteEntries } from "@/lib/site-urls";

/**
 * sitemap.xml: 53 pages x 2 languages.
 *
 * Each entry lists BOTH language versions in `alternates.languages`, and each
 * language's own entry lists the same pair. That reciprocity is the whole point
 * (technique 3 in `seo_aeo_research.md`, where TenStrat's non-reciprocal
 * hreflang was the bug and fixing it was worth +28% clicks): a one-way
 * declaration is ignored, and a Dutch page claiming an English twin that does
 * not claim it back is worse than no declaration at all.
 *
 * `x-default` points at the Dutch page, because Dutch is the default locale and
 * `localeDetection` is off. A visitor whose language we do not publish gets the
 * page the business actually speaks.
 *
 * A preview host publishes an EMPTY sitemap rather than no sitemap. An empty one
 * is a valid document that says "nothing here to index", which is consistent
 * with the `Disallow: /` next to it; a 404 would just look broken.
 */
export default function sitemap(): MetadataRoute.Sitemap {
  if (!IS_INDEXABLE) return [];

  const lastModified = new Date();

  return siteEntries().flatMap((entry) => {
    const languages: Record<string, string> = {};
    for (const locale of LOCALES) {
      languages[locale] = absoluteUrl(pathFor(entry, locale));
    }
    languages["x-default"] = languages.nl;

    return LOCALES.map((locale) => ({
      url: absoluteUrl(pathFor(entry, locale)),
      lastModified,
      changeFrequency: entry.changeFrequency,
      priority: entry.priority,
      alternates: { languages },
    }));
  });
}
