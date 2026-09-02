import { useTranslations } from "next-intl";
import { Link } from "@/i18n/navigation";
import type { AppPathname } from "@/i18n/routing";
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
              {/* `relative` plus the heading link's `after:absolute after:inset-0`
                  is the card-link pattern: the whole tile is the click target
                  and the accessible name is just the product name, rather than
                  the number, the body copy and the word "View" read out as one
                  long link. Until S-5 there was no link here at all. The tile
                  was styled to look clickable, the "View" affordance was a
                  <span>, and all four did nothing. */}
              <article className="relative flex h-full flex-col bg-paper p-7 transition-colors duration-[var(--dur-fast)] hover:bg-paper-off">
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
                  <Link
                    href={`/product/${product}` as AppPathname}
                    className="after:absolute after:inset-0 after:content-['']"
                  >
                    {t(`${product}.name`)}
                  </Link>
                </h3>
                <p className="mt-3 text-sm text-ink-70">{t(`${product}.body`)}</p>
                {/* Decorative: the heading above is the real link, and this
                    would otherwise be a second link to the same place, which a
                    screen reader announces twice. */}
                <span aria-hidden="true" className="mt-auto pt-6 text-sm font-medium text-brand-text">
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
