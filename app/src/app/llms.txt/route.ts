import nl from "../../../messages/nl.json";
import { getProjects, BRANCHES, PRODUCTS } from "@/lib/content";
import { getPathname } from "@/i18n/navigation";
import { absoluteUrl, IS_INDEXABLE } from "@/lib/seo";
import { isCityLike } from "@/lib/jsonld";

/**
 * `/llms.txt` — the site, in one Markdown file an assistant can read in a single
 * fetch instead of crawling 106 pages.
 *
 * HONESTY NOTE, carried over from `seo_aeo_research.md`: no page we read for
 * that research carried a measured first-party result for llms.txt. It ships
 * because it costs almost nothing and it is generated, not because it is proven.
 *
 * GENERATED, never written by hand. Every line below comes from the same
 * `messages/nl.json` and `content/projects.json` the pages render, so it cannot
 * describe a page that does not exist or miss one that does. A hand-written
 * version of this file would be stale the first time Michael adds a project.
 *
 * Dutch is the primary listing because Dutch is what the business speaks; the
 * English pages get their own section rather than a second file, so an assistant
 * that fetched one file has seen the whole site.
 *
 * No claim here that is not on a page. No founding year, no price, no lead time
 * (lesson L5).
 */

export const dynamic = "force-static";

type Named = { name: string; body: string };

function line(label: string, path: string, note?: string): string {
  return `- [${label}](${absoluteUrl(path)})${note ? `: ${note}` : ""}`;
}

export function GET(): Response {
  // A preview host is not offering itself to assistants either. Same reasoning
  // as robots.ts: one origin, one answer.
  if (!IS_INDEXABLE) {
    return new Response("# Not published\n\nThis is a preview host. The published site is elsewhere.\n", {
      headers: { "content-type": "text/plain; charset=utf-8" },
    });
  }

  const projects = getProjects();
  const p = (href: Parameters<typeof getPathname>[0]["href"], locale: "nl" | "en") =>
    getPathname({ href, locale });

  const sections: string[] = [
    `# SPANdesign`,
    ``,
    `> ${nl.meta.description}`,
    ``,
    `${nl.contact.company} levert en monteert spanplafonds, akoestische plafonds, gespannen wanden en lichtobjecten in Nederland. Gevestigd aan ${nl.contact.street}, ${nl.contact.postcode}. Telefoon ${nl.contact.phone}, e-mail ${nl.contact.email}.`,
    ``,
    `De Nederlandse site staat op \`/\`, de Engelse op \`/en/\`.`,
    ``,
    `## Producten`,
    ``,
    ...PRODUCTS.map((key) => {
      const item = nl.products[key as keyof typeof nl.products] as Named;
      return line(item.name, p(`/product/${key}`, "nl"), item.body);
    }),
    ``,
    `## Branches`,
    ``,
    ...BRANCHES.map((key) => {
      const item = nl.branches[key as keyof typeof nl.branches] as Named;
      return line(item.name, p(`/branch/${key}`, "nl"), item.body);
    }),
    ``,
    `## Referenties (${projects.length} uitgevoerde projecten)`,
    ``,
    ...projects.map((project) =>
      line(
        project.display_name,
        p({ pathname: "/project/[slug]", params: { slug: project.slug } }, "nl"),
        isCityLike(project.city) ? project.city : undefined,
      ),
    ),
    ``,
    `## Overige pagina's`,
    ``,
    line(nl.nav.references, p("/references", "nl")),
    line(nl.nav.about, p("/about", "nl")),
    line(nl.nav.faq, p("/faq", "nl")),
    line(nl.nav.downloads, p("/downloads", "nl")),
    line(nl.nav.contact, p("/contact", "nl")),
    ``,
    `## English`,
    ``,
    ...PRODUCTS.map((key) => line(key, p(`/product/${key}`, "en"))),
    ...BRANCHES.map((key) => line(key, p(`/branch/${key}`, "en"))),
    line("References", p("/references", "en")),
    line("About us", p("/about", "en")),
    line("FAQ", p("/faq", "en")),
    line("Downloads", p("/downloads", "en")),
    line("Contact", p("/contact", "en")),
    ``,
  ];

  return new Response(sections.join("\n"), {
    headers: { "content-type": "text/plain; charset=utf-8" },
  });
}
