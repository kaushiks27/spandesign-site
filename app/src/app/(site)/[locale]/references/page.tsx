import type { Metadata } from "next";
import { useTranslations } from "next-intl";
import { getTranslations, setRequestLocale } from "next-intl/server";
import { use } from "react";
import { Breadcrumbs } from "@/components/Breadcrumbs";
import { PageLd } from "@/components/PageLd";
import { ContactBlock } from "@/components/ContactBlock";
import { PageHero } from "@/components/PageHero";
import { ReferencesGrid } from "@/components/ReferencesGrid";
import type { Locale } from "@/i18n/routing";
import { getProjects } from "@/lib/content";
import { pageSeo } from "@/lib/metadata";
import { toGridItems } from "@/lib/project-cards";

/**
 * `/referenties` (WordPress URL, byte for byte) and `/en/references`.
 *
 * Job 2 in CLAUDE.md: a buyer finds work like theirs in two clicks. The page
 * is static; the 36 cards are in the HTML and the filtering happens in the
 * browser (see ReferencesGrid for why).
 */
export async function generateMetadata({
  params,
}: {
  params: Promise<{ locale: Locale }>;
}): Promise<Metadata> {
  const { locale } = await params;
  const t = await getTranslations({ locale, namespace: "referencesPage" });
  return pageSeo({
    href: "/references",
    locale,
    title: t("metaTitle"),
    description: t("metaDescription"),
  });
}

export default function ReferencesPage({
  params,
}: {
  params: Promise<{ locale: Locale }>;
}) {
  const { locale } = use(params);
  setRequestLocale(locale);
  return <ReferencesBody />;
}

function ReferencesBody() {
  const t = useTranslations("referencesPage");
  const tn = useTranslations("nav");
  const tb = useTranslations("branches");
  const tp = useTranslations("products");

  const items = toGridItems(getProjects(), {
    branchName: (b) => tb(`${b}.name`),
    productName: (p) => tp(`${p}.name`),
    alt: (name, city) =>
      city ? t("photoAlt", { name, city }) : t("photoAltNoCity", { name }),
  });

  return (
    <>
      <PageLd href="/references" title={t("metaTitle")} description={t("metaDescription")} />

      <Breadcrumbs
        label={tn("breadcrumb")}
        trail={[{ href: "/", label: tn("homeShort") }]}
        current={tn("references")}
      />
      <PageHero eyebrow={t("eyebrow")} heading={t("heading")} lead={t("lead")} />
      <ReferencesGrid items={items} />
      <ContactBlock />
    </>
  );
}
