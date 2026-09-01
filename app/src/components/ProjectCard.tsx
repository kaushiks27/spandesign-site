import Image from "next/image";
import { Link } from "@/i18n/navigation";

/**
 * The data a card needs, resolved on the server so the client grid ships
 * plain strings: names and taglines are already in the page's language and
 * the cover is already the first photograph the old page showed.
 */
export type ProjectCardData = {
  slug: string;
  name: string;
  city: string | null;
  /** "Zwembad · Spanplafond, Akoestisch", or "" when the source supports no tag. */
  tagline: string;
  cover: { file: string; width: number; height: number } | null;
  alt: string;
};

/**
 * One project in the references grid (variant B, chosen by Kaushik at S-3).
 *
 * Photography leads: the name and city sit on the photograph, over the
 * `.photo-scrim` gradient, so nothing on the card competes with the room. The
 * whole card is one link. The hover zoom is gated to hover-capable pointers
 * (a tap on a phone must not leave the photo stuck at 1.03) and removed under
 * reduced motion.
 *
 * `feature` is the first card in the grid: full width and wider than tall at
 * `sm` and up, so the page opens on one big room rather than three small ones.
 */
export function ProjectCard({
  item,
  feature = false,
  eager = false,
}: {
  item: ProjectCardData;
  feature?: boolean;
  eager?: boolean;
}) {
  const ratio = feature ? "aspect-[3/2] sm:aspect-[21/9]" : "aspect-[3/2]";
  const sizes = feature
    ? "(max-width: 1248px) 100vw, 1248px"
    : "(max-width: 640px) 100vw, (max-width: 1024px) 50vw, 33vw";

  return (
    <Link
      href={{ pathname: "/project/[slug]", params: { slug: item.slug } }}
      className={`group relative block overflow-hidden rounded-[var(--radius-lg)] bg-ink-08 ${ratio}`}
    >
      {item.cover ? (
        <Image
          src={item.cover.file}
          alt={item.alt}
          fill
          sizes={sizes}
          priority={eager}
          className="object-cover transition-transform duration-[var(--dur-slow)] ease-[var(--ease-out)] motion-reduce:transition-none [@media(hover:hover)_and_(pointer:fine)]:group-hover:scale-[1.03] motion-reduce:group-hover:scale-100"
        />
      ) : null}

      {/* Text over the photo. The gradient is a token-driven utility so the
          contrast argument in design_system.md §1 holds here too. When there
          is no photograph the card is paper-off with ink text instead: a
          missing photo should look missing, not like a design choice. */}
      <div
        className={
          item.cover
            ? "photo-scrim absolute inset-x-0 bottom-0 pt-24"
            : "absolute inset-0 flex flex-col justify-end bg-paper-off"
        }
      >
        <div className="p-5 sm:p-6">
          <h3
            className={`font-semibold ${feature ? "text-xl sm:text-2xl" : "text-lg"} ${item.cover ? "text-white" : "text-ink"}`}
            style={{ letterSpacing: "var(--tracking-title)" }}
          >
            {item.name}
          </h3>
          {item.city ? (
            <p className={`mt-0.5 text-sm ${item.cover ? "text-white" : "text-ink-70"}`}>
              {item.city}
            </p>
          ) : null}
          {item.tagline ? (
            <p className={`mt-2 text-[0.8125rem] ${item.cover ? "text-white" : "text-ink-70"}`}>
              {item.tagline}
            </p>
          ) : null}
        </div>
      </div>
    </Link>
  );
}
