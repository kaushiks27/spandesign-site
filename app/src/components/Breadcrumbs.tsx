import { useLocale } from "next-intl";
import { getPathname, Link } from "@/i18n/navigation";
import type { AppPathname, Locale } from "@/i18n/routing";
import { JsonLd } from "@/components/JsonLd";
import { breadcrumbLd } from "@/lib/jsonld";

export type Crumb = { href: AppPathname; label: string };

/**
 * Breadcrumb trail. Every content page carries one.
 *
 * It is a real `<nav>` with an ordered list, not a row of chevrons, so a screen
 * reader announces position rather than punctuation. The current page is the
 * last item and is NOT a link: linking a page to itself is a dead control.
 *
 * S-5 made this component emit its own BreadcrumbList JSON-LD, from the same
 * props it renders. The alternative was a `breadcrumbLd(...)` call in each of
 * the eight pages that carry a trail, which is eight chances for the schema and
 * the visible trail to describe different journeys. Here they cannot: there is
 * one array, and the page cannot render one and declare another.
 */
export function Breadcrumbs({
  trail,
  current,
  label,
}: {
  trail: Crumb[];
  current: string;
  label: string;
}) {
  const locale = useLocale() as Locale;

  return (
    <>
      <JsonLd
        nodes={[
          breadcrumbLd([
            ...trail.map((crumb) => ({
              name: crumb.label,
              pathname: getPathname({ href: crumb.href, locale }),
            })),
            { name: current },
          ]),
        ]}
      />
      <nav aria-label={label} className="mx-auto w-full max-w-[var(--container)] px-6 pt-8 sm:px-8">
        <ol className="flex list-none flex-wrap items-center gap-x-2 gap-y-1 p-0 text-sm text-ink-50">
          {trail.map((crumb) => (
            <li key={crumb.href} className="flex items-center gap-2">
              <Link
                href={crumb.href}
                className="text-brand-text underline-offset-4 hover:text-brand-deep hover:underline"
              >
                {crumb.label}
              </Link>
              {/* Decorative: the list structure already conveys the nesting. */}
              <span aria-hidden="true" className="text-ink-15">
                /
              </span>
            </li>
          ))}
          <li aria-current="page" className="text-ink-70">
            {current}
          </li>
        </ol>
      </nav>
    </>
  );
}
