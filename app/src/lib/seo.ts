/**
 * Where this site thinks it lives, and whether it wants to be found there.
 *
 * ONE variable decides both, so they cannot drift apart. `NEXT_PUBLIC_SITE_URL`
 * is the origin every canonical, every hreflang, every sitemap entry and every
 * OG image is built against.
 *
 * WHY INDEXABILITY IS DERIVED FROM IT rather than being its own switch. Until
 * S-6 the site is served from `spandesign-site.fly.dev` so Michael can review a
 * real, working site before his DNS moves. If that host were indexable, Google
 * would index it, and on the day spandesign.nl switches over the new site would
 * be competing with its own staging copy for the same queries: duplicate
 * content, split signals, and a `fly.dev` url sitting in the index for a
 * business that does not live there. A second env var would let someone set the
 * domain and forget the flag. Deriving it makes that mistake impossible: a
 * `.fly.dev` origin is a preview and says `noindex`, anything else is
 * production and says index.
 *
 * `SITE_INDEXABLE=true` forces it on. That exists for one reason: the S-5 verify
 * measures Lighthouse SEO against the indexable configuration, because `noindex`
 * fails that audit by design and measuring the preview build would score the
 * staging decision rather than the SEO work.
 */

const DEFAULT_SITE_URL = "https://spandesign-site.fly.dev";

/** Origin with no trailing slash, e.g. `https://spandesign.nl`. */
export const SITE_URL = (process.env.NEXT_PUBLIC_SITE_URL || DEFAULT_SITE_URL).replace(/\/+$/, "");

/** A preview host is anything on fly.dev. See the note above. */
const isPreviewHost = /(^|\.)fly\.dev$/i.test(new URL(SITE_URL).hostname);

export const IS_INDEXABLE = process.env.SITE_INDEXABLE === "true" || !isPreviewHost;

/**
 * Absolute url for a path that is already the PUBLISHED path (what
 * `getPathname` returns), not an internal route key.
 *
 * `trailingSlash: true` is on, so every page url ends in a slash and the
 * canonical has to match the url the server actually serves or the canonical
 * contradicts itself. The root stays a bare `/`.
 */
export function absoluteUrl(pathname: string): string {
  return `${SITE_URL}${withTrailingSlash(pathname)}`;
}

/**
 * The canonical form of a path under `trailingSlash: true`: exactly one slash on
 * the end, and the root stays a bare `/`.
 *
 * Exported because a link that omits the slash is not a broken link, it is a
 * silent 308 on every click, which is the failure mode lesson L11 is about.
 */
export function withTrailingSlash(pathname: string): string {
  const path = pathname.startsWith("/") ? pathname : `/${pathname}`;
  if (path === "/") return "/";
  return path.endsWith("/") ? path : `${path}/`;
}

/**
 * The inverse, for feeding a live pathname back into next-intl's routing table.
 *
 * `usePathname()` returns `/product/spanplafond/` once `trailingSlash` is on,
 * and every key in the `pathnames` map is written without a trailing slash, so
 * the reverse lookup misses and next-intl falls through to the literal internal
 * route. See `components/LanguageToggle.tsx` for what that broke.
 */
export function withoutTrailingSlash(pathname: string): string {
  if (pathname === "/") return "/";
  return pathname.replace(/\/+$/, "") || "/";
}

/**
 * The `robots` meta for every page.
 *
 * On a preview host this is the line that keeps the staging copy out of the
 * index. `nocache` and `noimageindex` are included because a `noindex` alone
 * still lets Bing cache a page and Google index its images.
 */
export const ROBOTS_META = IS_INDEXABLE
  ? { index: true, follow: true, googleBot: { index: true, follow: true, "max-image-preview": "large" as const } }
  : { index: false, follow: false, nocache: true, noimageindex: true };
