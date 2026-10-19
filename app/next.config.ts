import type { NextConfig } from "next";
import createNextIntlPlugin from "next-intl/plugin";
import { hostRedirects } from "./src/lib/host-redirects.ts";

const withNextIntl = createNextIntlPlugin("./src/i18n/request.ts");

const nextConfig: NextConfig = {
  output: "standalone", // Fly deploys the standalone server, not a full node_modules tree.

  /**
   * Every url on the WordPress site we are replacing ends in a slash, and S-2
   * deliberately made every Dutch slug byte-identical to its WordPress ancestor
   * so those pages keep 25 years of Google history with no redirect at all.
   * That only pays off if the slash matches too. Without this line all 49 old
   * links would cost an extra hop, and the byte-identical routing table would be
   * doing half its job.
   *
   * Consequence to know about: this also applies to `/api/leads`, so the quiz
   * posts to `/api/leads/`. A POST that gets redirected is a POST whose body can
   * be dropped, which would look like a quiz that silently loses leads.
   */
  trailingSlash: true,

  /**
   * The three old urls with no equal on the new site.
   *
   * The other 46 need nothing: 36 project pages and 10 static pages publish at
   * the same url they always had (see `src/i18n/routing.ts`).
   *
   * `/producten/` and `/spanplafond-voor-bedrijfsruimtes/` were the two hub
   * pages WordPress used to introduce the range; the new site leads with the
   * product itself, so both land on the stretch ceiling page, which is what they
   * mostly sold. `/particulieren/` was the page for private homeowners, and this
   * site is written for the companies that own big public rooms; contact is the
   * honest destination for someone arriving from it.
   *
   * Not sent to the home page. Google reads a batch of old urls all redirecting
   * to the root as a soft 404 and drops whatever ranking they carried, which is
   * exactly the history we are redirecting to keep.
   *
   * 308, not 307: `permanent: true` is what tells Google to move the ranking
   * signal across rather than treat the old url as temporarily displaced.
   *
   * The trailing slash on each DESTINATION is load-bearing, and it was measured
   * rather than assumed. Written as `/spanplafond`, these produced a two-hop
   * chain (`/producten/` -> `/spanplafond` -> `/spanplafond/`): Next redirects
   * to the literal destination, and `trailingSlash` then redirects again. A
   * chain is the classic migration bug, slower for the visitor and one more
   * place for a signal to be dropped. Measured by
   * `directives/checkpoints/s5_tools/legacy_urls.py`, which prints the whole
   * chain per url rather than only the final status.
   */
  async redirects() {
    return [
      // First, so an old host goes straight to the main address (L-2, LD8).
      ...hostRedirects(process.env.NEXT_PUBLIC_SITE_URL || "https://spandesign-site.fly.dev"),
      { source: "/producten", destination: "/spanplafond/", permanent: true },
      { source: "/spanplafond-voor-bedrijfsruimtes", destination: "/spanplafond/", permanent: true },
      { source: "/particulieren", destination: "/contact/", permanent: true },
    ];
  },
};

export default withNextIntl(nextConfig);
