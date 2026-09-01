/**
 * The two axes of the reference grid, locked default L5.
 *
 * Split out of `content.ts` at S-3 so the pure filter logic in `projects.ts`
 * can be unit-tested under plain Node: `content.ts` imports the JSON content
 * files, and Node's ESM loader refuses a JSON import without an import
 * attribute that Next's bundler does not need. Keeping the taxonomy free of
 * data imports is what lets the same file serve both.
 */

/** The six branches. Order is the display order. */
export const BRANCHES = [
  "zwembad",
  "kantoor",
  "school",
  "hotel-horeca",
  "museum-cultuur",
  "zorg",
] as const;

export type Branch = (typeof BRANCHES)[number];

/** The four products. Order is the display order. */
export const PRODUCTS = [
  "spanplafond",
  "akoestisch",
  "gespannen-wand",
  "licht",
] as const;

export type Product = (typeof PRODUCTS)[number];

export function isBranch(value: string): value is Branch {
  return (BRANCHES as readonly string[]).includes(value);
}

export function isProduct(value: string): value is Product {
  return (PRODUCTS as readonly string[]).includes(value);
}
