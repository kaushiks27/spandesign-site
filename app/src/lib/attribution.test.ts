import { strict as assert } from "node:assert";
import { readdirSync, readFileSync } from "node:fs";
import { test } from "node:test";

/**
 * The guard behind known issue #21.
 *
 * WHAT WENT WRONG. B4-3 read eleven of our pages the way an AI assistant does,
 * from the `<main>` element only, and asked Claude, ChatGPT and Gemini whether
 * each page was worth citing. Four pages failed one fact: the company's own
 * name. `/akoestische-oplossingen/`, `/en/acoustic-solutions/`,
 * `/branches/zwembad/` and `/en/sectors/swimming-pool/` carried "SPANdesign"
 * exactly once inside `<main>`, as the local part of `info@spandesign.nl`, and
 * nowhere in a sentence. All three assistants said so independently.
 *
 * WHY A TEST AND NOT FOUR SENTENCES. The pages that passed passed by accident: a
 * shared FAQ answer, or a project row that happens to be SPANdesign's own
 * office, carried the name. Nothing made it true, so nothing stopped the next
 * page being written without it. These two tests make it a build failure
 * instead of a finding someone has to buy 150 model answers to notice.
 *
 * An email address does not count, which is the whole point, so it is stripped
 * before the check.
 */
const read = (p: string) => JSON.parse(readFileSync(new URL(p, import.meta.url), "utf8"));
const LOCALES: Record<string, Record<string, unknown>> = {
  nl: read("../../messages/nl.json"),
  en: read("../../messages/en.json"),
};

type PageCopy = { lead?: string; sections?: Array<{ heading: string; body: string[] }> };

/** Every word of prose a page contributes to `<main>`, with email addresses removed. */
function prose(page: PageCopy): string {
  const parts = [page.lead ?? "", ...(page.sections ?? []).flatMap((s) => [s.heading, ...s.body])];
  return parts.join(" ").replace(/[\w.+-]+@[\w.-]+/g, " ");
}

test("every product and branch page names the company in its own prose", () => {
  let checked = 0;
  for (const [locale, msg] of Object.entries(LOCALES)) {
    for (const group of ["productPages", "branchPages"]) {
      const pages = msg[group] as Record<string, PageCopy>;
      for (const [slug, page] of Object.entries(pages)) {
        // The group also holds shared labels (eyebrow, column headings). Only
        // entries with real page copy are pages.
        if (!page || typeof page !== "object" || !page.sections) continue;
        checked += 1;
        assert.ok(
          /SPANdesign/i.test(prose(page)),
          `${locale} ${group}.${slug} never names SPANdesign outside an email address. ` +
            `An assistant reading this page cannot attribute it. See known issue #21.`,
        );
      }
    }
  }
  // Ten pages in two languages. A count, so a page that stops matching the
  // shape above fails here instead of being skipped in silence (lesson L1).
  assert.equal(checked, 20, `expected 20 page bodies, checked ${checked}`);
});

test("the contact block states the company name, in both languages", () => {
  for (const [locale, msg] of Object.entries(LOCALES)) {
    const contact = msg.contact as Record<string, string>;
    assert.ok(
      /SPANdesign/i.test(contact.company ?? ""),
      `${locale}: contact.company must name the company; it is on every page inside <main>`,
    );
  }
});

/**
 * The WebPage node, emitted per page rather than once in the layout, because a
 * layout cannot know its own pathname without a header read that would make all
 * sixty static pages dynamic. The cost of that choice is that a page can be
 * written without it, so this is the thing that notices.
 */
test("every page route renders <PageLd>", () => {
  const root = new URL("../app/(site)/[locale]/", import.meta.url);
  const found: string[] = [];
  const walk = (dir: URL, prefix: string) => {
    for (const entry of readdirSync(dir, { withFileTypes: true })) {
      if (entry.isDirectory()) walk(new URL(`${entry.name}/`, dir), `${prefix}${entry.name}/`);
      else if (entry.name === "page.tsx") {
        const src = readFileSync(new URL(entry.name, dir), "utf8");
        assert.ok(
          src.includes("<PageLd"),
          `${prefix}page.tsx does not render <PageLd>, so its WebPage node is missing`,
        );
        found.push(`${prefix}page.tsx`);
      }
    }
  };
  walk(root, "");
  assert.equal(found.length, 10, `expected 10 page routes, found ${found.length}: ${found.join(", ")}`);
});
