import { Link } from "@/i18n/navigation";
import { ProjectCard, type ProjectCardData } from "@/components/ProjectCard";

/**
 * Three more projects at the foot of a detail page, chosen by
 * `relatedProjects` in lib/projects.ts (same branch first, then a shared
 * product, then the first branch-tagged projects). The heading is neutral on
 * purpose: when the filler kicks in, the page is not claiming a similarity.
 */
export function RelatedProjects({
  heading,
  items,
  allLabel,
}: {
  heading: string;
  items: ProjectCardData[];
  allLabel: string;
}) {
  if (items.length === 0) return null;
  return (
    <section className="bg-paper-off">
      <div className="mx-auto w-full max-w-[var(--container)] px-6 py-[var(--space-3xl)] sm:px-8">
        <div className="flex flex-wrap items-baseline justify-between gap-4">
          <h2
            className="text-[clamp(1.25rem,2.5vw,1.75rem)] font-semibold text-ink"
            style={{ letterSpacing: "var(--tracking-title)" }}
          >
            {heading}
          </h2>
          <Link
            href="/references"
            className="text-sm font-medium text-brand-text underline-offset-4 hover:text-brand-deep hover:underline"
          >
            {allLabel}
          </Link>
        </div>
        <ul className="mt-8 grid list-none grid-cols-1 gap-5 p-0 sm:grid-cols-2 lg:grid-cols-3">
          {items.map((item) => (
            <li key={item.slug}>
              <ProjectCard item={item} />
            </li>
          ))}
        </ul>
      </div>
    </section>
  );
}
