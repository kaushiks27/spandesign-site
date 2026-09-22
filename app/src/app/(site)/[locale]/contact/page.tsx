import type { Metadata } from "next";
import { useTranslations } from "next-intl";
import { getTranslations, setRequestLocale } from "next-intl/server";
import { use } from "react";
import { Breadcrumbs } from "@/components/Breadcrumbs";
import { PageLd } from "@/components/PageLd";
import { ContactBlock } from "@/components/ContactBlock";
import { PageHero } from "@/components/PageHero";
import { Quiz } from "@/components/Quiz";
import type { Locale } from "@/i18n/routing";
import { pageSeo } from "@/lib/metadata";

/**
 * Contact, and since S-4 the home of the quiz.
 *
 * WHY THE QUIZ LIVES HERE. `/contact` is byte-identical to the WordPress URL it
 * replaces, and every one of the 36 old project pages links to it. It therefore
 * carries the site's contact-page history and needs no 301. Putting the quiz on
 * a brand-new `/offerte-aanvraag` would have started that URL's authority at
 * zero and left this page as a dead end.
 *
 * The address block stays below the quiz, without its usual call-to-action: a
 * button pointing at the page you are already on is noise. Some buyers will
 * always rather phone than answer questions, and the number has to stay one
 * scroll away for them.
 */

export async function generateMetadata({
  params,
}: {
  params: Promise<{ locale: Locale }>;
}): Promise<Metadata> {
  const { locale } = await params;
  const t = await getTranslations({ locale, namespace: "contactPage" });
  return pageSeo({
    href: "/contact",
    locale,
    title: t("metaTitle"),
    description: t("metaDescription"),
  });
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
  const tq = useTranslations("quizForm");
  const tm = useTranslations("contactPage");
  const tn = useTranslations("nav");

  return (
    <>
      <PageLd href="/contact" title={tm("metaTitle")} description={tm("metaDescription")} />

      <Breadcrumbs
        label={tn("breadcrumb")}
        trail={[{ href: "/", label: tn("homeShort") }]}
        current={tn("contact")}
      />
      <PageHero eyebrow={tq("eyebrow")} heading={tq("heading")} lead={tq("lead")} />
      {/* `id="quiz"` keeps the old in-page anchor working for anything that
          still points at it, including a link Michael may have sent someone. */}
      <div id="quiz" className="scroll-mt-24">
        <Quiz />
      </div>
      <ContactBlock showCta={false} />
    </>
  );
}
