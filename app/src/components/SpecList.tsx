/**
 * The hard facts about a product: fire class, sheet size, what the material does.
 *
 * Every line here comes verbatim from `site_text/spanplafond.md` or
 * `site_text/faq.md`. Nothing on this list may be softened, rounded or invented
 * (CLAUDE.md principle 6): a fire classification is the kind of claim an
 * architect checks against a spec sheet.
 */
export function SpecList({
  heading,
  items,
}: {
  heading: string;
  items: string[];
}) {
  return (
    <section className="bg-paper-off">
      <div className="mx-auto w-full max-w-[var(--container)] px-6 py-[var(--space-3xl)] sm:px-8">
        <h2
          className="max-w-[20ch] text-[clamp(1.5rem,3.5vw,2.5rem)] font-semibold text-ink"
          style={{
            lineHeight: "var(--leading-title)",
            letterSpacing: "var(--tracking-title)",
          }}
        >
          {heading}
        </h2>
        {/* Separated cards. Every spec list happens to hold an even number of
            lines today, which would hide the empty-cell bug in a painted-gap
            grid until someone adds a seventh. */}
        <ul className="mt-10 grid list-none grid-cols-1 gap-4 p-0 sm:grid-cols-2">
          {items.map((item) => (
            <li key={item.slice(0, 48)} className="rounded-[var(--radius-lg)] border border-ink-15 bg-paper p-6 text-base text-ink-70">
              {item}
            </li>
          ))}
        </ul>
      </div>
    </section>
  );
}
