import { strict as assert } from "node:assert";
import { readFileSync } from "node:fs";
import { test } from "node:test";
import {
  breadcrumbLd,
  creativeWorkLd,
  faqPageLd,
  graph,
  isCityLike,
  organizationLd,
  splitPostcode,
} from "./jsonld.ts";
import { absoluteUrl, withoutTrailingSlash, withTrailingSlash } from "./seo.ts";

/**
 * Fixtures are loaded with `fs` rather than imported, so this module's import
 * graph stays pure and `node --test` can strip the types and run it (L21).
 */
const projects = JSON.parse(readFileSync(new URL("../../content/projects.json", import.meta.url), "utf8"))
  .items as Array<{ slug: string; city: string | null; display_name: string }>;

const FACTS = {
  street: "Ringbaan Oost 94",
  postcode: "5013 CD Tilburg",
  phone: "013 52 11 087",
  email: "info@spandesign.nl",
  description: "Spanplafonds en akoestiek.",
};

test("absoluteUrl gives every page url a trailing slash, and the root exactly one", () => {
  assert.match(absoluteUrl("/spanplafond"), /\/spanplafond\/$/);
  assert.match(absoluteUrl("/spanplafond/"), /\/spanplafond\/$/);
  assert.match(absoluteUrl("/"), /^https?:\/\/[^/]+\/$/);
  assert.doesNotMatch(absoluteUrl("/"), /\/\/$/);
});

test("the postcode splits on the Dutch shape, not on the first space", () => {
  assert.deepEqual(splitPostcode("5013 CD Tilburg"), { postalCode: "5013 CD", locality: "Tilburg" });
  assert.deepEqual(splitPostcode("1012 AB Amsterdam"), { postalCode: "1012 AB", locality: "Amsterdam" });
  // A locality of more than one word must survive intact.
  assert.deepEqual(splitPostcode("2902 AB Capelle aan den IJssel"), {
    postalCode: "2902 AB",
    locality: "Capelle aan den IJssel",
  });
  // Anything that is not that shape yields null, so the caller omits both
  // fields rather than publishing a bad split.
  assert.equal(splitPostcode("Tilburg"), null);
});

test("the organisation carries no fact nobody has confirmed", () => {
  const org = organizationLd(FACTS) as Record<string, unknown>;
  // These are the four that a template would have filled in and that no source
  // supports (lesson L5). If one of them ever appears, this test is the thing
  // that has to be argued with.
  for (const forbidden of ["foundingDate", "priceRange", "aggregateRating", "numberOfEmployees"]) {
    assert.equal(forbidden in org, false, `${forbidden} must not be published without a source`);
  }
  const address = org.address as Record<string, unknown>;
  assert.equal(address.postalCode, "5013 CD");
  assert.equal(address.addressLocality, "Tilburg");
});

test("isCityLike accepts every real city in projects.json", () => {
  // Counted over the exact set the claim describes, not a spot-check (L1).
  const withCity = projects.filter((p) => p.city !== null);
  assert.ok(withCity.length > 0, "fixture should contain projects with a city");
  const rejected = withCity.filter((p) => !isCityLike(p.city));
  assert.deepEqual(rejected.map((p) => p.slug), [], "a real city was rejected by the guard");
});

test("isCityLike rejects the sentence that once sat in a city field", () => {
  // The S-3 defect (L20): a whole remark stored where a city belongs. S-3
  // cleaned the data; this is the guard that stops it reaching Google if it
  // comes back.
  assert.equal(isCityLike("Tilburg, in samenwerking met de architect."), false);
  assert.equal(isCityLike("Het plafond is in 2019 vervangen"), false);
  assert.equal(isCityLike(""), false);
  assert.equal(isCityLike(null), false);
});

test("a project with an unusable city publishes no locationCreated at all", () => {
  const bad = creativeWorkLd({
    name: "Test",
    city: "Tilburg, met een opmerking erachter.",
    pathname: "/test",
    locale: "nl",
  });
  assert.equal("locationCreated" in bad, false);

  const good = creativeWorkLd({ name: "Test", city: "Tilburg", pathname: "/test", locale: "nl" });
  assert.equal(
    ((good.locationCreated as Record<string, Record<string, string>>).address).addressLocality,
    "Tilburg",
  );
});

test("the breadcrumb's last item is the current page and carries no url", () => {
  const crumbs = breadcrumbLd([
    { name: "Home", pathname: "/" },
    { name: "Referenties", pathname: "/referenties" },
    { name: "Zwembad Aquamar" },
  ]);
  const items = crumbs.itemListElement as Array<Record<string, unknown>>;
  assert.deepEqual(items.map((i) => i.position), [1, 2, 3]);
  assert.ok("item" in items[1]);
  assert.equal("item" in items[2], false);
});

test("the FAQ graph marks up exactly the questions it is given", () => {
  const faq = faqPageLd({
    pathname: "/faq",
    items: [
      { question: "Vraag een", answer: "Antwoord een" },
      { question: "Vraag twee", answer: "Antwoord twee" },
    ],
  });
  const entities = faq.mainEntity as Array<Record<string, unknown>>;
  assert.equal(entities.length, 2);
  assert.equal(entities[0].name, "Vraag een");
  assert.equal((entities[0].acceptedAnswer as Record<string, string>).text, "Antwoord een");
});

test("a `</script>` in the content cannot close the script tag", () => {
  const out = graph([{ "@type": "Thing", name: "</script><img onerror=alert(1)>" }]);
  assert.equal(out.includes("</script>"), false);
  assert.ok(out.includes("\\u003c/script"));
  // Still valid JSON, and the value survives intact once parsed.
  const parsed = JSON.parse(out) as { "@graph": Array<{ name: string }> };
  assert.equal(parsed["@graph"][0].name, "</script><img onerror=alert(1)>");
});

test("the trailing-slash helpers round-trip, including the root", () => {
  // The pair that fixes the language toggle: strip before a pathnames lookup,
  // add back before rendering an href. The root must survive both without
  // becoming "" or "//".
  for (const path of ["/spanplafond", "/spanplafond/", "/en/sectors/swimming-pool"]) {
    assert.match(withTrailingSlash(path), /\/$/);
    assert.doesNotMatch(withTrailingSlash(path), /\/\/$/);
    assert.doesNotMatch(withoutTrailingSlash(withTrailingSlash(path)), /\/$/);
  }
  assert.equal(withTrailingSlash("/"), "/");
  assert.equal(withoutTrailingSlash("/"), "/");
  // A path that is nothing but slashes must not collapse to the empty string,
  // which would render href="" and reload the current page.
  assert.equal(withoutTrailingSlash("///"), "/");
});
