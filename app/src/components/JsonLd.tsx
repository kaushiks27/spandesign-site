import { graph } from "@/lib/jsonld";

/**
 * One `<script type="application/ld+json">` for the page.
 *
 * A plain server component: this renders into the HTML the crawler is served,
 * so there is nothing to hydrate and no JavaScript ships for it.
 *
 * `dangerouslySetInnerHTML` is required here and is not dangerous: React escapes
 * text children in a way that produces invalid JSON inside a script tag (`&quot;`
 * instead of `"`), so the only way to emit valid JSON-LD is to set the innerHTML.
 * `graph()` escapes `<` before it gets here, which is the thing that would
 * actually matter.
 */
export function JsonLd({ nodes }: { nodes: Array<Record<string, unknown>> }) {
  return (
    <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: graph(nodes) }} />
  );
}
