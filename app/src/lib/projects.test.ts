import { strict as assert } from "node:assert";
import { readFileSync } from "node:fs";
import { test } from "node:test";
import {
  filterProjects,
  filtersToSearch,
  filterValue,
  NO_FILTERS,
  parseFilters,
  relatedProjects,
} from "./projects.ts";
import type { Branch, Product } from "./taxonomy.ts";

type Row = { slug: string; branch: Branch | null; products: Product[] };
const items = (
  JSON.parse(readFileSync(new URL("../../content/projects.json", import.meta.url), "utf8")) as {
    items: Row[];
  }
).items;

test("the real data set has 36 rows", () => {
  assert.equal(items.length, 36);
});

test("no filter returns every project, including the ten with branch null", () => {
  assert.equal(filterProjects(items, NO_FILTERS).length, 36);
  assert.equal(items.filter((p) => p.branch === null).length, 10);
});

// L1: counts asserted against numbers established independently of this
// function (the S-3 probe), on members that have DIFFERENT values.
test("branch counts match the probe", () => {
  const expected: Record<Branch, number> = {
    zwembad: 3, kantoor: 10, school: 3, "hotel-horeca": 4, "museum-cultuur": 5, zorg: 1,
  };
  for (const [branch, n] of Object.entries(expected) as [Branch, number][]) {
    assert.equal(filterProjects(items, { branch, product: null }).length, n, branch);
  }
});

test("product counts match the probe", () => {
  const expected: Record<Product, number> = {
    spanplafond: 12, akoestisch: 9, "gespannen-wand": 5, licht: 6,
  };
  for (const [product, n] of Object.entries(expected) as [Product, number][]) {
    assert.equal(filterProjects(items, { branch: null, product }).length, n, product);
  }
});

test("both filters combine with AND", () => {
  const pools = filterProjects(items, { branch: "zwembad", product: "akoestisch" }).map((p) => p.slug);
  assert.deepEqual(pools.sort(), [
    "subtropisch-zwembad-ooghduyne-julianadorp",
    "zwembad-aquamar-katwijk",
    "zwembad-de-schelp-bergen-op-zoom",
  ]);
  assert.equal(filterProjects(items, { branch: "zwembad", product: "licht" }).length, 0);
});

test("related: same branch outranks a shared product, self is excluded", () => {
  const aquamar = items.find((p) => p.slug === "zwembad-aquamar-katwijk")!;
  const related = relatedProjects(aquamar, items).map((p) => p.slug);
  assert.equal(related.length, 3);
  assert.ok(!related.includes(aquamar.slug));
  // De Schelp shares branch + both products (score 4), Ooghduyne branch + one product (3).
  assert.equal(related[0], "zwembad-de-schelp-bergen-op-zoom");
  assert.equal(related[1], "subtropisch-zwembad-ooghduyne-julianadorp");
});

test("related: a project with no tags still gets three, all branch-tagged", () => {
  const bare = items.find((p) => p.slug === "aart-co-tilburg")!;
  assert.equal(bare.branch, null);
  assert.equal(bare.products.length, 0);
  const related = relatedProjects(bare, items);
  assert.equal(related.length, 3);
  assert.ok(related.every((p) => p.branch !== null));
});

test("english values come from routing.ts, dutch values are the keys", () => {
  assert.equal(filterValue("branch", "zwembad", "nl"), "zwembad");
  assert.equal(filterValue("branch", "zwembad", "en"), "swimming-pool");
  assert.equal(filterValue("product", "akoestisch", "en"), "acoustic-solutions");
  assert.equal(filterValue("product", "gespannen-wand", "en"), "stretched-walls");
});

test("round trip through the url in both locales", () => {
  const f = { branch: "zwembad" as const, product: "akoestisch" as const };
  assert.equal(filtersToSearch(f, "nl"), "?branche=zwembad&product=akoestisch");
  assert.equal(filtersToSearch(f, "en"), "?sector=swimming-pool&product=acoustic-solutions");
  assert.deepEqual(parseFilters(filtersToSearch(f, "nl"), "nl"), f);
  assert.deepEqual(parseFilters(filtersToSearch(f, "en"), "en"), f);
  assert.equal(filtersToSearch(NO_FILTERS, "nl"), "");
});

test("parsing is lenient: the other locale's spelling and junk", () => {
  assert.deepEqual(parseFilters("?branche=zwembad", "en"), { branch: "zwembad", product: null });
  assert.deepEqual(parseFilters("?sector=office", "nl"), { branch: "kantoor", product: null });
  assert.deepEqual(parseFilters("?branche=nonsense&product=<script>", "nl"), NO_FILTERS);
});
