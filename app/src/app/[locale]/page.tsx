import { useTranslations } from "next-intl";
import { setRequestLocale } from "next-intl/server";
import { use } from "react";
import type { Locale } from "@/i18n/routing";

export default function HelloPage({
  params,
}: {
  params: Promise<{ locale: Locale }>;
}) {
  const { locale } = use(params);
  setRequestLocale(locale);

  const t = useTranslations("hello");

  return (
    <div className="flex flex-col gap-6 pt-10">
      <p className="text-xs font-medium uppercase tracking-widest text-foreground/50">
        {t("eyebrow")}
      </p>
      <h1 className="text-4xl font-semibold tracking-tight sm:text-5xl">
        {t("heading")}
      </h1>
      <p className="max-w-prose text-base leading-relaxed text-foreground/80">
        {t("body")}
      </p>
      <dl className="mt-2 grid gap-3 text-sm sm:grid-cols-2">
        <div className="rounded-lg border border-foreground/10 p-4">
          <dt className="text-foreground/60">{t("localeLabel")}</dt>
          {/* Rendered from the route param, so a wrong locale is visible on the
              page rather than hidden in the markup. */}
          <dd className="mt-1 font-mono text-base tabular-nums">{locale}</dd>
        </div>
        <div className="rounded-lg border border-foreground/10 p-4">
          <dt className="text-foreground/60">{t("pathLabel")}</dt>
          <dd className="mt-1 font-mono text-base">
            {locale === "nl" ? "/" : "/en"}
          </dd>
        </div>
      </dl>
    </div>
  );
}
