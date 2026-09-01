import { useTranslations } from "next-intl";
import { PRODUCTS } from "@/lib/content";

/**
 * The four product tiles (locked default L5).
 *
 * Typographic rather than photographic on purpose: the branch tiles directly
 * below already carry six photographs, and stacking ten images in a row makes
 * the page a catalogue instead of an argument. Same normal-flow structure as
 * BranchTiles, so the label-over-link overlap cannot happen here either.
 */
export function ProductTiles() {
  const t = useTranslations("products");

  return (
    <section
      id="products"
      className="scroll-mt-24 bg-paper-off py-[var(--space-4xl)]"
    >
      <div className="mx-auto w-full max-w-[var(--container)] px-6 sm:px-8">
        <p
          className="text-xs font-medium uppercase text-brand-text"
          style={{ letterSpacing: "var(--tracking-label)" }}
        >
          {t("eyebrow")}
        </p>
        <h2
          className="mt-4 max-w-[20ch] text-[clamp(1.75rem,4vw,3rem)] font-semibold text-ink"
          style={{
            lineHeight: "var(--leading-title)",
            letterSpacing: "var(--tracking-title)",
          }}
        >
          {t("heading")}
        </h2>

        <ul className="mt-12 grid list-none grid-cols-1 items-stretch gap-px overflow-hidden rounded-[var(--radius-lg)] border border-ink-15 bg-ink-15 p-0 sm:grid-cols-2 lg:grid-cols-4">
          {PRODUCTS.map((product, index) => (
            <li key={product} className="h-full">
              <article className="flex h-full flex-col bg-paper p-7">
                {/* The index is decorative numbering, so it is aria-hidden and
                    tabular so the digits do not shift between tiles. */}
                {/* --brand is 4.03:1 on white and this is 14px, so it must use
                    --brand-text (5.24:1). The two-blue rule in design_system.md
                    exists for exactly this, and the first draft of this file
                    broke it. Caught by measuring, not by reading. */}
                <span
                  aria-hidden="true"
                  data-numeric
                  className="text-sm font-medium text-brand-text"
                >
                  {String(index + 1).padStart(2, "0")}
                </span>
                <h3
                  className="mt-5 text-lg font-semibold text-ink"
                  style={{ letterSpacing: "var(--tracking-title)" }}
                >
                  {t(`${product}.name`)}
                </h3>
                <p className="mt-3 text-sm text-ink-70">{t(`${product}.body`)}</p>
                <span className="mt-auto pt-6 text-sm font-medium text-brand-text">
                  {t("cta")}
                </span>
              </article>
            </li>
          ))}
        </ul>
      </div>
    </section>
  );
}
