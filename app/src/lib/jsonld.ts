import { absoluteUrl, SITE_URL } from "./seo.ts";

/**
 * JSON-LD builders. Pure functions in, plain objects out, so `jsonld.test.ts`
 * can run them on the real content files without a browser (L21: this module
 * imports nothing but `seo.ts`).
 *
 * THE ONE RULE HERE. Structured data is a machine-readable claim about a real
 * company, which makes it the highest-risk place on the site for an invented
 * value: nobody proof-reads it, and Google and an AI assistant both read it as
 * fact. So a field with no confirmed source is OMITTED, never guessed and never
 * hedged (CLAUDE.md principle 6, lesson L5). Concretely, and deliberately
 * absent below: `foundingDate` (the sources say 2012, 2013 and "20+ years"),
 * `priceRange` and `aggregateRating` (no source at all), `numberOfEmployees`,
 * and any project date. Michael confirms them or they stay out.
 *
 * Every node carries an `@id`, and the smaller nodes reference the organisation
 * by that id rather than restating its name and address. One fact, one place.
 */

export const ORG_ID = `${SITE_URL}/#organization`;
export const WEBSITE_ID = `${SITE_URL}/#website`;

/**
 * The company facts, all from the `contact` block in `messages/*.json`. Since
 * 22-10-2026 that block holds Michael's new details (WhatsApp 22-10-2026, logged as
 * W-A1 to W-A4 in `directives/decisions_log.md`), no longer `site_text/contact.md`.
 * `phone` is the international form (+31...), which is what schema.org asks for.
 */
export type OrgFacts = {
  company: string;
  street: string;
  postcode: string;
  phone: string;
  email: string;
  description: string;
};

type Json = Record<string, unknown>;

/**
 * `5013 CD Tilburg` -> postal code and locality.
 *
 * Schema.org wants them apart. Splitting on the Dutch postcode shape rather
 * than on the first space, because "5013 CD Tilburg" would otherwise yield
 * postalCode "5013" and locality "CD Tilburg". If the string is not that shape,
 * the two fields are omitted rather than filled with a bad split (L20: assert
 * a field's shape before rendering it).
 */
export function splitPostcode(value: string): { postalCode: string; locality: string } | null {
  const match = /^(\d{4}\s?[A-Z]{2})\s+(.+)$/.exec(value.trim());
  if (!match) return null;
  return { postalCode: match[1], locality: match[2] };
}

/**
 * The organisation. Typed `LocalBusiness` because SPANdesign has one business address
 * (Laren since 22-10-2026), which is exactly what that type means, and
 * `Organization` alongside it so a consumer looking for that word finds it.
 */
export function organizationLd(facts: OrgFacts): Json {
  const address = splitPostcode(facts.postcode);
  return {
    // TWO NAMES, ONE ENTITY. `LocalBusiness` is a subtype of `Organization`, so
    // a consumer that walks the schema.org hierarchy already knows SPANdesign is
    // an organisation. Plenty do not: they look for the literal string
    // `Organization` and find nothing, which is how B4-2 measured this page at
    // two schema types against a competitor's four. Declaring both is what JSON-LD
    // multi-typing is for, and it is the honest version of closing that gap. The
    // alternative on the table was a SECOND node typed `Organization` describing
    // the same company, which would have published two entities where one exists.
    "@type": ["Organization", "LocalBusiness"],
    "@id": ORG_ID,
    name: "SPANdesign",
    legalName: facts.company,
    url: `${SITE_URL}/`,
    logo: `${SITE_URL}/brand/spandesign-logo.png`,
    image: `${SITE_URL}/brand/spandesign-logo.png`,
    description: facts.description,
    telephone: facts.phone,
    email: facts.email,
    address: {
      "@type": "PostalAddress",
      streetAddress: facts.street,
      ...(address ? { postalCode: address.postalCode, addressLocality: address.locality } : {}),
      addressCountry: "NL",
    },
    areaServed: { "@type": "Country", name: "Nederland" },
  };
}

/** The site itself, in the language of the page that emits it. */
export function websiteLd(locale: string): Json {
  return {
    "@type": "WebSite",
    "@id": WEBSITE_ID,
    url: `${SITE_URL}/`,
    name: "SPANdesign",
    inLanguage: locale,
    publisher: { "@id": ORG_ID },
  };
}

/** A product page: what SPANdesign will come and do for you. */
export function serviceLd(input: {
  name: string;
  description: string;
  pathname: string;
  locale: string;
  image?: string;
}): Json {
  return {
    "@type": "Service",
    "@id": `${absoluteUrl(input.pathname)}#service`,
    name: input.name,
    description: input.description,
    serviceType: input.name,
    url: absoluteUrl(input.pathname),
    inLanguage: input.locale,
    provider: { "@id": ORG_ID },
    areaServed: { "@type": "Country", name: "Nederland" },
    ...(input.image ? { image: `${SITE_URL}${input.image}` } : {}),
  };
}

/** Technique 1 in `seo_aeo_research.md`: the FAQ block, marked up. */
export function faqPageLd(input: {
  pathname: string;
  items: Array<{ question: string; answer: string }>;
}): Json {
  return {
    "@type": "FAQPage",
    "@id": `${absoluteUrl(input.pathname)}#faq`,
    mainEntity: input.items.map((item) => ({
      "@type": "Question",
      name: item.question,
      acceptedAnswer: { "@type": "Answer", text: item.answer },
    })),
  };
}

/**
 * A completed project.
 *
 * `locationCreated` is emitted only when the project's `city` really is a city.
 * One row in `projects.json` carries a whole remark in that field, which S-2
 * rendered verbatim into a table before anyone noticed (lesson L20). A sentence
 * in `addressLocality` would be the same bug, published to Google instead of to
 * a page nobody read.
 */
