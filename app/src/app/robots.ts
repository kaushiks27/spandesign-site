import type { MetadataRoute } from "next";
import { IS_INDEXABLE, SITE_URL } from "@/lib/seo";

/**
 * robots.txt.
 *
 * TWO DECISIONS ARE ENCODED HERE.
 *
 * 1. **The AI crawlers are allowed in, by name.** Michael's own words at 52:04
 *    were that agents are searching too, and the site's fourth job is to be
 *    quoted by them. Naming them is not decoration: GPTBot, ClaudeBot,
 *    PerplexityBot and Google-Extended each read this file for their own token,
 *    and Google-Extended in particular is the ONLY way to allow Gemini and AI
 *    Overviews without changing what Googlebot does. A bare `User-agent: *
 *    Allow: /` would work today, and would silently stop working the day
 *    someone adds a `Disallow` for a normal crawler and forgets these.
 *
 * 2. **A preview host disallows everything.** See `lib/seo.ts` for why. `noindex`
 *    on the page and `Disallow` here answer different questions (may you index
 *    it, versus may you fetch it), and a preview needs both: a crawler that is
 *    not allowed to fetch the page never reads the `noindex` on it.
 *
 * `/admin` is disallowed in both cases. It is Michael's lead list. It is already
 * password-gated and outside the locale tree, so this is the belt to that
 * braces, not the protection itself.
 */

const AI_CRAWLERS = ["GPTBot", "ClaudeBot", "Claude-Web", "PerplexityBot", "Google-Extended", "Applebot-Extended"];

export default function robots(): MetadataRoute.Robots {
  if (!IS_INDEXABLE) {
    return { rules: [{ userAgent: "*", disallow: "/" }] };
  }

  return {
    rules: [
      { userAgent: "*", allow: "/", disallow: ["/admin", "/api"] },
      { userAgent: AI_CRAWLERS, allow: "/", disallow: ["/admin", "/api"] },
    ],
    sitemap: `${SITE_URL}/sitemap.xml`,
    host: SITE_URL,
  };
}
