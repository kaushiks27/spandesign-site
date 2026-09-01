import type { GridItem } from "@/components/ReferencesGrid";
import type { ProjectCardData } from "@/components/ProjectCard";
import { getProjectPhotos, type Project } from "./content";
import type { Branch, Product } from "./taxonomy";

export type CardLabels = {
  branchName: (b: Branch) => string;
  productName: (p: Product) => string;
  alt: (name: string, city: string | null) => string;
};

/**
 * Resolve a project row into what a card renders, in the page's language.
 *
 * The tagline is "Branch · Product, Product". A project the source does not
 * tag gets an empty tagline rather than a guess, which is the same rule the
 * grid's filters apply: what the page cannot support, the card does not say.
 */
export function toCardData(project: Project, labels: CardLabels): ProjectCardData {
  const cover = getProjectPhotos(project.slug)[0] ?? null;
  const parts: string[] = [];
  if (project.branch) parts.push(labels.branchName(project.branch));
  if (project.products.length > 0) {
    parts.push(project.products.map(labels.productName).join(", "));
  }
  return {
    slug: project.slug,
    name: project.display_name,
    city: project.city,
    tagline: parts.join(" · "),
    cover: cover ? { file: cover.file, width: cover.width, height: cover.height } : null,
    alt: labels.alt(project.display_name, project.city),
  };
}

export function toGridItems(projects: Project[], labels: CardLabels): GridItem[] {
  return projects.map((p) => ({
    ...toCardData(p, labels),
    branch: p.branch,
    products: p.products,
  }));
}
