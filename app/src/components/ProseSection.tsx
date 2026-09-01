import Image from "next/image";
import type { PageImage } from "@/components/PageHero";

/**
 * A body section: a heading, one or more paragraphs, and an optional photograph
 * beside them.
 *
 * Paragraphs are an array rather than one blob so the copy stays editable as
 * data in `messages/*.json`. Body copy is capped at `--measure` (68ch) whether
 * or not there is an image next to it, because a 1280px-wide line of Dutch is
 * unreadable regardless of what sits beside it.
 */
export function ProseSection({
  eyebrow,
  heading,
  paragraphs,
  image,
  imageFirst = false,
  tint = false,
  id,
}: {
  eyebrow?: string;
  heading: string;
  paragraphs: string[];
  image?: PageImage;
  imageFirst?: boolean;
  tint?: boolean;
  id?: string;
}) {
  const body = (
    <div>
      {eyebrow ? (
        <p
          className="text-xs font-medium uppercase text-brand-text"
          style={{ letterSpacing: "var(--tracking-label)" }}
        >
          {eyebrow}
        </p>
      ) : null}
      <h2
        className="mt-4 max-w-[20ch] text-[clamp(1.5rem,3.5vw,2.5rem)] font-semibold text-ink"
        style={{
          lineHeight: "var(--leading-title)",
          letterSpacing: "var(--tracking-title)",
        }}
      >
        {heading}
      </h2>
      <div className="mt-6 grid max-w-[var(--measure)] gap-5">
        {paragraphs.map((p) => (
          <p key={p.slice(0, 48)} className="text-base text-ink-70 sm:text-lg">
            {p}
          </p>
        ))}
      </div>
    </div>
  );

  const picture = image ? (
    <div className="overflow-hidden rounded-[var(--radius-lg)] bg-ink-08">
      <Image
        src={image.src}
        alt={image.alt}
        width={image.width}
        height={image.height}
        sizes="(max-width: 1024px) 100vw, 50vw"
        className="h-auto w-full object-cover"
      />
    </div>
  ) : null;

  return (
    <section id={id} className={tint ? "bg-paper-off" : undefined}>
      <div className="mx-auto w-full max-w-[var(--container)] scroll-mt-24 px-6 py-[var(--space-3xl)] sm:px-8">
        {picture ? (
          <div className="grid items-center gap-12 lg:grid-cols-2 lg:gap-20">
            {/* Source order stays text-then-image so a screen reader and a
                narrow viewport both get the heading first; `lg:order-*` only
                swaps the columns visually. */}
            <div className={imageFirst ? "lg:order-2" : undefined}>{body}</div>
            <div className={imageFirst ? "lg:order-1" : undefined}>{picture}</div>
          </div>
        ) : (
          body
        )}
      </div>
    </section>
  );
}
