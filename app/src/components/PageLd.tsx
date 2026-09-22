import { useLocale } from "next-intl";
import { getPathname } from "@/i18n/navigation";
import type { Locale } from "@/i18n/routing";
import { JsonLd } from "@/components/JsonLd";
import { webPageLd } from "@/lib/jsonld";

/** Anything `getPathname` accepts, including `{ pathname, params }` for a dynamic route. */
type Href = Parameters<typeof getPathname>[0]["href"];

/**
 * The `WebPage` node, one per page.
 *
 * WHY THIS IS A COMPONENT AND NOT A LINE IN THE LAYOUT. B4-4 wanted it emitted
 * once, in `[locale]/layout.tsx`, so no page could ship without it. A layout
 * cannot know its own pathname: `params` carries the locale and nothing else,
 * and the only route to the path is a header read, which makes the layout
 * dynamic and takes all sixty static pages with it. A schema node is not worth
 * the site's render mode (CLAUDE.md principle 4). So it is a component, wired
 * from the same `{ href, locale, title, description }` the page already hands
 * `pageSeo`, and `page-ld.test.ts` fails the build if a page route forgets it.
 *
 * Title and description come from the page, not from a second copy here, so the
 * `<title>`, the canonical, the Open Graph block and this node can never
 * describe different pages.
 */
export function PageLd({
  href,
  title,
  description,
  image,
}: {
  href: Href;
  title: string;
  description: string;
  /** Path under /public, the same one `pageSeo` is given. */
  image?: string;
}) {
  const locale = useLocale() as Locale;
  return (
    <JsonLd
      nodes={[
        webPageLd({
          pathname: getPathname({ href, locale }),
          locale,
          title,
          description,
          image,
        }),
      ]}
    />
  );
}
