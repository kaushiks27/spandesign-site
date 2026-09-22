import type { Metadata } from "next";
import { useTranslations } from "next-intl";
import { getTranslations, setRequestLocale } from "next-intl/server";
import { use } from "react";
import { Breadcrumbs } from "@/components/Breadcrumbs";
import { PageLd } from "@/components/PageLd";
import { ContactBlock } from "@/components/ContactBlock";
import { DownloadList } from "@/components/DownloadList";
import { PageHero } from "@/components/PageHero";
import type { Locale } from "@/i18n/routing";
import { getDownloadsByGroup, type DownloadGroup } from "@/lib/content";
import { pageSeo } from "@/lib/metadata";

/**
 * Downloads. Dutch URL `/downloads`, identical to the WordPress one, and the old
 * page's four in-page anchors (#documentatie, #tekeningen, #film, #publicatie)
 * still resolve because the group ids are unchanged.
 *
 * All 17 items come from `content/downloads.json`, generated from the files the
 * old site actually served, each carrying a sha256. The YouTube film is linked
 * rather than embedded: an embed sets Google cookies before consent (L13).
 */

export async function generateMetadata({
  params,
}: {
  params: Promise<{ locale: Locale }>;
}): Promise<Metadata> {
  const { locale } = await params;
  const t = await getTranslations({ locale, namespace: "downloadsPage" });
  return pageSeo({
    href: "/downloads",
    locale,
    title: t("metaTitle"),
    description: t("metaDescription"),
  });
}

export default function DownloadsPage({
  params,
}: {
  params: Promise<{ locale: Locale }>;
}) {
  const { locale } = use(params);
  setRequestLocale(locale);
  return <DownloadsPageBody locale={locale} />;
}

function DownloadsPageBody({ locale }: { locale: Locale }) {
  const t = useTranslations("downloadsPage");
  const tn = useTranslations("nav");
  const groups = getDownloadsByGroup();

  const groupLabels = {
    documentatie: t("groups.documentatie"),
    tekeningen: t("groups.tekeningen"),
    publicatie: t("groups.publicatie"),
    film: t("groups.film"),
  } satisfies Record<DownloadGroup, string>;

  return (
    <>
      <PageLd href="/downloads" title={t("metaTitle")} description={t("metaDescription")} />

      <Breadcrumbs
        label={tn("breadcrumb")}
        trail={[{ href: "/", label: tn("homeShort") }]}
        current={tn("downloads")}
      />

      <PageHero eyebrow={t("eyebrow")} heading={t("heading")} lead={t("lead")} />

      <DownloadList
        groups={groups}
        groupLabels={groupLabels}
        locale={locale}
        externalLabel={t("externalLabel")}
      />

      <ContactBlock />
    </>
  );
}
