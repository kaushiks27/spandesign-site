import branchImagesJson from "../../content/branch-images.json";
import downloadsJson from "../../content/downloads.json";
import pageImagesJson from "../../content/page-images.json";
import projectImagesJson from "../../content/project-images.json";
import projectTextJson from "../../content/project-text.json";
import projectsJson from "../../content/projects.json";

/**
 * Typed access to the committed content files.
 *
 * Content is data, not code (CLAUDE.md: "adding a project is a JSON row, not a
 * deploy of new components"). Every file here is GENERATED from the scraped
 * pages in `directives/01092026_spandesign_site/site_text/` by a script in
 * `directives/checkpoints/s2_tools/`, so every value rendered on the page
 * carries the url it came from.
 *
 * S-2 replaced `content/proof.json` (15 projects, S-1) with
 * `content/projects.json` (all 36, tagged branch x product). Two files holding
 * the same projects would be the duplicated-state bug, so proof.json is gone and
 * the proof strip reads from here instead.
 */

export { BRANCHES, PRODUCTS, isBranch, isProduct } from "./taxonomy";
export type { Branch, Product } from "./taxonomy";
import type { Branch, Product } from "./taxonomy";

/** How confident the branch tag is, given what the source page actually said. */
export type TagConfidence = "high" | "medium" | "low" | "none";

export type Project = {
  slug: string;
  /** Taken from the source page's own client_name / project_name. Never typed by hand. */
  display_name: string;
  display_name_from: "client_name" | "project_name";
  project_name_raw: string;
  city: string | null;
  /**
   * `null` means the source page does not support any of the six branches: a
   * private house, a shop, a showroom, or a page carrying only a title and
   * photographs. It is an answer, not a missing value, and it is the reason no
   * invented reference can reach a branch page.
   */
  branch: Branch | null;
  branch_confidence: TagConfidence;
  branch_evidence: { field: string | null; quote: string };
  products: Product[];
  product_evidence: Array<{ product: Product; field: string; quote: string }>;
  products_raw: string[] | null;
  building_type_raw: string | null;
  sector_raw: string | null;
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

export type PageImageRecord = {
  /** Path under /public. */
  file: string;
  width: number;
  height: number;
  kb: number;
  /** The file in directives/.../assets/ this was copied from. */
  source_asset: string;
  /** The old spandesign.nl page that used this photograph for this subject. */
  source_url: string;
  shows: string;
};

export type DownloadGroup = "documentatie" | "tekeningen" | "publicatie" | "film";

export type DownloadItem = {
  group: DownloadGroup;
  id: string;
  kind: "file" | "link";
  title_nl: string;
  title_en: string;
  href: string;
  format?: string;
  bytes?: number;
  kb?: number;
  sha256?: string;
  source_asset?: string;
  source_page: string;
  note?: string;
};

export type ProjectPhoto = {
  /** Path under /public. */
  file: string;
  width: number;
  height: number;
  kb: number;
  /** The file in directives/.../assets/ this was derived from. */
  source_asset: string;
  /** The original upload url on the old site. */
  source_url: string;
  sha256_source: string;
  /** The old project page this photograph was published on. */
  page_url: string;
  /** 1-based position on that page; 1 is the cover. */
  order_on_page: number;
};

export type ProjectTextLocale = {
  /** Short paragraphs, written from the source page. Empty when the page had only a title and photographs. */
  body: string[];
  /** The "Folie:" lines the old page listed, when it did. */
  materials: string[];
};

export type ProjectText = {
  source_url: string;
  nl: ProjectTextLocale;
  en: ProjectTextLocale;
  /** What was deliberately left out and why, for the next editor. */
  note?: string;
};

const projectsDoc = projectsJson as unknown as {
  _total: number;
  items: Project[];
};
const projectImages = (projectImagesJson as unknown as { images: Record<string, ProjectPhoto[]> }).images;
const projectText = (projectTextJson as unknown as { items: Record<string, ProjectText> }).items;
const branchImages = branchImagesJson as Record<string, BranchImage>;
const pageImages = (pageImagesJson as unknown as { images: Record<string, PageImageRecord> }).images;
const downloadsDoc = downloadsJson as unknown as {
  groups: DownloadGroup[];
  items: DownloadItem[];
};

/** All 36 reference projects, in source order. */
export function getProjects(): Project[] {
  return projectsDoc.items;
}

/** One project by its slug, or null. The slug is also its Dutch URL (S-3). */
export function getProjectBySlug(slug: string): Project | null {
  return projectsDoc.items.find((p) => p.slug === slug) ?? null;
}

/**
 * A project's photographs in the order the old page showed them; the first is
 * the cover. Empty rather than a placeholder when there are none, for the same
 * reason `getBranchImage` returns null: a missing photograph should look missing.
 */
export function getProjectPhotos(slug: string): ProjectPhoto[] {
  return projectImages[slug] ?? [];
}

/** The authored text for a project, or null when none was written. */
export function getProjectText(slug: string): ProjectText | null {
  return projectText[slug] ?? null;
}

/** How many reference projects exist in total. Read from the data, not hardcoded. */
export function getProjectCount(): number {
  return projectsDoc._total;
}

/**
 * The projects filed under one branch.
 *
 * Returns only projects whose source page actually supports that branch, so a
 * branch with thin evidence shows a short list rather than a padded one. `zorg`
 * legitimately returns one project today; that is the data telling the truth.
 */
export function getProjectsByBranch(branch: Branch): Project[] {
  return projectsDoc.items.filter((p) => p.branch === branch);
}

/** The projects that used one product, by the same rule. */
export function getProjectsByProduct(product: Product): Project[] {
  return projectsDoc.items.filter((p) => p.products.includes(product));
}

/**
 * Buildings for the home page's proof strip.
 *
 * Only projects carrying a branch tag: those are the public buildings a B2B
 * buyer is looking for, and it keeps private houses out of a business proof
 * strip without a second list to maintain. `limit` trims, never pads, so the
 * strip can only ever show fewer real buildings and never an invented one.
 */
export function getProofItems(limit?: number): Project[] {
  const items = projectsDoc.items.filter((p) => p.branch !== null);
  return typeof limit === "number" ? items.slice(0, limit) : items;
}

/** Total project count, for copy that refers to the whole reference set. */
export function getProofSourceCount(): number {
  return projectsDoc._total;
}

/**
 * The photograph for a branch.
 *
 * Returns null rather than a placeholder when a branch has no photo yet: a tile
 * with no image is a visible gap someone fixes, while a grey placeholder box
 * silently ships as if it were the design.
 */
export function getBranchImage(branch: Branch): BranchImage | null {
  return branchImages[branch] ?? null;
}

/** Every download, in the order the old site listed them. */
export function getDownloads(): DownloadItem[] {
  return downloadsDoc.items;
}

/** Downloads grouped as the old site grouped them, empty groups omitted. */
export function getDownloadsByGroup(): Array<{
  group: DownloadGroup;
  items: DownloadItem[];
}> {
  return downloadsDoc.groups
    .map((group) => ({
      group,
      items: downloadsDoc.items.filter((i) => i.group === group),
    }))
    .filter((g) => g.items.length > 0);
}

/**
 * A product or about-page photograph.
 *
 * Returns null rather than a placeholder for the same reason `getBranchImage`
 * does: a missing photograph should look missing.
 */
export function getPageImage(key: string): PageImageRecord | null {
  return pageImages[key] ?? null;
}
