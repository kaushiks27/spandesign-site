import Image from "next/image";

export type PageImage = {
  src: string;
  alt: string;
  width: number;
  height: number;
};

/**
 * The top of every content page: eyebrow, title, lead, and one photograph of a
 * real room.
 *
 * The photograph sits BELOW the text rather than behind it. The hero on the home
 * page puts text over video and needs the 0.65 scrim to stay legible; here there
 * is no reason to take that risk on seven different photographs whose brightness
 * we do not control. Text on paper, photograph underneath, nothing to measure.
 */
export function PageHero({
  eyebrow,
  heading,
  lead,
  image,
}: {
  eyebrow: string;
  heading: string;
  lead: string;
  image?: PageImage;
}) {
  return (
    <section className="mx-auto w-full max-w-[var(--container)] px-6 pb-[var(--space-2xl)] pt-[var(--space-xl)] sm:px-8">
      <p
        className="text-xs font-medium uppercase text-brand-text"
        style={{ letterSpacing: "var(--tracking-label)" }}
      >
        {eyebrow}
      </p>
      <h1
        className="mt-4 max-w-[16ch] text-[clamp(2.25rem,6vw,4.5rem)] font-semibold text-ink"
        style={{
          lineHeight: "var(--leading-display)",
          letterSpacing: "var(--tracking-display)",
        }}
      >
        {heading}
      </h1>
      <p className="mt-7 max-w-[var(--measure)] text-lg text-ink-70 sm:text-xl">
        {lead}
      </p>

      {image ? (
        <div className="mt-[var(--space-2xl)] overflow-hidden rounded-[var(--radius-lg)] bg-ink-08">
          <Image
            src={image.src}
            alt={image.alt}
            width={image.width}
            height={image.height}
            priority
            sizes="(max-width: 1248px) 100vw, 1248px"
            className="h-auto w-full object-cover"
          />
        </div>
      ) : null}
    </section>
  );
}
