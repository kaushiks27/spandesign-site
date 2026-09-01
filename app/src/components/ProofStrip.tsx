import { useTranslations } from "next-intl";
import { Link } from "@/i18n/navigation";
import { getProofItems } from "@/lib/content";

/**
 * Named buildings.
 *
 * Every row comes from `content/projects.json`, whose names and cities were read
 * out of that project's own scraped page. Nothing here is typed by hand, so a
 * building that is not really a SPANdesign project cannot appear on the page.
 *
 * The list scrolls inside its own container on narrow screens rather than
 * widening the page (CLAUDE.md design system: grids scroll inside overflow).
 */
export function ProofStrip() {
  const t = useTranslations("proof");
  const items = getProofItems();

  return (
    <section
      id="references"
      className="scroll-mt-24 border-y border-ink-15 bg-paper py-[var(--space-3xl)]"
    >
      <div className="mx-auto w-full max-w-[var(--container)] px-6 sm:px-8">
        <p
          className="text-xs font-medium uppercase text-brand-text"
          style={{ letterSpacing: "var(--tracking-label)" }}
        >
          {t("eyebrow")}
        </p>
        <h2
          className="mt-4 text-[clamp(1.5rem,3vw,2.25rem)] font-semibold text-ink"
          style={{
            lineHeight: "var(--leading-title)",
            letterSpacing: "var(--tracking-title)",
          }}
        >
          {t("heading")}
        </h2>
        <p className="mt-3 text-sm text-ink-70">{t("body")}</p>

        <ul className="mt-10 grid list-none grid-cols-1 gap-x-10 gap-y-5 p-0 sm:grid-cols-2 lg:grid-cols-3">
          {items.map((item) => (
            <li
              key={item.slug}
              className="flex flex-wrap items-baseline gap-x-3 border-b border-ink-15 pb-3"
            >
              <span className="text-base font-medium text-ink">
                {item.display_name}
              </span>
              {item.city ? (
                <span className="text-sm text-ink-50">{item.city}</span>
              ) : null}
            </li>
          ))}
        </ul>

        {/* S-3: the strip now has somewhere to go. */}
        <Link
          href="/references"
          className="press mt-10 inline-flex rounded-full bg-ink px-6 py-3 text-sm font-medium text-white transition-colors duration-[var(--dur-fast)] hover:bg-brand-deep"
        >
          {t("cta")}
        </Link>
      </div>
    </section>
  );
}
