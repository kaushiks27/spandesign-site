import type { Metadata } from "next";
import { useTranslations } from "next-intl";
import { getTranslations, setRequestLocale } from "next-intl/server";
import { use } from "react";
import { Breadcrumbs } from "@/components/Breadcrumbs";
import { PageLd } from "@/components/PageLd";
import { ContactBlock } from "@/components/ContactBlock";
import { PageHero } from "@/components/PageHero";
import { ProseSection } from "@/components/ProseSection";
import type { Locale } from "@/i18n/routing";
import { getPageImage } from "@/lib/content";
import { pageSeo } from "@/lib/metadata";

/**
 * About. Dutch URL `/over-ons`, identical to the WordPress one.
 *
 * What is deliberately NOT on this page: a founding year. The sources disagree
 * (2012, 2013, "meer dan 20 jaar") and lesson L5 says a disputed fact is a trap,
 * not a gap. The page says what the sources agree on and Michael can add the
 * year at copy sign-off if he wants it.
 *
 * The two names on the old page, Coen Reijnen and Ton Schilders, are kept
 * because `site_text/over-ons.md` states them plainly. The recycling and
 * NEN-EN 14716 claims are the old page's own words too.
 */

type Section = { heading: string; body: string[] };

export async function generateMetadata({
  params,
}: {
  params: Promise<{ locale: Locale }>;
}): Promise<Metadata> {
  const { locale } = await params;
  const t = await getTranslations({ locale, namespace: "aboutPage" });
  return pageSeo({
    href: "/about",
    locale,
    title: t("metaTitle"),
    description: t("metaDescription"),
  });
}

export default function AboutPage({
  params,
}: {
  params: Promise<{ locale: Locale }>;
}) {
  const { locale } = use(params);
  setRequestLocale(locale);
  return <AboutPageBody />;
}

function AboutPageBody() {
  const t = useTranslations("aboutPage");
  const tn = useTranslations("nav");

  const hero = getPageImage("about");
  const mvo = getPageImage("about-mvo");
  const sections = t.raw("sections") as Section[];

  return (
    <>
      <PageLd href="/about" title={t("metaTitle")} description={t("metaDescription")} />

      <Breadcrumbs
        label={tn("breadcrumb")}
        trail={[{ href: "/", label: tn("homeShort") }]}
        current={tn("about")}
      />

      <PageHero
        eyebrow={t("eyebrow")}
        heading={t("heading")}
        lead={t("lead")}
        image={
          hero
            ? { src: hero.file, alt: t("imageAlt"), width: hero.width, height: hero.height }
            : undefined
        }
      />

      {sections.map((section, index) => (
        <ProseSection
          key={section.heading}
          heading={section.heading}
          paragraphs={section.body}
          tint={index % 2 === 1}
          imageFirst={index % 2 === 1}
          image={
            index === 1 && mvo
              ? { src: mvo.file, alt: t("mvoImageAlt"), width: mvo.width, height: mvo.height }
              : undefined
          }
        />
      ))}

      <ContactBlock />
    </>
  );
}
