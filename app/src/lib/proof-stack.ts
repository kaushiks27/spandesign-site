import proofStackJson from "../../content/proof-stack.json";
import { getProjectBySlug } from "./content";
import type { Branch } from "./taxonomy";

/** One curated row of `content/proof-stack.json`, before the project is resolved. */
export type ProofStackRow = {
  branch: Branch;
  slug: string;
  photo: {
    file: string;
    width: number;
    height: number;
    kb: number;
    source_asset: string;
    source_url: string;
    resolution: "hd" | "web";
    master?: string;
    note?: string;
  };
  why: string;
};

/**
 * A card in the home page proof stack, resolved and in the page's language.
 *
 * `name` and `city` come from `projects.json` via `getProjectBySlug`, never from
 * the curated file, so the stack cannot drift from the reference data: rename a
 * project in one place and the home page follows.
 */
export type ProofStackCard = {
  slug: string;
  branch: Branch;
  name: string;
  city: string | null;
  /** "Zwembad · Spanplafond, Akoestisch", or "" when the source supports no tag. */
  tagline: string;
  photo: { file: string; width: number; height: number };
  alt: string;
};

export type ProofStackLabels = {
  branchName: (b: Branch) => string;
  productName: (p: string) => string;
  alt: (name: string, city: string | null) => string;
};

const rows = (proofStackJson as unknown as { items: ProofStackRow[] }).items;

/** The curated rows as committed, for tests and for provenance checks. */
export function getProofStackRows(): ProofStackRow[] {
  return rows;
}

/**
 * The stack, resolved against `projects.json`.
 *
 * A row whose slug no longer exists is DROPPED rather than rendered from the
 * curated file alone. The alternative is a card that outlives the project it
 * claims to show, which is the one failure this project treats as fatal
 * (CLAUDE.md principle 6). A short stack is visible; a stale card is not.
 */
export function getProofStack(labels: ProofStackLabels): ProofStackCard[] {
  const cards: ProofStackCard[] = [];

  for (const row of rows) {
    const project = getProjectBySlug(row.slug);
    if (!project) continue;

    const parts: string[] = [labels.branchName(row.branch)];
    if (project.products.length > 0) {
      parts.push(project.products.map(labels.productName).join(", "));
    }

    cards.push({
      slug: row.slug,
      branch: row.branch,
      name: project.display_name,
      city: project.city,
      tagline: parts.join(" · "),
      photo: {
        file: row.photo.file,
        width: row.photo.width,
        height: row.photo.height,
      },
      alt: labels.alt(project.display_name, project.city),
    });
  }

  return cards;
}
