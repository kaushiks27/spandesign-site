import type { Metadata } from "next";
import { useTranslations } from "next-intl";
import { getTranslations, setRequestLocale } from "next-intl/server";
import { use } from "react";
import { Breadcrumbs } from "@/components/Breadcrumbs";
import { PageLd } from "@/components/PageLd";
import { PageHero } from "@/components/PageHero";
import type { Locale } from "@/i18n/routing";
import { pageSeo } from "@/lib/metadata";

/**
 * The privacy statement. Dutch at `/privacyverklaring`, English at `/privacy`.
 *
 * WHY THIS PAGE EXISTS EVEN THOUGH GA4 WENT TO THE BACKLOG. Analytics is not
 * what made it necessary. The quiz is: it stores a name, a company, an email
 * address, a telephone number and a salted hash of an IP address, and it hands
 * two of those to Resend and Twilio. That is personal data being processed by a
 * Dutch company, which needs a statement whether or not a single tracker ever
 * ships. Dropping it with the analytics work would have quietly left the site
 * non-compliant on the one thing it already does.
 *
 * EVERY CLAIM ON THIS PAGE IS CHECKED AGAINST THE CODE, not written from a
 * template. "No cookies" is true because `localeCookie: false` was set in
 * `src/i18n/routing.ts` in the same slice and verified with `curl -I`. The list
 * of stored fields is the column list in `lib/leads.ts`. The two American
 * processors are named because Resend and Twilio really are American, and a
 * page claiming everything stays in the EU would have been the comfortable
 * sentence rather than the true one.
 *
 * ONE THING MICHAEL STILL HAS TO CONFIRM: the retention period. Two years after
 * the last contact is a reasonable default for a business that quotes projects
 * with long lead times, but nobody has asked him, and a privacy page with no
 * retention period at all is not an option. It is on his sign-off list.
 *
 * No hero photograph. A legal page that opens with a beautiful ceiling is
 * trying to sell during the one page where the visitor came to check something.
 */

type Section = { heading: string; body: string[]; items?: string[]; after?: string[] };

export async function generateMetadata({
  params,
}: {
  params: Promise<{ locale: Locale }>;
}): Promise<Metadata> {
  const { locale } = await params;
  const t = await getTranslations({ locale, namespace: "privacyPage" });
  return pageSeo({
    href: "/privacy",
    locale,
    title: t("metaTitle"),
    description: t("metaDescription"),
  });
}

export default function PrivacyPage({
  params,
}: {
  params: Promise<{ locale: Locale }>;
}) {
  const { locale } = use(params);
  setRequestLocale(locale);
  return <PrivacyPageBody />;
}

function PrivacyPageBody() {
  const t = useTranslations("privacyPage");
  const tn = useTranslations("nav");
  const tf = useTranslations("footer");
  const sections = t.raw("sections") as Section[];

  return (
    <>
      <PageLd href="/privacy" title={t("metaTitle")} description={t("metaDescription")} />

      <Breadcrumbs
        label={tn("breadcrumb")}
        trail={[{ href: "/", label: tn("homeShort") }]}
        current={tf("privacy")}
      />

      <PageHero eyebrow={t("eyebrow")} heading={t("heading")} lead={t("lead")} />

      <div className="mx-auto w-full max-w-[var(--container)] px-6 pb-[var(--space-4xl)] sm:px-8">
        {/* One narrow column. A legal page is read, not scanned, and `--measure`
            is the line length the rest of the site's body copy already uses. */}
        <div className="max-w-[var(--measure)]">
          <p className="text-sm text-ink-50">{t("updated")}</p>

          <div className="mt-12 grid gap-12">
            {sections.map((section) => (
              <section key={section.heading}>
                <h2
                  className="text-xl font-semibold text-ink sm:text-2xl"
                  style={{
                    lineHeight: "var(--leading-title)",
                    letterSpacing: "var(--tracking-title)",
                  }}
                >
                  {section.heading}
                </h2>

                <div className="mt-4 grid gap-4">
                  {section.body.map((paragraph) => (
                    <p key={paragraph.slice(0, 48)} className="text-base text-ink-70 sm:text-lg">
                      {paragraph}
                    </p>
                  ))}
                </div>

                {section.items ? (
                  <ul className="mt-4 grid list-disc gap-2 pl-5 text-base text-ink-70 marker:text-ink-15 sm:text-lg">
                    {section.items.map((item) => (
                      <li key={item.slice(0, 48)}>{item}</li>
                    ))}
                  </ul>
                ) : null}

                {section.after ? (
                  <div className="mt-4 grid gap-4">
                    {section.after.map((paragraph) => (
                      <p key={paragraph.slice(0, 48)} className="text-base text-ink-70 sm:text-lg">
                        {paragraph}
                      </p>
                    ))}
                  </div>
                ) : null}
              </section>
            ))}
          </div>
        </div>
      </div>
    </>
  );
}
