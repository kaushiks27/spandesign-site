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

/** The company facts, all of which come from `messages/*.json` -> `site_text/contact.md`. */
export type OrgFacts = {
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
 * The organisation. Typed `LocalBusiness` (a subtype of Organization) because
 * SPANdesign has one address in Tilburg that customers visit, which is exactly
 * what that type means.
 */
export function organizationLd(facts: OrgFacts): Json {
  const address = splitPostcode(facts.postcode);
  return {
    "@type": "LocalBusiness",
    "@id": ORG_ID,
    name: "SPANdesign",
    legalName: "SPANdesign BV",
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
 * Wrap the page's nodes in one `@graph`.
 *
 * One script tag per page rather than four. The `@id` references above only
 * resolve for a consumer if the nodes they point at travel in the same graph,
 * and a single block is also one fewer thing to get wrong per page.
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
