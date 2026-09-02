/**
 * The FAQ, as native `<details>` disclosures.
 *
 * No JavaScript and no ARIA to get wrong: `<details>`/`<summary>` is keyboard
 * operable, announced correctly, and findable by the browser's own in-page
 * search even while collapsed, which a div-based accordion is not. It also
 * degrades to plain readable text if anything fails to load.
 *
 * Every answer is SPANdesign's own answer from `site_text/faq.md`, rewritten for
 * plain language but never extended: no price, no lead time, no founding year
 * (lesson L5).
 */
export function FaqList({
  items,
  heading,
}: {
  items: Array<{ question: string; answer: string }>;
  /**
   * Optional, because the FAQ page's own h1 already introduces the list. On a
   * branch or product page there is no such introduction, so the block gets an
   * h2 and the page keeps a heading level for every level it uses.
   */
  heading?: string;
}) {
  return (
    <section className="mx-auto w-full max-w-[var(--container)] px-6 py-[var(--space-2xl)] sm:px-8">
      {heading ? (
        <h2
          className="mb-8 max-w-[24ch] text-[clamp(1.75rem,3.5vw,2.5rem)] font-semibold text-ink"
          style={{ lineHeight: "var(--leading-title)", letterSpacing: "var(--tracking-title)" }}
        >
          {heading}
        </h2>
      ) : null}
      <ul className="grid list-none gap-0 overflow-hidden rounded-[var(--radius-lg)] border border-ink-15 p-0">
        {items.map((item) => (
          <li key={item.question} className="border-b border-ink-15 last:border-b-0">
            <details className="group">
              <summary className="flex cursor-pointer items-start justify-between gap-6 px-6 py-5 text-base font-medium text-ink transition-colors duration-[var(--dur-fast)] hover:bg-paper-off sm:text-lg">
                <span className="max-w-[52ch]">{item.question}</span>
                {/* Decorative. The disclosure state is already announced by the
                    element itself, so this must not be read out again. */}
                <span
                  aria-hidden="true"
                  className="mt-1 shrink-0 text-brand transition-transform duration-[var(--dur-fast)] ease-[var(--ease-out)] group-open:rotate-45 motion-reduce:transition-none"
                >
                  <svg width="16" height="16" viewBox="0 0 16 16" fill="none">
                    <path d="M8 1v14M1 8h14" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" />
                  </svg>
                </span>
              </summary>
              <div className="px-6 pb-6 pt-0">
                <p className="max-w-[var(--measure)] text-base text-ink-70">
                  {item.answer}
                </p>
              </div>
            </details>
          </li>
        ))}
      </ul>
    </section>
  );
}
