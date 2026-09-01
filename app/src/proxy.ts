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
  // Run on every path except Next internals, the API routes and anything that
  // looks like a static file (the 298 committed assets included).
  matcher: "/((?!api|_next|_vercel|.*\\..*).*)",
};
