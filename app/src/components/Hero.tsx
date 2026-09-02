import Image from "next/image";
import { useTranslations } from "next-intl";
import { Link } from "@/i18n/navigation";
import { HeroLens } from "@/components/HeroLens";
import { HERO_VIDEO } from "@/lib/hero";

/**
 * Home hero.
 *
 * The poster is real (Zwembad Ooghduyne, from `assets/2019/07/BDF2110.jpg`).
 * The video is not: Kaushik generates it in Higgsfield per
 * `directives/01092026_spandesign_site/hero_video_walkthrough.md`.
 *
 * The <video> element is rendered only when HERO_VIDEO.available is true, so
 * dropping `hero.webm` / `hero.mp4` into /public/hero and flipping that one flag
 * ships the video with no other code change. Until then the poster is the hero
 * on its own, which is exactly what L6 asks for.
 *
 * Under prefers-reduced-motion globals.css removes [data-hero-video] entirely,
 * so the poster shows and no motion is rendered at all.
 */
export function Hero() {
  const t = useTranslations("hero");

  return (
    <section className="relative isolate min-h-[85svh] w-full overflow-hidden bg-ink">
      {/* The poster is the base layer. It is always present, so the hero never
          renders empty while a video buffers, and it is what shows under
          reduced motion. */}
      <Image
        src="/hero/hero-poster.jpg"
        alt={t("posterAlt")}
        fill
        priority
        sizes="100vw"
        className="object-cover object-center"
      />

      {/* P-5: the GetLayers Scene `lens-refraction`, over our own two rooms.
          It renders nothing at all under reduced motion, without a fine
          pointer, or below 1024px, and the poster above stays the hero on all
          three - so the poster is always the first paint and always the
          fallback, and three.js never loads on a phone. */}
      <HeroLens />

      {HERO_VIDEO.available ? (
        <video
          data-hero-video
          className="absolute inset-0 h-full w-full object-cover object-center"
          poster="/hero/hero-poster.jpg"
          autoPlay
          muted
          loop
          playsInline
          aria-hidden="true"
tabIndex={-1}
        >
          <source src="/hero/hero.webm" type="video/webm" />
          <source src="/hero/hero.mp4" type="video/mp4" />
        </video>
      ) : null}

      {/* Scrim, in two layers (P-5). Both live in globals.css, which carries the
          measurements and the arithmetic behind the alphas.

          `.hero-scrim` is the veil: the vertical shape this hero always had,
          heaviest at the foot under the caption. Below 1024px it is still the
          full 0.65 band, unchanged, because the copy spans 72 to 94% of the
          width there and there is no column to clear toward.

          `.hero-wash` only exists from 1024px up, where the widest line ends at
          53.8%. It carries the contrast under the copy so the veil does not have
          to carry it across the whole frame, which is what was dimming the room. */}
      <div aria-hidden="true" className="hero-scrim absolute inset-0" />
      <div aria-hidden="true" className="hero-wash absolute inset-0" />

      <div className="relative mx-auto flex min-h-[85svh] w-full max-w-[var(--container)] flex-col justify-end px-6 pb-16 pt-32 sm:px-8 sm:pb-20 lg:pb-24">
        <p
          className="text-xs font-medium uppercase text-white sm:text-sm"
          style={{ letterSpacing: "var(--tracking-label)" }}
        >
          {t("eyebrow")}
        </p>

        <h1
          className="mt-5 max-w-[16ch] text-[clamp(2.5rem,7vw,5.5rem)] font-semibold text-white"
          style={{
            lineHeight: "var(--leading-display)",
            letterSpacing: "var(--tracking-display)",
          }}
        >
          {t("heading")}
        </h1>

        <p className="mt-6 max-w-[46ch] text-base text-white sm:text-lg">
          {t("subline")}
        </p>

        <div className="mt-9 flex flex-col gap-3 sm:flex-row sm:items-center">
          {/* Goes to the quiz itself rather than to the section further down
              this page: the quiz is the job this button exists to start. */}
          <Link
            href="/contact"
            className="press inline-flex items-center justify-center rounded-full bg-brand-text px-7 py-3.5 text-base font-medium text-white transition-colors duration-[var(--dur-fast)] hover:bg-brand-deep"
          >
            {t("primaryCta")}
          </Link>
          <a
            href="#branches"
            className="press inline-flex items-center justify-center rounded-full border border-white/45 px-7 py-3.5 text-base font-medium text-white transition-colors duration-[var(--dur-fast)] hover:bg-white/10"
          >
            {t("secondaryCta")}
          </a>
        </div>

        {/* Caption names the real building. It sits in normal flow under the
            CTAs rather than absolutely positioned, which is what caused the
            overlapping-pill bug in the explored variant. */}
        <p className="mt-10 text-xs text-white sm:text-sm">
          {t("posterCaption")}
        </p>
      </div>
    </section>
  );
}
