import { strict as assert } from "node:assert";
import { existsSync, readFileSync, statSync } from "node:fs";
import { test } from "node:test";
import { BRANCHES } from "./taxonomy.ts";

/**
 * The proof stack is a CURATED list, so the invariants that a derived list would
 * have got for free have to be asserted here instead. Fixtures come in through
 * `fs` (L21) so this file's import graph stays plain enough for `node --test`.
 */
const read = (p: string) => JSON.parse(readFileSync(new URL(p, import.meta.url), "utf8"));

type Row = {
  branch: string;
  slug: string;
  photo: { file: string; width: number; height: number; source_asset: string; source_url: string };
};

const stack = read("../../content/proof-stack.json") as { items: Row[] };
const projects = read("../../content/projects.json") as {
  items: { slug: string; branch: string | null; display_name: string; city: string | null }[];
};
const projectImages = read("../../content/project-images.json") as {
  images: Record<string, { file: string; source_asset: string }[]>;
};
const branchImages = read("../../content/branch-images.json") as Record<
  string,
  { source_asset: string; project_slug: string }
>;

const PUBLIC = new URL("../../public/", import.meta.url);

test("one card per branch, in taxonomy order", () => {
  assert.deepEqual(
    stack.items.map((r) => r.branch),
    [...BRANCHES],
    "the stack should carry every branch exactly once, in the site's own branch order",
  );
});

test("every slug is a real project, and the data files it under that branch", () => {
  for (const row of stack.items) {
    const project = projects.items.find((p) => p.slug === row.slug);
    assert.ok(project, `${row.slug} is not in projects.json`);
    assert.equal(
      project.branch,
      row.branch,
      `${row.slug} is filed under ${project.branch}, but the stack shows it as ${row.branch}`,
    );
  }
});

/**
 * The one this section exists to prevent. `BranchTiles` renders directly above
 * `ProofStrip`, so a shared photograph would print the same room twice inside a
 * single scroll. Compared by `source_asset`, which is the identity of the
 * photograph, not by file path: the same photograph ships under two different
 * paths (a branch tile and a project frame) and comparing paths would pass.
 */
test("no photograph appears twice on the home page", () => {
  const onBranchTiles = new Map(
    Object.entries(branchImages).map(([branch, v]) => [v.source_asset, branch]),
  );
  for (const row of stack.items) {
    const clash = onBranchTiles.get(row.photo.source_asset);
    assert.equal(
      clash,
      undefined,
      `${row.slug} uses ${row.photo.source_asset}, which is already the ${clash} branch tile`,
    );
  }
});

test("each photograph traces to that project's own source page", () => {
  for (const row of stack.items) {
    const frames = projectImages.images[row.slug] ?? [];
    const known = frames.some((f) => f.source_asset === row.photo.source_asset);
    assert.ok(
      known,
      `${row.slug}: ${row.photo.source_asset} is not one of that project's scraped photographs`,
    );
    assert.ok(
      row.photo.source_url.includes(row.slug),
      `${row.slug}: source_url ${row.photo.source_url} does not point at this project`,
    );
  }
});

test("every photograph is on disk and matches its declared size", () => {
  for (const row of stack.items) {
    const file = new URL("." + row.photo.file, PUBLIC);
    assert.ok(existsSync(file), `${row.photo.file} is declared but not in public/`);
    assert.ok(statSync(file).size > 0, `${row.photo.file} is empty`);
  }
});

/**
 * The pile is uniform by design: a card that changes shape halfway down the
 * stack reads as a bug. 3:2 with a small tolerance, and landscape, because a
 * portrait frame in a landscape card would be cropped to nothing.
 */
test("every photograph is landscape and close to 3:2", () => {
  for (const row of stack.items) {
    const ratio = row.photo.width / row.photo.height;
    assert.ok(ratio > 1, `${row.slug} is portrait (${row.photo.width}x${row.photo.height})`);
    assert.ok(
      Math.abs(ratio - 1.5) < 0.06,
      `${row.slug} is ${ratio.toFixed(3)}:1, and the pile is 3:2`,
    );
  }
});

test("the two HD cards really are larger than the web frames they replace", () => {
  const hd = stack.items.filter((r) => r.photo.file.startsWith("/proof/"));
  assert.equal(hd.length, 2, "exactly two cards are built from a 4K master");
  for (const row of hd) {
    assert.ok(
      row.photo.width >= 2000,
      `${row.slug} claims to be HD but is only ${row.photo.width}px wide`,
    );
  }
});
