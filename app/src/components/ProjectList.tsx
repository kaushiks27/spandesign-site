import { Link } from "@/i18n/navigation";
import type { Product, Project } from "@/lib/content";

/**
 * The real projects behind a branch or a product page.
 *
 * Every row is one row of `content/projects.json`, and every field shown here
 * (name, city, product tags) traces to a scraped page url. The list is never
 * padded: a branch whose sources support one project shows one project. That is
 * the whole point of the null branch in the data, and it is why `empty` exists
 * rather than a filler row.
 *
 * The table scrolls inside its own container so the page body never scrolls
 * sideways at 375px (design_system.md §5).
 */
export function ProjectList({
  heading,
  intro,
  projects,
  productLabels,
  columns,
  empty,
}: {
  heading: string;
  intro?: string;
  projects: Project[];
  productLabels: Record<Product, string>;
  columns: { project: string; city: string; products: string };
  empty: string;
}) {
  return (
    <section className="mx-auto w-full max-w-[var(--container)] px-6 py-[var(--space-3xl)] sm:px-8">
      <h2
        className="max-w-[20ch] text-[clamp(1.5rem,3.5vw,2.5rem)] font-semibold text-ink"
        style={{
          lineHeight: "var(--leading-title)",
          letterSpacing: "var(--tracking-title)",
        }}
      >
        {heading}
      </h2>
      {intro ? (
        <p className="mt-5 max-w-[var(--measure)] text-base text-ink-70 sm:text-lg">
          {intro}
        </p>
      ) : null}

      {projects.length === 0 ? (
        <p className="mt-8 max-w-[var(--measure)] text-base text-ink-70">{empty}</p>
      ) : (
        <div className="mt-10 overflow-x-auto rounded-[var(--radius-lg)] border border-ink-15">
          <table className="w-full min-w-[36rem] border-collapse text-left">
            <thead>
              <tr className="border-b border-ink-15 bg-paper-off">
                <th scope="col" className="px-5 py-4 text-xs font-medium uppercase text-ink-50" style={{ letterSpacing: "var(--tracking-label)" }}>
                  {columns.project}
                </th>
                <th scope="col" className="px-5 py-4 text-xs font-medium uppercase text-ink-50" style={{ letterSpacing: "var(--tracking-label)" }}>
                  {columns.city}
                </th>
                <th scope="col" className="px-5 py-4 text-xs font-medium uppercase text-ink-50" style={{ letterSpacing: "var(--tracking-label)" }}>
                  {columns.products}
                </th>
              </tr>
            </thead>
            <tbody>
              {projects.map((project) => (
                <tr key={project.slug} className="border-b border-ink-15 last:border-b-0">
                  <th scope="row" className="px-5 py-4 text-base font-medium text-ink">
                    {/* S-3: every row opens its project page. */}
                    <Link
                      href={{ pathname: "/project/[slug]", params: { slug: project.slug } }}
                      className="text-brand-text underline-offset-4 hover:text-brand-deep hover:underline"
                    >
                      {project.display_name}
                    </Link>
                  </th>
                  <td className="px-5 py-4 text-base text-ink-70">
                    {/* An em dash is a hard ban in this repo's copy rules, and a
                        blank cell reads as "unknown" more honestly anyway. */}
                    {project.city ?? ""}
                  </td>
                  <td className="px-5 py-4 text-sm text-ink-70">
                    {project.products.length > 0
                      ? project.products.map((p) => productLabels[p]).join(", ")
                      : ""}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </section>
  );
}
