import { useTranslations } from "next-intl";
import { Link } from "@/i18n/navigation";

/**
 * Contact. Address, phone and email are the only hard facts on this page, and
 * all three come from `site_text/home.md` and `site_text/contact.md`.
 * No price, no lead time, no founding year (CLAUDE.md principle 6, lesson L5).
 */
export function ContactBlock({ showCta = true }: { showCta?: boolean } = {}) {
  const t = useTranslations("contact");

  return (
    <section
      id="contact"
      className="mx-auto w-full max-w-[var(--container)] scroll-mt-24 px-6 py-[var(--space-4xl)] sm:px-8"
    >
      <div className="grid gap-12 lg:grid-cols-2 lg:gap-20">
        <div>
          <p
            className="text-xs font-medium uppercase text-brand-text"
            style={{ letterSpacing: "var(--tracking-label)" }}
          >
            {t("eyebrow")}
          </p>
          <h2
            className="mt-4 max-w-[18ch] text-[clamp(1.75rem,4vw,3rem)] font-semibold text-ink"
            style={{
              lineHeight: "var(--leading-title)",
              letterSpacing: "var(--tracking-title)",
            }}
          >
            {t("heading")}
          </h2>
          <p className="mt-6 max-w-[var(--measure)] text-lg text-ink-70">
            {t("body")}
          </p>
          {/* Was `href="#quiz"`, which resolved to nothing on the eight pages
              that are not the home page: the anchor only ever existed on `/`.
              Now it points at the quiz's own URL, so it works from everywhere.
              Hidden on /contact itself, where the quiz is already on screen. */}
          {showCta && (
            <Link
              href="/contact"
              className="press mt-9 inline-flex items-center justify-center rounded-full bg-brand-text px-7 py-3.5 text-base font-medium text-white transition-colors duration-[var(--dur-fast)] hover:bg-brand-deep"
            >
              {t("cta")}
            </Link>
          )}
        </div>

        <address className="not-italic">
          <dl className="grid gap-8">
            <div>
              <dt className="text-xs font-medium uppercase text-ink-50" style={{ letterSpacing: "var(--tracking-label)" }}>
                {t("addressLabel")}
              </dt>
              <dd className="mt-2 text-lg text-ink">
                {t("street")}
                <br />
                {t("postcode")}
              </dd>
            </div>
            <div>
              <dt className="text-xs font-medium uppercase text-ink-50" style={{ letterSpacing: "var(--tracking-label)" }}>
                {t("phoneLabel")}
              </dt>
              <dd className="mt-2 text-lg">
                <a
                  data-numeric
                  className="text-brand-text underline-offset-4 hover:text-brand-deep hover:underline"
                  href={t("phoneHref")}
                >
                  {t("phone")}
                </a>
              </dd>
            </div>
            <div>
              <dt className="text-xs font-medium uppercase text-ink-50" style={{ letterSpacing: "var(--tracking-label)" }}>
                {t("emailLabel")}
              </dt>
              <dd className="mt-2 text-lg">
                <a
                  className="text-brand-text underline-offset-4 hover:text-brand-deep hover:underline"
                  href={`mailto:${t("email")}`}
                >
                  {t("email")}
                </a>
              </dd>
            </div>
          </dl>
        </address>
      </div>
    </section>
  );
}
