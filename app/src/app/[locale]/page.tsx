import { setRequestLocale } from "next-intl/server";
import { use } from "react";
import type { Locale } from "@/i18n/routing";
import { Hero } from "@/components/Hero";
import { PromiseLine } from "@/components/PromiseLine";
import { QuizEntry } from "@/components/QuizEntry";
import { ProductTiles } from "@/components/ProductTiles";
import { BranchTiles } from "@/components/BranchTiles";
import { ProofStrip } from "@/components/ProofStrip";
import { ContactBlock } from "@/components/ContactBlock";

/**
 * Home page (S-1).
 *
 * Section order is the slicing plan's: hero, promise, quiz entry, products,
 * branches, proof, contact. Every section is a server component; nothing here
 * ships JavaScript to the browser except the language toggle.
 */
export default function HomePage({
  params,
}: {
  params: Promise<{ locale: Locale }>;
}) {
  const { locale } = use(params);
  setRequestLocale(locale);

  return (
    <>
      <Hero />
      <PromiseLine />
      <QuizEntry />
      <ProductTiles />
      <BranchTiles />
      <ProofStrip />
      <ContactBlock />
    </>
  );
}
