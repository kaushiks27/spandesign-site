/**
 * Which questions a page shows, and the gate in front of the price answer.
 *
 * PURE ON PURPOSE (lesson L21). This module imports nothing, so `node --test`
 * runs it directly on Node 24. The pricing JSON is read at the edge, in
 * `pricing.ts`, and passed in. An earlier draft imported the JSON here and broke
 * the test runner, which is exactly what the house convention in
 * `jsonld.test.ts` already warned about: fixtures come in through the caller,
 * never through a pure module's import graph.
 */

export type FaqItem = { id?: string; question: string; answer: string };

export type PricingData = {
  /** Whether any page renders the price answer at all. */
  confirmed: boolean;
  /**
   * Whether MICHAEL has approved the wording, which is a different question from
   * whether it is switched on. On 02-09-2026 Kaushik switched it on for the
   * preview so Michael could read it there; this stayed false. The build-time
   * gate in `faq.test.ts` uses the gap between the two to stop an unconfirmed
   * price from reaching a public host at S-6.
   */
  michael_confirmed?: boolean;
  proposed: Record<string, { question: string; answer: string }>;
};

/**
 * WHY IDS AND NOT COPIES. Every answer is SPANdesign's own answer and it lives
 * once, in `faqPage.items`. A page names the five it shows. Copying the text
 * into ten pages would put the same sentence in twenty places across two
 * languages, and the first correction Michael asks for would have to find all
 * twenty (CLAUDE.md principle 15c: duplicated state is a bug).
 */
export function selectFaq(all: FaqItem[], ids: string[]): FaqItem[] {
  const byId = new Map(all.filter((i) => i.id).map((i) => [i.id as string, i]));
  const missing = ids.filter((id) => !byId.has(id));
  if (missing.length > 0) {
    // A silently short block would publish four questions where five were meant
    // and nothing would ever say so. Fail where someone can see it.
    throw new Error(`FAQ ids not found in faqPage.items: ${missing.join(", ")}`);
  }
  return ids.map((id) => byId.get(id) as FaqItem);
}

/**
 * The price answer, or nothing.
 *
 * The number is Michael's own, from the meeting at 12:33. It is still not on the
 * website, because he has not approved that sentence for the website, and a
 * number he has not approved is the cardinal sin this project names first
 * (principle 6, lesson L5). So this returns null until `content/pricing.json`
 * says `confirmed: true`. Turning it on is an edit to that file carrying his
 * name and the date. No component changes and no new code ship with it.
 */
export function priceFaq(pricing: PricingData, locale: string): FaqItem | null {
  if (!pricing.confirmed) return null;
  const p = pricing.proposed[locale];
  if (!p) return null;
  return { id: "price", question: p.question, answer: p.answer };
}
