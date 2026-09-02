import { readFileSync } from "node:fs";
import { join } from "node:path";
import { priceFaq, type FaqItem, type PricingData } from "./faq";

/**
 * The edge where the pricing data is read. Server-only: every page that uses it
 * is a server component, so the file never reaches the browser and the unapproved
 * `proposed` text is not shipped to anyone while `confirmed` is false.
 */
const pricing = JSON.parse(
  readFileSync(join(process.cwd(), "content/pricing.json"), "utf8"),
) as PricingData;

/** The price question for this locale, or null while Michael has not confirmed it. */
export function getPriceFaq(locale: string): FaqItem | null {
  return priceFaq(pricing, locale);
}

/** True when a confirmed price answer is live. */
export const PRICE_PUBLISHED = pricing.confirmed;
