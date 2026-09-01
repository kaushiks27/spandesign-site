import branchImagesJson from "../../content/branch-images.json";
import proofJson from "../../content/proof.json";

/**
 * Typed access to the committed content files.
 *
 * Content is data, not code (CLAUDE.md: "adding a project is a JSON row, not a
 * deploy of new components"). Both files are GENERATED from the scraped pages in
 * `directives/01092026_spandesign_site/site_text/`, so every value rendered on
 * the page carries the url it came from.
 *
 * At S-3 `proof.json` is superseded by `projects.json` covering all 36 projects.
 * When that lands, this module keeps its shape and only its source changes.
 */

/** The six branches, locked default L5. Order is the display order. */
export const BRANCHES = [
  "zwembad",
  "kantoor",
  "school",
  "hotel-horeca",
  "museum-cultuur",
  "zorg",
] as const;

export type Branch = (typeof BRANCHES)[number];

/** The four products, locked default L5. Order is the display order. */
export const PRODUCTS = [
  "spanplafond",
  "akoestisch",
  "gespannen-wand",
  "licht",
] as const;

export type Product = (typeof PRODUCTS)[number];

export type ProofItem = {
  slug: string;
  /** Taken from the source page's own client_name / project_name. Never typed by hand. */
  display_name: string;
  display_name_from: "client_name" | "project_name";
  project_name_raw: string;
  city: string | null;
  branch: string;
  /** The page this building's name and city were read from. */
  source_url: string;
  source_file: string;
};

export type BranchImage = {
  /** Path under /public. */
  file: string;
  /** The file in directives/.../assets/ this was derived from. */
  source_asset: string;
  project_slug: string;
  source_url: string;
  kb: number;
};

const proofDoc = proofJson as { items: ProofItem[] };
const branchImages = branchImagesJson as Record<string, BranchImage>;

/**
 * Buildings for the proof strip.
 *
 * Every row is a real project page. `limit` trims the list for narrow layouts;
 * it never pads it, so the strip can only ever show fewer real buildings, never
 * an invented one.
 */
export function getProofItems(limit?: number): ProofItem[] {
  const items = proofDoc.items;
  return typeof limit === "number" ? items.slice(0, limit) : items;
}

/** How many reference projects exist in total. Read from the data, not hardcoded. */
export function getProofSourceCount(): number {
  return (proofJson as { _total_projects_available: number })
    ._total_projects_available;
}

/**
 * The photograph for a branch tile.
 *
 * Returns null rather than a placeholder when a branch has no photo yet: a tile
 * with no image is a visible gap someone fixes, while a grey placeholder box
 * silently ships as if it were the design.
 */
export function getBranchImage(branch: Branch): BranchImage | null {
  return branchImages[branch] ?? null;
}
