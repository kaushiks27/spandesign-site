import Image from "next/image";
import { useTranslations } from "next-intl";
import { Link } from "@/i18n/navigation";
import type { AppPathname } from "@/i18n/routing";
import { BRANCHES, getBranchImage } from "@/lib/content";

/**
 * The six branch tiles (locked default L5).
 *
 * Layout note, and the reason this component looks the way it does: the explored
 * variant absolutely-positioned a small branch label inside the tile, which
 * landed on top of the "Bekijk ..." link and made both unreadable. Here the tile
 * is a single flex column in normal flow, so the heading, the body and the link
 * cannot overlap at any width. Nothing inside the tile is absolutely positioned
 * except the photograph and its scrim, which carry no text.
 *
 * `items-stretch` plus `h-full` keeps every tile in a row the same height, and
 * `mt-auto` pins the link to the bottom, so the links share a baseline across
 * the row even when the body copy runs to different lengths.
 */
export function BranchTiles() {
  const t = useTranslations("branches");

  return (
    <section
      id="branches"
      className="mx-auto w-full max-w-[var(--container)] scroll-mt-24 px-6 py-[var(--space-4xl)] sm:px-8"
    >
      <p
        className="text-xs font-medium uppercase text-brand-text"
        style={{ letterSpacing: "var(--tracking-label)" }}
      >
        {t("eyebrow")}
      </p>
      <h2
        className="mt-4 max-w-[20ch] text-[clamp(1.75rem,4vw,3rem)] font-semibold text-ink"
        style={{
          lineHeight: "var(--leading-title)",
          letterSpacing: "var(--tracking-title)",
        }}
      >
        {t("heading")}
      </h2>

      <ul className="mt-12 grid list-none grid-cols-1 items-stretch gap-6 p-0 sm:grid-cols-2 lg:grid-cols-3">
        {BRANCHES.map((branch) => {
          const image = getBranchImage(branch);
          return (
            <li key={branch} className="h-full">
              {/* Card-link pattern, same as the product tiles. `relative` is
                  what the heading link's full-card overlay anchors to. Before
                  S-5 this card had no link in it at all: the photograph, the
                  heading and the "View swimming pool" line were all inert. */}
              <article className="group relative flex h-full flex-col overflow-hidden rounded-[var(--radius-lg)] border border-ink-15 bg-paper transition-shadow duration-[var(--dur-fast)] hover:shadow-lg">
                <div className="relative aspect-[4/3] w-full overflow-hidden bg-ink-08">
                  {image ? (
                    <Image
                      src={image.file}
                      // The alt text is the branch name in the page's own
                      // language, never a filename (CLAUDE.md principle 5).
                      alt={t(`${branch}.name`)}
                      fill
                      sizes="(max-width: 640px) 100vw, (max-width: 1024px) 50vw, 33vw"
                      className="object-cover transition-transform duration-[var(--dur-slow)] ease-[var(--ease-out)] motion-reduce:transition-none [@media(hover:hover)_and_(pointer:fine)]:group-hover:scale-[1.03] motion-reduce:group-hover:scale-100"
                    />
                  ) : null}
                </div>

                {/* Normal flow from here down. Nothing can land on anything. */}
                <div className="flex flex-1 flex-col p-6">
                  <h3
                    className="text-xl font-semibold text-ink"
                    style={{ letterSpacing: "var(--tracking-title)" }}
                  >
                    <Link
                      href={`/branch/${branch}` as AppPathname}
                      className="after:absolute after:inset-0 after:content-['']"
                    >
                      {t(`${branch}.name`)}
                    </Link>
                  </h3>
                  <p className="mt-3 text-sm text-ink-70">{t(`${branch}.body`)}</p>

                  {/* mt-auto pins this to the bottom, so links line up across
                      the row regardless of body length. */}
                  {/* Decorative: the heading is the real link. */}
                  <span
                    aria-hidden="true"
                    className="mt-auto pt-6 text-sm font-medium text-brand-text"
                  >
                    {t("cta")} {t(`${branch}.name`).toLowerCase()}
                  </span>
                </div>
              </article>
            </li>
          );
        })}
      </ul>
    </section>
  );
}
