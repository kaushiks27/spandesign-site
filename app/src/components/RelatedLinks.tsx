import { Link } from "@/i18n/navigation";
import type { AppPathname } from "@/i18n/routing";

/**
 * Cross-links at the foot of a content page: the other three products from a
 * product page, the other five branches from a branch page.
 *
 * These exist for the reader first (a pool manager who lands on the acoustics
 * page should reach the pool page in one click) and for crawlers second: with
 * thirteen pages and no grid until S-3, this is what keeps every page reachable
 * within two clicks of any other.
 */
export function RelatedLinks({
  heading,
  links,
}: {
  heading: string;
  links: Array<{ href: AppPathname; label: string; body?: string }>;
}) {
  return (
    <section className="bg-paper-off">
      <div className="mx-auto w-full max-w-[var(--container)] px-6 py-[var(--space-3xl)] sm:px-8">
        <h2
          className="text-[clamp(1.25rem,2.5vw,1.75rem)] font-semibold text-ink"
          style={{ letterSpacing: "var(--tracking-title)" }}
        >
          {heading}
        </h2>
        {/* Separated cards, not a `gap-px` grid painted over an ink-15
            background. That trick draws hairlines by letting the container show
            through the gaps, which also paints any UNFILLED cell in the last row
            as a solid grey block: five sectors in a three-column grid left a
            dead rectangle, and so did every branch with two products. A real gap
            has no cell to leave empty. This also matches BranchTiles, which
            already builds its tiles this way. */}
        <ul className="mt-8 grid list-none grid-cols-1 gap-4 p-0 sm:grid-cols-2 lg:grid-cols-3">
          {links.map((link) => (
            <li key={link.href} className="h-full">
              <Link
                href={link.href}
                className="flex h-full flex-col rounded-[var(--radius-lg)] border border-ink-15 bg-paper p-6 transition-colors duration-[var(--dur-fast)] hover:border-ink-50"
              >
                <span className="text-base font-medium text-brand-text">
                  {link.label}
                </span>
                {link.body ? (
                  <span className="mt-2 text-sm text-ink-70">{link.body}</span>
                ) : null}
              </Link>
            </li>
          ))}
        </ul>
      </div>
    </section>
  );
}
