import type { Metadata } from "next";
import { useTranslations } from "next-intl";
import { getTranslations, setRequestLocale } from "next-intl/server";
import { use } from "react";
import { getPathname } from "@/i18n/navigation";
import type { AppPathname, Locale } from "@/i18n/routing";
import { Hero } from "@/components/Hero";
import { PromiseLine } from "@/components/PromiseLine";
import { QuizEntry } from "@/components/QuizEntry";
import { ProductTiles } from "@/components/ProductTiles";
import { BranchTiles } from "@/components/BranchTiles";
import { ProofStrip } from "@/components/ProofStrip";
import { ContactBlock } from "@/components/ContactBlock";
import { JsonLd } from "@/components/JsonLd";
import { PageLd } from "@/components/PageLd";
import { PRODUCTS } from "@/lib/content";
import { itemListLd } from "@/lib/jsonld";
import { pageSeo } from "@/lib/metadata";

/**
 * Home page (S-1).
 *
 * Section order is the slicing plan's: hero, promise, quiz entry, products,
 * branches, proof, contact. Every section is a server component; nothing here
 * ships JavaScript to the browser except the language toggle.
 */
export async function generateMetadata({
  params,
}: {
  params: Promise<{ locale: Locale }>;
}): Promise<Metadata> {
  const { locale } = await params;
  const t = await getTranslations({ locale, namespace: "meta" });
  return pageSeo({
    href: "/",
    locale,
    title: t("title"),
    description: t("description"),
  });
}

export default function HomePage({
  params,
}: {
  params: Promise<{ locale: Locale }>;
}) {
  const { locale } = use(params);
  setRequestLocale(locale);
  return <HomePageBody locale={locale} />;
}

function HomePageBody({ locale }: { locale: Locale }) {
  const tm = useTranslations("meta");
  const tp = useTranslations("products");

  /**
   * The four products, read from the same `PRODUCTS` array and the same message
   * keys `<ProductTiles />` renders below. That is the whole point: an
   * `ItemList` is a claim that this page presents these items in this order, so
   * it is built from the page's own array rather than written out again here. A
   * fifth product added to the taxonomy appears in both places or in neither.
   */
  const products = PRODUCTS.map((product) => ({
    name: tp(`${product}.name`),
    description: tp(`${product}.body`),
    pathname: getPathname({ href: `/product/${product}` as AppPathname, locale }),
  }));

  return (
    <>
      <PageLd href="/" title={tm("title")} description={tm("description")} />
      <JsonLd
        nodes={[itemListLd({ id: "products", name: tp("heading"), items: products })]}
      />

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
