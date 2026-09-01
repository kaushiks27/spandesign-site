import type { Metadata } from "next";
import { useTranslations } from "next-intl";
import { getTranslations, setRequestLocale } from "next-intl/server";
import { use } from "react";
import { Breadcrumbs } from "@/components/Breadcrumbs";
import { ContactBlock } from "@/components/ContactBlock";
import { PageHero } from "@/components/PageHero";
import type { Locale } from "@/i18n/routing";
import { localeAlternates } from "@/lib/metadata";

/**
 * Contact. Dutch URL `/contact`, identical to the WordPress one, which the old
 * site links to from every project page.
 *
 * There is deliberately no form here. S-4 replaces the contact form with the
 * quiz (locked default L4), and shipping a form now would mean building
 * something whose replacement is already scheduled, and collecting leads with
 * nowhere to put them. Until then the page carries the address, the phone number
 * and the email address, which is what the old page carried too.
 */

export async function generateMetadata({
  params,
}: {
  params: Promise<{ locale: Locale }>;
}): Promise<Metadata> {
  const { locale } = await params;
  const t = await getTranslations({ locale, namespace: "contactPage" });
  return {
    title: t("metaTitle"),
    description: t("metaDescription"),
    alternates: localeAlternates("/contact"),
  };
}

export default function ContactPage({
  params,
}: {
  params: Promise<{ locale: Locale }>;
}) {
  const { locale } = use(params);
  setRequestLocale(locale);
  return <ContactPageBody />;
}

function ContactPageBody() {
  const t = useTranslations("contactPage");
  const tn = useTranslations("nav");

  return (
    <>
      <Breadcrumbs
        label={tn("breadcrumb")}
        trail={[{ href: "/", label: tn("homeShort") }]}
        current={tn("contact")}
      />
      <PageHero eyebrow={t("eyebrow")} heading={t("heading")} lead={t("lead")} />
      <ContactBlock />
    </>
  );
}
