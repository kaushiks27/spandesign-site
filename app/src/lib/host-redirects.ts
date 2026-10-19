/**
 * Send every other address this site answers on to the one main address.
 *
 * The site answers on three hosts: spandesign.pro (main), www.spandesign.pro
 * and spandesign-site.fly.dev. Without this, Google can index the same pages
 * under three names and split their ranking between them (launch decision
 * L-A10, locked default LD8).
 *
 * Derived from `NEXT_PUBLIC_SITE_URL`, never a hand-typed host list, so the rule
 * moves with the address. A preview build (site address on fly.dev) returns no
 * rules at all: redirecting fly.dev while it is still the site address would
 * send every visitor in a loop.
 *
 * 308 (`permanent: true`) moves the ranking signal across and keeps a POST a
 * POST, so a quiz submitted on an old host is not silently dropped.
 */

export type HostRedirect = {
  source: string;
  has: { type: "host"; value: string }[];
  destination: string;
  permanent: true;
};

const escapeRegex = (s: string) => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");

export function hostRedirects(siteUrl: string): HostRedirect[] {
  const origin = siteUrl.replace(/\/+$/, "");
  const host = new URL(origin).hostname.toLowerCase();
  if (/(^|\.)fly\.dev$/.test(host)) return [];

  const twin = host.startsWith("www.") ? host.slice(4) : `www.${host}`;
  const aliases = [escapeRegex(twin), ".+\\.fly\\.dev"];

  // Three shapes per host, so every redirect lands in ONE hop. `:path*` drops
  // the trailing slash, and `trailingSlash: true` would then add it back with a
  // second 308 (measured at L-2). So pages get their slash written back, files
  // (anything with a dot in the last segment, e.g. /robots.txt) stay bare, and
  // the root is its own rule. Order matters: files before pages.
  const shapes: [string, string][] = [
    ["/", `${origin}/`],
    ["/:path(.*\\.[^/]+)", `${origin}/:path`],
    ["/:path+", `${origin}/:path+/`],
  ];

  return aliases.flatMap((value) =>
    shapes.map(([source, destination]) => ({
      source,
      has: [{ type: "host" as const, value }],
      destination,
      permanent: true as const,
    })),
  );
}
