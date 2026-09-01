import { useTranslations } from "next-intl";
import { Link } from "@/i18n/navigation";

/**
 * The quiz entry card on the home page: the quiz's front door.
 *
 * S-4 gave it a destination. The CTA used to point at `#quiz`, which was this
 * very section, so pressing it did nothing. It now goes to /contact, where the
 * quiz lives (the WordPress URL every old project page already links to).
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
            <Link
              href="/contact"
              className="press inline-flex items-center justify-center rounded-full bg-paper px-7 py-3.5 text-base font-medium text-ink transition-colors duration-[var(--dur-fast)] hover:bg-white/90"
            >
              {t("cta")}
            </Link>
            <span className="text-sm text-white/70">{t("note")}</span>
          </div>
        </div>
      </div>
    </section>
  );
}
