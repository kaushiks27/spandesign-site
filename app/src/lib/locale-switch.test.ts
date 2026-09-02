import { strict as assert } from "node:assert";
import { readFileSync } from "node:fs";
import { test } from "node:test";
import { internalHrefFor, stripLocale } from "./locale-switch.ts";
import { pathnames } from "../i18n/routing.ts";

const projects = JSON.parse(readFileSync(new URL("../../content/projects.json", import.meta.url), "utf8"))
  .items as Array<{ slug: string }>;

/** Every path the site publishes, in one language, the way a visitor sees it. */
function publishedPaths(locale: "nl" | "en"): string[] {
  const out: string[] = [];
  for (const [key, value] of Object.entries(pathnames)) {
    if (key === "/project/[slug]") continue;
    const path = typeof value === "string" ? value : value[locale];
    out.push(locale === "nl" ? path : path === "/" ? "/en" : `/en${path}`);
  }
  const template = pathnames["/project/[slug]"][locale];
  for (const project of projects) {
    const path = template.replace("[slug]", project.slug);
    out.push(locale === "nl" ? path : `/en${path}`);
  }
  return out;
}

test("stripLocale removes the prefix and the trailing slash without eating the root", () => {
  assert.equal(stripLocale("/en/", "en"), "/");
  assert.equal(stripLocale("/en", "en"), "/");
  assert.equal(stripLocale("/", "nl"), "/");
  assert.equal(stripLocale("/en/stretch-ceiling/", "en"), "/stretch-ceiling");
  assert.equal(stripLocale("/spanplafond/", "nl"), "/spanplafond");
  // A Dutch slug that merely begins with the other locale's letters must not be
  // treated as a prefix. This is the /entree-spandesign-tilburg/ trap (L20).
  assert.equal(stripLocale("/entree-spandesign-tilburg/", "nl"), "/entree-spandesign-tilburg");
});

test("the INTERNAL route form resolves too, which is what the default locale reports", () => {
  // A prerendered page on the unprefixed default locale hands the toggle its
  // internal route, not its published path. Every internal key must therefore
  // resolve to itself, or the Dutch half of the site mis-resolves.
  for (const key of Object.keys(pathnames)) {
    if (key === "/project/[slug]") continue;
    assert.equal(internalHrefFor(key, "nl"), key, `internal form ${key} did not resolve`);
  }
  assert.deepEqual(internalHrefFor("/project/zwembad-aquamar-katwijk", "nl"), {
    pathname: "/project/[slug]",
    params: { slug: "zwembad-aquamar-katwijk" },
  });
});

test("every published path resolves to a routing-table entry, in both languages", () => {
  // Over the exact set, not a sample (L1). 53 paths per language.
  for (const locale of ["nl", "en"] as const) {
    const paths = publishedPaths(locale);
    assert.equal(paths.length, 17 + projects.length, `unexpected path count for ${locale}`);
    const unresolved = paths.filter((path) => internalHrefFor(path, locale) === null);
    assert.deepEqual(unresolved, [], `${locale}: paths the toggle cannot resolve`);
  }
});

test("a static page is never swallowed by the dynamic project template", () => {
  // The actual defect. All three are single-segment Dutch paths, and the Dutch
  // project url is a bare `/[slug]`, so the dynamic template matches them too.
  // next-intl's own reverse lookup returned `/project/[slug]` for each.
  for (const [path, expected] of [
    ["/referenties/", "/references"],
    ["/over-ons/", "/about"],
    ["/privacyverklaring/", "/privacy"],
    ["/faq/", "/faq"],
    ["/contact/", "/contact"],
    ["/downloads/", "/downloads"],
    ["/spanplafond/", "/product/spanplafond"],
    ["/branches/zwembad/", "/branch/zwembad"],
  ] as const) {
    assert.equal(internalHrefFor(path, "nl"), expected, `${path} resolved wrongly`);
  }
});

test("a real project page still resolves to the dynamic entry, with its slug", () => {
  assert.deepEqual(internalHrefFor("/zwembad-aquamar-katwijk/", "nl"), {
    pathname: "/project/[slug]",
    params: { slug: "zwembad-aquamar-katwijk" },
  });
  assert.deepEqual(internalHrefFor("/en/references/zwembad-aquamar-katwijk/", "en"), {
    pathname: "/project/[slug]",
    params: { slug: "zwembad-aquamar-katwijk" },
  });
});

test("an unresolvable url returns null, and the toggle falls back to the locale root", () => {
  // Nested paths match no entry in either language.
  assert.equal(internalHrefFor("/a/b/c/", "nl"), null);
  assert.equal(internalHrefFor("/en/a/b/", "en"), null);
  // The English side has no bare-slug template, so a root-level path is unknown.
  assert.equal(internalHrefFor("/en/not-a-page/", "en"), null);
});

test("an unknown single-segment Dutch path is a project slug, by design", () => {
  // Not a bug and not a fallback. The Dutch project url IS `/[slug]` at the
  // site root, because that is where WordPress published all 36 (see
  // `i18n/routing.ts`). An unknown slug reaches the project page and 404s
  // there, which is the documented behaviour, so resolving it here is correct.
  assert.deepEqual(internalHrefFor("/niet-bestaand/", "nl"), {
    pathname: "/project/[slug]",
    params: { slug: "niet-bestaand" },
  });
});
