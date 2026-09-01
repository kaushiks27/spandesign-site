import { useTranslations } from "next-intl";

/**
 * The quiz entry card. The quiz itself is S-4; this is its front door.
 *
 * The CTA points at `#quiz` rather than a route that does not exist yet, so
 * nothing on the page links into a 404 before S-4 lands.
 */
export function QuizEntry() {
  const t = useTranslations("quiz");
  return (
    <section id="quiz" className="scroll-mt-24 bg-ink py-[var(--space-4xl)]">
      <div className="mx-auto w-full max-w-[var(--container)] px-6 sm:px-8">
        <div className="max-w-[var(--measure)]">
          <p
            className="text-xs font-medium uppercase text-white/70"
            style={{ letterSpacing: "var(--tracking-label)" }}
          >
            {t("eyebrow")}
          </p>
          <h2
            className="mt-4 text-[clamp(1.75rem,4vw,3rem)] font-semibold text-white"
            style={{
              lineHeight: "var(--leading-title)",
              letterSpacing: "var(--tracking-title)",
            }}
          >
            {t("heading")}
          </h2>
          <p className="mt-6 text-base text-white/85 sm:text-lg">{t("body")}</p>

          <div className="mt-9 flex flex-col gap-4 sm:flex-row sm:items-center">
            <a
              href="#quiz"
              className="press inline-flex items-center justify-center rounded-full bg-paper px-7 py-3.5 text-base font-medium text-ink transition-colors duration-[var(--dur-fast)] hover:bg-white/90"
            >
              {t("cta")}
            </a>
            <span className="text-sm text-white/70">{t("note")}</span>
          </div>
        </div>
      </div>
    </section>
  );
}
