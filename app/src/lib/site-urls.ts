import { getPathname } from "@/i18n/navigation";
import { routing, type Locale } from "@/i18n/routing";
import { BRANCHES, PRODUCTS, getProjects } from "@/lib/content";

/**
 * Every url this site publishes, derived from the routing table and the content
 * files, never listed by hand.
 *
 * This is the one enumeration `sitemap.xml` and `llms.txt` both read. Two
 * hand-kept lists would be the duplicated-state bug with a delay fuse: adding a
 * project is a JSON row, and a row that reaches the grid but not the sitemap is
 * a page Google is never told about.
 *
 * `priority` is the only judgement here, and it is a ranking of OUR pages
 * against each other, not a claim about the web: the home page and the six
 * branch hubs are what a buyer should land on, the 36 projects are the proof
 * underneath them, and the legal page is last.
 */

/** An internal route key plus, for the dynamic project route, its parameter. */
type Entry = {
  href: Parameters<typeof getPathname>[0]["href"];
  priority: number;
  changeFrequency: "yearly" | "monthly" | "weekly";
};

export function siteEntries(): Entry[] {
  const projects = getProjects();

  return [
    { href: "/", priority: 1.0, changeFrequency: "monthly" },

    // The four things SPANdesign sells.
    ...PRODUCTS.map((product) => ({
      href: `/product/${product}` as Entry["href"],
      priority: 0.9,
      changeFrequency: "monthly" as const,
    })),

    // The six branch hubs. Technique 5 in seo_aeo_research.md makes these the
    // top of each cluster, so they sit level with the product pages.
    ...BRANCHES.map((branch) => ({
      href: `/branch/${branch}` as Entry["href"],
      priority: 0.9,
      changeFrequency: "monthly" as const,
    })),

    { href: "/references", priority: 0.8, changeFrequency: "monthly" },
    { href: "/contact", priority: 0.8, changeFrequency: "monthly" },
    { href: "/about", priority: 0.7, changeFrequency: "yearly" },
    { href: "/faq", priority: 0.7, changeFrequency: "monthly" },
    { href: "/downloads", priority: 0.6, changeFrequency: "yearly" },

    ...projects.map((project) => ({
      href: { pathname: "/project/[slug]" as const, params: { slug: project.slug } },
      priority: 0.6,
      changeFrequency: "yearly" as const,
    })),

    { href: "/privacy", priority: 0.2, changeFrequency: "yearly" },
  ];
}

/** The published path for one entry in one language, e.g. `/branches/zwembad`. */
export function pathFor(entry: Entry, locale: Locale): string {
  return getPathname({ href: entry.href, locale });
}

export const LOCALES = routing.locales;
