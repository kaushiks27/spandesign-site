import { useTranslations } from "next-intl";
import { Link } from "@/i18n/navigation";
import type { AppPathname } from "@/i18n/routing";
import { BRANCHES, PRODUCTS } from "@/lib/content";

/**
 * Site footer.
 *
 * Two jobs beyond the copyright line it used to carry.
 *
 * 1. **A real sitemap.** With thirteen pages and no references grid until S-3,
 *    this is what makes every page reachable from every page, for a reader and
 *    for a crawler.
 * 2. **The consumer line (locked default L9).** The `particulieren` page is
 *    dropped, but private buyers still arrive, and sending them away emptyhanded
 *    is worse than one honest sentence. It points at the Wuijts Wooncomfort
 *    showroom in Tilburg, which is where SPANdesign's own page sent them
 *    (`site_text/particulieren.md`). External link, so no referrer is leaked.
 */
export function SiteFooter() {
  const t = useTranslations("footer");
  const tp = useTranslations("products");
  const tb = useTranslations("branches");
  const tn = useTranslations("nav");
  const tc = useTranslations("contact");

  const columns: Array<{ heading: string; links: Array<{ href: AppPathname; label: string }> }> = [
    {
      heading: tn("products"),
      links: PRODUCTS.map((p) => ({
        href: `/product/${p}` as AppPathname,
        label: tp(`${p}.name`),
      })),
    },
    {
      heading: tn("branches"),
      links: BRANCHES.map((b) => ({
        href: `/branch/${b}` as AppPathname,
        label: tb(`${b}.name`),
      })),
    },
    {
      heading: t("companyHeading"),
      links: [
        { href: "/references", label: tn("references") },
        { href: "/about", label: tn("about") },
        { href: "/faq", label: tn("faq") },
        { href: "/downloads", label: tn("downloads") },
        { href: "/contact", label: tn("contact") },
      ],
    },
  ];

  return (
    <footer className="border-t border-ink-15 bg-paper-off">
      <div className="mx-auto w-full max-w-[var(--container)] px-6 py-[var(--space-2xl)] sm:px-8">
        <nav aria-label={t("sitemapLabel")}>
          <div className="grid gap-10 sm:grid-cols-2 lg:grid-cols-4">
            {columns.map((column) => (
              <div key={column.heading}>
                <h2
                  className="text-xs font-medium uppercase text-ink-50"
                  style={{ letterSpacing: "var(--tracking-label)" }}
                >
                  {column.heading}
                </h2>
                <ul className="mt-4 grid list-none gap-2.5 p-0">
                  {column.links.map((link) => (
                    <li key={link.href}>
                      <Link
                        href={link.href}
                        className="text-sm text-ink-70 underline-offset-4 transition-colors duration-[var(--dur-fast)] hover:text-ink hover:underline"
                      >
                        {link.label}
                      </Link>
                    </li>
                  ))}
                </ul>
              </div>
            ))}

            <div>
              <h2
                className="text-xs font-medium uppercase text-ink-50"
                style={{ letterSpacing: "var(--tracking-label)" }}
              >
                {tn("contact")}
              </h2>
              <address className="mt-4 grid gap-2.5 not-italic text-sm text-ink-70">
                <span>
                  {tc("street")}
                  <br />
                  {tc("postcode")}
                </span>
                <a
                  data-numeric
                  href={tc("phoneHref")}
                  className="text-brand-text underline-offset-4 hover:text-brand-deep hover:underline"
                >
                  {tc("phone")}
                </a>
                <a
                  href={`mailto:${tc("email")}`}
                  className="text-brand-text underline-offset-4 hover:text-brand-deep hover:underline"
                >
                  {tc("email")}
                </a>
              </address>
            </div>
          </div>
        </nav>

        <div className="mt-[var(--space-2xl)] border-t border-ink-15 pt-8">
          <p className="max-w-[var(--measure)] text-sm text-ink-70">
            {t("consumerLine")}{" "}
            <a
              href="https://www.wuijtswooncomfort.nl"
              target="_blank"
              rel="noreferrer"
              className="text-brand-text underline underline-offset-4 hover:text-brand-deep"
            >
              {t("consumerLinkLabel")}
            </a>
            .
          </p>
          <p className="mt-6 flex flex-wrap items-center gap-x-4 gap-y-2 text-sm text-ink-50">
            <span>{t("rights")}</span>
            {/* S-5. The privacy statement is reachable from every page, which is
                where a visitor looks for it and where a regulator expects it. */}
            <Link
              href="/privacy"
              className="text-brand-text underline-offset-4 hover:text-brand-deep hover:underline"
            >
              {t("privacy")}
            </Link>
          </p>
        </div>
      </div>
    </footer>
  );
}
