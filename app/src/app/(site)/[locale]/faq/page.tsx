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
import { RelatedLinks } from "@/components/RelatedLinks";
import type { AppPathname, Locale } from "@/i18n/routing";
import { PRODUCTS } from "@/lib/content";
import { getPathname } from "@/i18n/navigation";
import { faqPageLd } from "@/lib/jsonld";
import { pageSeo } from "@/lib/metadata";

/**
 * FAQ. Dutch URL `/faq`, identical to the WordPress one.
 *
 * All eleven questions are SPANdesign's own, from `site_text/faq.md`, rewritten
 * for plain language and never extended. The three questions a buyer most wants
 * answered, what it costs, how long it takes and how the process runs, are NOT
 * here, because the old site does not answer them and nobody has asked Michael
 * yet (lesson L5). They belong on the copy sign-off doc as questions, not on the
 * page as invented answers.
 *
 * S-5 adds FAQPage JSON-LD over exactly this list.
 */

type Item = { question: string; answer: string };

export async function generateMetadata({
  params,
}: {
  params: Promise<{ locale: Locale }>;
}): Promise<Metadata> {
  const { locale } = await params;
  const t = await getTranslations({ locale, namespace: "faqPage" });
  return pageSeo({
    href: "/faq",
    locale,
    title: t("metaTitle"),
    description: t("metaDescription"),
  });
}

export default function FaqPage({
  params,
}: {
  params: Promise<{ locale: Locale }>;
}) {
  const { locale } = use(params);
  setRequestLocale(locale);
  return <FaqPageBody />;
}

function FaqPageBody() {
  const t = useTranslations("faqPage");
  const tp = useTranslations("products");
  const tn = useTranslations("nav");
  const items = t.raw("items") as Item[];
  const locale = useLocale() as Locale;

  return (
    <>
      <PageLd href="/faq" title={t("metaTitle")} description={t("metaDescription")} />

      {/* Technique 1 in seo_aeo_research.md, over exactly the eleven questions
          rendered below. The markup and the page read the same array, so it is
          not possible to mark up a question the page does not answer, which is
          the thing Google penalises. */}
      <JsonLd nodes={[faqPageLd({ pathname: getPathname({ href: "/faq", locale }), items })]} />

      <Breadcrumbs
        label={tn("breadcrumb")}
        trail={[{ href: "/", label: tn("homeShort") }]}
        current={tn("faq")}
      />

      <PageHero eyebrow={t("eyebrow")} heading={t("heading")} lead={t("lead")} />

      <FaqList items={items} />

      <RelatedLinks
        heading={t("relatedHeading")}
        links={PRODUCTS.map((p) => ({
          href: `/product/${p}` as AppPathname,
          label: tp(`${p}.name`),
        }))}
      />

      <ContactBlock />
    </>
  );
}
