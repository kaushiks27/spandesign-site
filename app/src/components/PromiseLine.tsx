import { useTranslations } from "next-intl";

/** The one-line promise. Split so the country name can carry the brand colour
 *  at display size, where --brand is legal (24px+). */
export function PromiseLine() {
  const t = useTranslations("promise");
  return (
    <section className="mx-auto w-full max-w-[var(--container)] px-6 py-[var(--space-4xl)] sm:px-8">
      <p
        className="max-w-[22ch] text-[clamp(1.75rem,4.4vw,3.25rem)] font-semibold text-ink"
        style={{
          lineHeight: "var(--leading-title)",
          letterSpacing: "var(--tracking-title)",
        }}
      >
        {t("lead")} <span className="text-brand">{t("leadAccent")}</span>.
      </p>
      <p className="mt-8 max-w-[var(--measure)] text-lg text-ink-70">
        {t("body")}
      </p>
    </section>
  );
}
