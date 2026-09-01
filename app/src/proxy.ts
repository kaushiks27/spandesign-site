import createMiddleware from "next-intl/middleware";
import { routing } from "@/i18n/routing";

/**
 * Locale routing. Next 16 renamed this file convention from `middleware.ts` to
 * `proxy.ts`; `next-intl`'s factory is unchanged.
 *
 * The routing config sets `localeDetection: false`, so this never redirects on
 * the browser's Accept-Language header (locked default L15).
 */
export default createMiddleware(routing);

export const config = {
  // Run on every path except Next internals, the API routes, the admin page and
  // anything that looks like a static file (the 298 committed assets included).
  //
  // `admin` is excluded because it is not part of the public site: it is
  // Michael's lead list, it lives outside the `[locale]` tree, and letting the
  // locale rewrite reach it would publish `/en/admin/leads` as a second URL for
  // a page that has no second language.
  matcher: "/((?!api|admin|_next|_vercel|.*\\..*).*)",
};
