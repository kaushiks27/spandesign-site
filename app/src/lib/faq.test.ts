import { strict as assert } from "node:assert";
import { readFileSync } from "node:fs";
import { test } from "node:test";
import { priceFaq, priceMayGoPublic, selectFaq, type FaqItem, type PricingData } from "./faq.ts";

/**
 * Fixtures come in through `fs`, matching `jsonld.test.ts`, so this module's
 * import graph stays plain and `node --test` can run the file as it is.
 */
const read = (p: string) => JSON.parse(readFileSync(new URL(p, import.meta.url), "utf8"));
const nl = read("../../messages/nl.json");
const en = read("../../messages/en.json");
const pricing = read("../../content/pricing.json") as PricingData;
const LOCALES: Record<string, typeof nl> = { nl, en };

test("every id a page asks for resolves, in both languages", () => {
  for (const [name, msg] of Object.entries(LOCALES)) {
    for (const group of ["branchPages", "productPages"]) {
      for (const [page, value] of Object.entries(msg[group] as Record<string, { faq?: string[] }>)) {
        const ids = value?.faq;
        if (!ids) continue;
        const picked = selectFaq(msg.faqPage.items as FaqItem[], ids);
        assert.equal(picked.length, 5, `${name} ${group}.${page} should show five questions`);
        for (const item of picked) {
          assert.ok(item.question.trim().length > 0, `${name} ${group}.${page}: empty question`);
          assert.ok(item.answer.trim().length > 20, `${name} ${group}.${page}: answer too thin`);
        }
      }
    }
  }
});

test("all ten product and branch pages carry a block", () => {
  let n = 0;
  for (const group of ["branchPages", "productPages"]) {
    for (const value of Object.values(nl[group] as Record<string, { faq?: string[] }>)) {
      if (value && typeof value === "object" && value.faq) n += 1;
    }
  }
  assert.equal(n, 10, `expected 10 pages with an FAQ block, found ${n}`);
});

test("the two languages show the same questions on the same page", () => {
  for (const group of ["branchPages", "productPages"]) {
    for (const page of Object.keys(nl[group])) {
      const a = (nl[group] as Record<string, { faq?: string[] }>)[page]?.faq;
      const b = (en[group] as Record<string, { faq?: string[] }>)[page]?.faq;
      assert.deepEqual(a, b, `${group}.${page} differs between nl and en`);
    }
  }
});

test("a missing id fails loudly rather than shipping a short block", () => {
  assert.throws(() => selectFaq(nl.faqPage.items as FaqItem[], ["acoustic", "no-such-id"]), /no-such-id/);
});

test("the price answer is complete whenever it is switched on", () => {
  // Kaushik published this on 02-09-2026 so Michael can read it on the preview,
  // which is noindex and closed to crawlers. `michael_confirmed` is separate and
  // still false, and the next test is what keeps that honest before go-live.
  if (!pricing.confirmed) {
    assert.equal(priceFaq(pricing, "nl"), null);
    assert.equal(priceFaq(pricing, "en"), null);
  } else {
    for (const locale of ["nl", "en"]) {
      const item = priceFaq(pricing, locale);
      assert.ok(item && item.answer.trim().length > 40, `${locale}: confirmed but the answer is missing or thin`);
    }
  }
});

test("a price the client has not confirmed never ships to a public host", () => {
  // The real gate. S-6 points NEXT_PUBLIC_SITE_URL at spandesign.nl, and that is
  // the moment an unconfirmed number stops being a draft Michael can correct and
  // starts being a claim on his own website. Principle 6 and lesson L5.
  //
  // Widened at L-2 (launch decision L-A5, 19-10-2026), not removed: a NAMED,
  // DATED approval on Michael's behalf now also passes. `priceMayGoPublic` is
  // the rule; the fixtures below prove it still refuses an anonymous one.
  const site = process.env.NEXT_PUBLIC_SITE_URL ?? "";
  const isPreview = site === "" || /(^|\.)fly\.dev$/i.test(new URL(site || "http://localhost").hostname);
  assert.ok(isPreview || priceMayGoPublic(pricing),
    `content/pricing.json publishes a price nobody has signed for, and this build targets ${site}. ` +
    `Get Michael's written yes (michael_confirmed), record a named, dated approval (approved_by + approved_on), ` +
    `or set confirmed back to false.`);
});

test("the public-price rule refuses an approval without a name or a real date", () => {
  const base: PricingData = { confirmed: true, michael_confirmed: false, proposed: {} };
  const today = new Date("2026-10-19T12:00:00Z");
  assert.equal(priceMayGoPublic({ ...base, confirmed: false }, today), true, "switched off: nothing to publish");
  assert.equal(priceMayGoPublic({ ...base, michael_confirmed: true }, today), true, "Michael's own yes");
  assert.equal(priceMayGoPublic({ ...base, approved_by: "Kaushik, on Michael's behalf", approved_on: "2026-10-19" }, today), true);
  assert.equal(priceMayGoPublic(base, today), false, "no approval at all");
  assert.equal(priceMayGoPublic({ ...base, approved_by: "  ", approved_on: "2026-10-19" }, today), false, "blank name");
  assert.equal(priceMayGoPublic({ ...base, approved_by: "Kaushik" }, today), false, "no date");
  assert.equal(priceMayGoPublic({ ...base, approved_by: "Kaushik", approved_on: "19-10-2026" }, today), false, "wrong format");
  assert.equal(priceMayGoPublic({ ...base, approved_by: "Kaushik", approved_on: "2026-02-30" }, today), false, "no such day");
  assert.equal(priceMayGoPublic({ ...base, approved_by: "Kaushik", approved_on: "2026-12-01" }, today), false, "future date");
});
