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
import type { AppPathname, Locale } from "@/i18n/routing";
import {
  BRANCHES,
  getBranchImage,
  getProjectsByBranch,
  isBranch,
  PRODUCTS,
  type Branch,
  type Product,
} from "@/lib/content";
import { getPathname } from "@/i18n/navigation";
import { faqPageLd, serviceLd } from "@/lib/jsonld";
import { selectFaq, type FaqItem } from "@/lib/faq";
import { getPriceFaq } from "@/lib/pricing";
import { pageSeo } from "@/lib/metadata";

/**
 * The six branch pages (locked default L5): zwembad, kantoor, school,
 * hotel-horeca, museum-cultuur, zorg.
 *
 * These are the pages job 4 in CLAUDE.md is about: someone searching
 * "akoestisch plafond kantoor" should land on a page that names their room's
 * problem and then shows real buildings.
 *
 * The project table is whatever `content/projects.json` supports and nothing
 * more. `zorg` shows one project because one of the 36 scraped pages is a
 * hospital. Padding it would be inventing a reference, which is the one thing
 * this project treats as unforgivable.
 */

type Section = { heading: string; body: string[] };

export function generateStaticParams() {
  return BRANCHES.map((branch) => ({ branch }));
}

export async function generateMetadata({
  params,
}: {
  params: Promise<{ locale: Locale; branch: string }>;
}): Promise<Metadata> {
  const { locale, branch } = await params;
  if (!isBranch(branch)) return {};
  const t = await getTranslations({ locale, namespace: `branchPages.${branch}` });
  return pageSeo({
    href: `/branch/${branch}` as AppPathname,
    locale,
    title: t("metaTitle"),
    description: t("metaDescription"),
    image: getBranchImage(branch)?.file,
  });
}

export default function BranchPage({
  params,
}: {
  params: Promise<{ locale: Locale; branch: string }>;
}) {
  const { locale, branch } = use(params);
  if (!isBranch(branch)) notFound();
  setRequestLocale(locale);
  return <BranchPageBody branch={branch} />;
}

function BranchPageBody({ branch }: { branch: Branch }) {
  const t = useTranslations(`branchPages.${branch}`);
  const tc = useTranslations("branchPages");
  const tb = useTranslations("branches");
  const tp = useTranslations("products");
  const tn = useTranslations("nav");
  const tf = useTranslations("faqPage");

  const image = getBranchImage(branch);
  const sections = t.raw("sections") as Section[];
  const relevant = t.raw("products") as Product[];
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

  const projects = getProjectsByBranch(branch);

  const productLabels = Object.fromEntries(
    PRODUCTS.map((p) => [p, tp(`${p}.name`)]),
  ) as Record<Product, string>;

  const pathname = getPathname({ href: `/branch/${branch}` as AppPathname, locale });

  return (
    <>
      <PageLd
        href={`/branch/${branch}` as AppPathname}
        title={t("metaTitle")}
        description={t("metaDescription")}
        image={image?.file}
      />

      {/* The branch hub is the top of its cluster (technique 5). Typed Service
          rather than CollectionPage: the page is about the work SPANdesign does
          for this kind of building, and the projects under it are the proof. */}
      <JsonLd
        nodes={[
          serviceLd({
            name: tb(`${branch}.name`),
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
        current={tb(`${branch}.name`)}
      />

      <PageHero
        eyebrow={tc("eyebrow")}
        heading={t("heading")}
        lead={t("lead")}
        image={
          image
            ? {
                src: image.file,
                // Alt text is written per branch, in the page's own language,
                // and describes the room rather than naming a file.
                alt: t("imageAlt"),
                width: 1600,
                height: 1200,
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
        />
      ))}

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
        heading={tc("productsHeading")}
        links={relevant.map((p) => ({
          href: `/product/${p}` as AppPathname,
          label: tp(`${p}.name`),
          body: tp(`${p}.body`),
        }))}
      />

      <RelatedLinks
        heading={tc("relatedHeading")}
        links={BRANCHES.filter((b) => b !== branch).map((b) => ({
          href: `/branch/${b}` as AppPathname,
          label: tb(`${b}.name`),
        }))}
      />

      <FaqList heading={tc("faqHeading")} items={faqItems} />

      <ContactBlock />
    </>
  );
}
