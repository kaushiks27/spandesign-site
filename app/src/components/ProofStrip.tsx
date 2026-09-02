import Image from "next/image";
import { useTranslations } from "next-intl";
import { Link } from "@/i18n/navigation";
import { ProofStack } from "@/components/ProofStack";
import { getProofStack } from "@/lib/proof-stack";

/**
 * Named buildings, as rooms rather than as a list (P-3b).
 *
 * This section used to render every branch-tagged project as text in a
 * three-column grid, while 241 real photographs sat unused. It now shows six
 * rooms, one per branch, that pin and pile as you scroll: the GetLayers Section
 * `cards-almanac`, re-skinned to our tokens.
 *
 * Every card is server-rendered here and handed to `ProofStack` as children, so
 * the names, cities and photographs are in the HTML a crawler reads and only the
 * scroll behaviour ships as JavaScript. Names and cities come from
 * `projects.json` through `getProofStack`, so nothing on a card is typed by
 * hand and a building that is not really a SPANdesign project cannot appear.
 */
export function ProofStrip() {
  const t = useTranslations("proof");
  const tr = useTranslations("referencesPage");
  const tb = useTranslations("branches");
  const tp = useTranslations("products");

  const cards = getProofStack({
    branchName: (b) => tb(`${b}.name`),
    productName: (p) => tp(`${p}.name`),
    alt: (name, city) =>
      city ? tr("photoAlt", { name, city }) : tr("photoAltNoCity", { name }),
  });

  return (
    <section
      id="references"
      className="scroll-mt-24 border-y border-ink-15 bg-paper py-[var(--space-3xl)]"
    >
      <div className="mx-auto w-full max-w-[var(--container)] px-6 sm:px-8">
        <p
          className="text-xs font-medium uppercase text-brand-text"
          style={{ letterSpacing: "var(--tracking-label)" }}
        >
          {t("eyebrow")}
        </p>
        <h2
          className="mt-4 text-[clamp(1.5rem,3vw,2.25rem)] font-semibold text-ink"
          style={{
            lineHeight: "var(--leading-title)",
            letterSpacing: "var(--tracking-title)",
          }}
        >
          {t("heading")}
        </h2>
        <p className="mt-3 text-sm text-ink-70">{t("body")}</p>
      </div>

      <ProofStack
        announcements={cards.map((_, i) =>
          t("cardOf", { n: i + 1, total: cards.length }),
        )}
      >
        {cards.map((card, i) => (
          <article key={card.slug} className="proof-card" data-proof-card>
            <Link
              href={{ pathname: "/project/[slug]", params: { slug: card.slug } }}
              className="proof-link press"
            >
              <Image
                src={card.photo.file}
                alt={card.alt}
                fill
                /* The card is capped at 1080 CSS px, and is close to the full
                   viewport width below that. */
                sizes="(max-width: 640px) 92vw, (max-width: 1024px) 86vw, 1080px"
                /* Only the first card can be near the fold on a tall screen;
                   the rest are five viewports down and must not compete with
                   the hero for bandwidth. */
                priority={false}
                loading={i === 0 ? "eager" : "lazy"}
                className="proof-cover"
              />
              <div className="photo-scrim proof-meta">
                <h3 className="proof-name">{card.name}</h3>
                {card.city ? <p className="proof-city">{card.city}</p> : null}
                {card.tagline ? (
                  <p className="proof-tagline">{card.tagline}</p>
                ) : null}
              </div>
              {/* Last child, so the buried-card dim covers the caption as the
                  filter it replaces did. Driven by ProofStack, inert here. */}
              <div className="proof-dim" data-proof-dim aria-hidden="true" />
            </Link>
          </article>
        ))}
      </ProofStack>

      <div className="mx-auto w-full max-w-[var(--container)] px-6 sm:px-8">
        {/* S-3: the strip now has somewhere to go. */}
        <Link
          href="/references"
          className="press inline-flex rounded-full bg-ink px-6 py-3 text-sm font-medium text-white transition-colors duration-[var(--dur-fast)] hover:bg-brand-deep"
        >
          {t("cta")}
        </Link>
      </div>
    </section>
  );
}
