import { notFound } from "next/navigation";
import type { Metadata } from "next";
import { useLocale, useTranslations } from "next-intl";
import { getTranslations, setRequestLocale } from "next-intl/server";
import { use } from "react";
import { Breadcrumbs } from "@/components/Breadcrumbs";
import { PageLd } from "@/components/PageLd";
import { JsonLd } from "@/components/JsonLd";
import { ContactBlock } from "@/components/ContactBlock";
import { FaqList } from "@/components/FaqList";
import { PageHero } from "@/components/PageHero";
import { ProjectList } from "@/components/ProjectList";
import { ProseSection } from "@/components/ProseSection";
import { RelatedLinks } from "@/components/RelatedLinks";
import { SpecList } from "@/components/SpecList";
import type { AppPathname, Locale } from "@/i18n/routing";
import {
  getPageImage,
  getProjectsByProduct,
  isProduct,
  PRODUCTS,
  type Product,
} from "@/lib/content";
import { getPathname } from "@/i18n/navigation";
import { faqPageLd, serviceLd } from "@/lib/jsonld";
import { selectFaq, type FaqItem } from "@/lib/faq";
import { getPriceFaq } from "@/lib/pricing";
import { pageSeo } from "@/lib/metadata";

/**
 * The four product pages (locked default L5).
 *
 * One route serves all four. The Dutch URLs are the WordPress ones
 * (`/spanplafond`, `/akoestische-oplossingen`, ...) and the English ones are
 * translated; both are mapped in `i18n/routing.ts`, which is also what stops a
 * product key here from drifting away from a published URL.
 *
 * Copy lives in `messages/*.json` under `productPages`, so adding a paragraph is
 * a data edit. Every factual line traces to `site_text/spanplafond.md`,
 * `akoestische-oplossingen.md`, `gespannen-wanden.md`,
 * `lichtarmaturen-en-objecten.md` or `faq.md`.
 */

type Section = { heading: string; body: string[] };

export function generateStaticParams() {
  return PRODUCTS.map((product) => ({ product }));
}

export async function generateMetadata({
  params,
}: {
  params: Promise<{ locale: Locale; product: string }>;
}): Promise<Metadata> {
  const { locale, product } = await params;
  if (!isProduct(product)) return {};
  const t = await getTranslations({ locale, namespace: `productPages.${product}` });
  return pageSeo({
    href: `/product/${product}` as AppPathname,
    locale,
    title: t("metaTitle"),
    description: t("metaDescription"),
    // The same photograph the page leads with, so the link preview and the page
    // show the same room.
    image: getPageImage(`product-${product}`)?.file,
  });
}

export default function ProductPage({
  params,
}: {
  params: Promise<{ locale: Locale; product: string }>;
}) {
  const { locale, product } = use(params);
  if (!isProduct(product)) notFound();
  setRequestLocale(locale);
  return <ProductPageBody product={product} />;
}

function ProductPageBody({ product }: { product: Product }) {
  const t = useTranslations(`productPages.${product}`);
  const tc = useTranslations("productPages");
  const tp = useTranslations("products");
  const tn = useTranslations("nav");
  const tf = useTranslations("faqPage");

  const image = getPageImage(`product-${product}`);
  const detail = product === "spanplafond" ? getPageImage("product-spanplafond-detail") : null;
  const sections = t.raw("sections") as Section[];
  const specs = t.raw("specs") as string[];
  const locale = useLocale() as Locale;

  /**
   * The five questions this page shows, plus the price answer when one is live.
   *
   * Technique 4 in `seo_aeo_research.md`, and the gap P-1 measured: an AI
   * assistant reading this page could name the company, the city, the product
   * and a real project, and then had to tell the buyer to ask us what it costs.
   * The answers are the ones already on the FAQ page, chosen for what goes wrong
   * in THIS room; nothing new is written here.
   */
  const faqItems: FaqItem[] = [
    ...selectFaq(tf.raw("items") as FaqItem[], t.raw("faq") as string[]),
    ...((): FaqItem[] => {
      const price = getPriceFaq(locale);
      return price ? [price] : [];
    })(),
  ];

  const projects = getProjectsByProduct(product);

  const productLabels = Object.fromEntries(
    PRODUCTS.map((p) => [p, tp(`${p}.name`)]),
  ) as Record<Product, string>;

  const pathname = getPathname({ href: `/product/${product}` as AppPathname, locale });

  return (
    <>
      <PageLd
        href={`/product/${product}` as AppPathname}
        title={t("metaTitle")}
        description={t("metaDescription")}
        image={image?.file}
      />

      {/* What SPANdesign will come and do for you, as a machine-readable claim.
          `provider` is an @id reference to the LocalBusiness node the layout
          emits, so the company's address is not restated here. */}
      <JsonLd
        nodes={[
          serviceLd({
            name: tp(`${product}.name`),
            description: t("metaDescription"),
            pathname,
            locale,
            image: image?.file,
          }),
          faqPageLd({ pathname, items: faqItems }),
        ]}
      />

      <Breadcrumbs
        label={tn("breadcrumb")}
        trail={[{ href: "/", label: tn("homeShort") }]}
        current={tp(`${product}.name`)}
      />

      <PageHero
        eyebrow={tc("eyebrow")}
        heading={t("heading")}
        lead={t("lead")}
        image={
          image
            ? {
                src: image.file,
                alt: t("imageAlt"),
                width: image.width,
                height: image.height,
              }
            : undefined
        }
      />

      {sections.map((section, index) => (
        <ProseSection
          key={section.heading}
          heading={section.heading}
          paragraphs={section.body}
          tint={index % 2 === 1}
          image={
            index === 0 && detail
              ? {
                  src: detail.file,
                  alt: t("detailImageAlt"),
                  width: detail.width,
                  height: detail.height,
                }
              : undefined
          }
        />
      ))}

      {specs.length > 0 ? <SpecList heading={tc("specsHeading")} items={specs} /> : null}

      <ProjectList
        heading={tc("projectsHeading")}
        intro={tc("projectsIntro")}
        projects={projects}
        productLabels={productLabels}
        columns={{
          project: tc("columnProject"),
          city: tc("columnCity"),
          products: tc("columnProducts"),
        }}
        empty={tc("projectsEmpty")}
      />

      <RelatedLinks
        heading={tc("relatedHeading")}
        links={PRODUCTS.filter((p) => p !== product).map((p) => ({
          href: `/product/${p}` as AppPathname,
          label: tp(`${p}.name`),
          body: tp(`${p}.body`),
        }))}
      />

      <FaqList heading={tc("faqHeading")} items={faqItems} />

      <ContactBlock />
    </>
  );
}