export function creativeWorkLd(input: {
  name: string;
  city: string | null;
  pathname: string;
  locale: string;
  description?: string;
  images?: string[];
  about?: string;
}): Json {
  const url = absoluteUrl(input.pathname);
  return {
    "@type": "CreativeWork",
    "@id": `${url}#project`,
    name: input.name,
    url,
    inLanguage: input.locale,
    creator: { "@id": ORG_ID },
    ...(input.description ? { description: input.description } : {}),
    ...(input.about ? { about: input.about } : {}),
    ...(isCityLike(input.city)
      ? {
          locationCreated: {
            "@type": "Place",
            address: { "@type": "PostalAddress", addressLocality: input.city, addressCountry: "NL" },
          },
        }
      : {}),
    ...(input.images && input.images.length > 0
      ? { image: input.images.map((src) => `${SITE_URL}${src}`) }
      : {}),
  };
}

/**
 * A city, or a sentence someone parked in the city field?
 *
 * Dutch place names run to "'s-Hertogenbosch" and "Capelle aan den IJssel", so
 * this cannot be a single word or a length of 12. It rejects what a city never
 * has: sentence punctuation, digits, and more words than the longest real Dutch
 * municipality name.
 */
export function isCityLike(value: string | null | undefined): value is string {
  if (!value) return false;
  const trimmed = value.trim();
  if (trimmed.length === 0 || trimmed.length > 40) return false;
  if (/[.,;:!?()"]/.test(trimmed)) return false;
  if (/\d/.test(trimmed)) return false;
  return trimmed.split(/\s+/).length <= 5;
}

/**
 * The trail a reader (and Google's breadcrumb display) walks back up.
 *
 * The last entry is the current page and carries no `pathname`: Google's spec
 * makes `item` optional on the final element, and linking a page to itself is
 * the same dead control in structured data that it is in the rendered trail.
 */
export function breadcrumbLd(items: Array<{ name: string; pathname?: string }>): Json {
  return {
    "@type": "BreadcrumbList",
    itemListElement: items.map((item, index) => ({
      "@type": "ListItem",
      position: index + 1,
      name: item.name,
      ...(item.pathname ? { item: absoluteUrl(item.pathname) } : {}),
    })),
  };
}

/**
 * The page itself.
 *
 * Every page had a canonical, an hreflang pair and an Open Graph block, and then
 * said nothing machine-readable about what it IS. `WebPage` is the node that ties
 * the three together: this url, in this language, belongs to that WebSite and is
 * about that company. It is also what disambiguates the Dutch page from the
 * English one for a consumer that reads the graph rather than the head.
 *
 * `@id` is the url plus `#webpage` so it can never collide with the `Service`,
 * `FAQPage` or `CreativeWork` node the same page emits.
 */
export function webPageLd(input: {
  pathname: string;
  locale: string;
  title: string;
  description: string;
  image?: string;
}): Json {
  const url = absoluteUrl(input.pathname);
  return {
    "@type": "WebPage",
    "@id": `${url}#webpage`,
    url,
    name: input.title,
    description: input.description,
    inLanguage: input.locale,
    isPartOf: { "@id": WEBSITE_ID },
    about: { "@id": ORG_ID },
    ...(input.image
      ? { primaryImageOfPage: { "@type": "ImageObject", url: `${SITE_URL}${input.image}` } }
      : {}),
  };
}

/**
 * A list of things this page actually links to.
 *
 * THE RULE THIS OBEYS. An `ItemList` is a claim that the page presents these
 * items, in this order. So it is built from the same array the page renders, and
 * it is emitted only by a page that renders one. A list of products on a page
 * that does not show them would be a machine-readable lie, which is the cardinal
 * sin with a `@type` on it.
 *
 * On the home page that is the four product tiles, which is also the answer an
 * assistant needs when a buyer asks what SPANdesign makes.
 */
export function itemListLd(input: {
  id: string;
  name: string;
  items: Array<{ name: string; pathname: string; description?: string }>;
}): Json {
  return {
    "@type": "ItemList",
    "@id": `${SITE_URL}/#${input.id}`,
    name: input.name,
    numberOfItems: input.items.length,
    itemListOrder: "https://schema.org/ItemListOrderAscending",
    itemListElement: input.items.map((item, index) => ({
      "@type": "ListItem",
      position: index + 1,
      name: item.name,
      ...(item.description ? { description: item.description } : {}),
      url: absoluteUrl(item.pathname),
    })),
  };
}

/**
 * Wrap a component's nodes in one `@graph`.
 *
 * NOT one script tag per page, and the comment here used to claim it was. A page
 * emits one block from the layout, one from `<PageLd>`, one from `<Breadcrumbs>`
 * and one from its own body: four blocks on a product page, three on the home
 * page. That has been true since S-5 gave `Breadcrumbs` its own node and B4-4
 * only added to it. It is fine, because a consumer merges every JSON-LD block on
 * a page into one dataset before resolving `@id`, which is what makes
 * `{ "@id": ORG_ID }` work from a block that does not contain the organisation.
 * What it is NOT is a single graph, so do not write that down again.
 *
 * `<` is escaped because this string goes into a `<script>` element, and a
 * project name or an FAQ answer containing `</script>` would otherwise close
 * the tag early and put the rest of the graph into the page as markup. The
 * content is Michael's own, so this is not an attack surface today; it is here
 * because the day someone pastes an angle bracket into a JSON row should not be
 * the day the home page breaks.
 */
export function graph(nodes: Json[]): string {
  return JSON.stringify({ "@context": "https://schema.org", "@graph": nodes }).replace(/</g, "\\u003c");
}
