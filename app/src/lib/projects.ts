import { pathnames, type Locale } from "../i18n/routing.ts";
import {
  BRANCHES,
  isBranch,
  isProduct,
  PRODUCTS,
  type Branch,
  type Product,
} from "./taxonomy.ts";

/**
 * The reference grid's logic, kept pure so it runs under `node --test` on the
 * real `projects.json` without a browser or a bundler (see projects.test.ts).
 *
 * Nothing here imports content. Callers pass the rows in, which is also what
 * makes the client-side grid cheap: the page ships the 36 rows once and this
 * module answers every filter change without a request.
 */

/** The smallest shape the grid needs. `Project` from content.ts satisfies it. */
export type Taggable = {
  slug: string;
  branch: Branch | null;
  products: Product[];
};

export type Filters = {
  branch: Branch | null;
  product: Product | null;
};

export const NO_FILTERS: Filters = { branch: null, product: null };

/**
 * A project passes when it matches every filter that is set. A project with
 * `branch: null` therefore disappears under any branch filter, and one with no
 * products under any product filter: the data says the page does not support
 * that claim, and the grid does not make it on the page's behalf.
 */
export function filterProjects<T extends Taggable>(items: T[], filters: Filters): T[] {
  return items.filter(
    (p) =>
      (filters.branch === null || p.branch === filters.branch) &&
      (filters.product === null || p.products.includes(filters.product)),
  );
}

/**
 * Projects to show under "other projects" on a detail page.
 *
 * Score: same branch counts 2, each shared product counts 1. Ties keep source
 * order. Only scored matches are "related"; if fewer than `limit` exist, the
 * list is filled with the first branch-tagged projects in source order so a
 * detail page never dead-ends. The heading on the page is neutral ("other
 * projects"), so the filler is not claiming a similarity it does not have.
 */
export function relatedProjects<T extends Taggable>(project: T, all: T[], limit = 3): T[] {
  const scored = all
    .map((p, index) => ({
      p,
      index,
      score:
        (project.branch !== null && p.branch === project.branch ? 2 : 0) +
        p.products.filter((x) => project.products.includes(x)).length,
    }))
    .filter((s) => s.p.slug !== project.slug && s.score > 0)
    .sort((a, b) => b.score - a.score || a.index - b.index)
    .map((s) => s.p);
  if (scored.length >= limit) return scored.slice(0, limit);
  const chosen = new Set(scored.map((p) => p.slug));
  const filler = all.filter(
    (p) => p.slug !== project.slug && p.branch !== null && !chosen.has(p.slug),
  );
  return [...scored, ...filler].slice(0, limit);
}

/**
 * URL parameters, per locale.
 *
 * Dutch: `?branche=zwembad&product=akoestisch`, exactly as the slicing plan
 * wrote it. English: `?sector=swimming-pool&product=acoustic-solutions`, with
 * the values taken from the LAST SEGMENT of each page's English pathname in
 * `routing.ts`, so there is one place a slug is spelled. Parsing is lenient in
 * both directions: a Dutch value on the English page (a shared link) still
 * resolves, and an unknown value is ignored rather than erroring.
 */
export const FILTER_PARAM: Record<Locale, { branch: string; product: string }> = {
  nl: { branch: "branche", product: "product" },
  en: { branch: "sector", product: "product" },
};

function lastSegment(path: string): string {
  return path.split("/").filter(Boolean).at(-1) ?? "";
}

export function filterValue(kind: "branch", key: Branch, locale: Locale): string;
export function filterValue(kind: "product", key: Product, locale: Locale): string;
export function filterValue(kind: "branch" | "product", key: string, locale: Locale): string {
  if (locale === "nl") return key;
  const entry = pathnames[`/${kind}/${key}` as keyof typeof pathnames];
  return typeof entry === "string" ? lastSegment(entry) : lastSegment(entry[locale]);
}

function keyFor(kind: "branch", value: string): Branch | null;
function keyFor(kind: "product", value: string): Product | null;
function keyFor(kind: "branch" | "product", value: string): string | null {
  const keys: readonly string[] = kind === "branch" ? BRANCHES : PRODUCTS;
  if (kind === "branch" ? isBranch(value) : isProduct(value)) return value;
  for (const key of keys) {
    const localized = kind === "branch"
      ? filterValue("branch", key as Branch, "en")
      : filterValue("product", key as Product, "en");
    if (localized === value) return key;
  }
  return null;
}

/** Read the filters out of a query string, in either locale's spelling. */
export function parseFilters(search: URLSearchParams | string, locale: Locale): Filters {
  const params = typeof search === "string" ? new URLSearchParams(search) : search;
  const names = FILTER_PARAM[locale];
  const other = FILTER_PARAM[locale === "nl" ? "en" : "nl"];
  const rawBranch = params.get(names.branch) ?? params.get(other.branch) ?? "";
  const rawProduct = params.get(names.product) ?? params.get(other.product) ?? "";
  return {
    branch: rawBranch ? keyFor("branch", rawBranch) : null,
    product: rawProduct ? keyFor("product", rawProduct) : null,
  };
}

/** The query string for a filter state: `""` when nothing is set, else `?...`. */
export function filtersToSearch(filters: Filters, locale: Locale): string {
  const params = new URLSearchParams();
  const names = FILTER_PARAM[locale];
  if (filters.branch) params.set(names.branch, filterValue("branch", filters.branch, locale));
  if (filters.product) params.set(names.product, filterValue("product", filters.product, locale));
  const s = params.toString();
  return s ? `?${s}` : "";
}
