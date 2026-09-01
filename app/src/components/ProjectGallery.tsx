import Image from "next/image";
import type { ProjectPhoto } from "@/lib/content";

/**
 * The remaining photographs of a project, in the order the old page showed
 * them. Each keeps its own aspect ratio (width/height from the file), so a
 * portrait shot is not cropped into a landscape box. Two columns from `sm`;
 * separated cards with a real gap, never a painted-gap grid (L18).
 */
export function ProjectGallery({
  heading,
  photos,
  alt,
}: {
  heading: string;
  photos: ProjectPhoto[];
  /** Builds the alt text for photo number n (1-based, on the page). */
  alt: (n: number) => string;
}) {
  if (photos.length === 0) return null;
  return (
    <section className="mx-auto w-full max-w-[var(--container)] px-6 py-[var(--space-3xl)] sm:px-8">
      <h2
        className="text-[clamp(1.25rem,2.5vw,1.75rem)] font-semibold text-ink"
        style={{ letterSpacing: "var(--tracking-title)" }}
      >
        {heading}
      </h2>
      {/* `items-start`: rows hold photographs of different ratios, and a stretched
          cell would paint its background below the shorter one (L18). */}
      <ul className="mt-8 grid list-none grid-cols-1 items-start gap-5 p-0 sm:grid-cols-2">
        {photos.map((photo) => (
          <li key={photo.file} className="overflow-hidden rounded-[var(--radius-lg)] bg-ink-08">
            <Image
              src={photo.file}
              alt={alt(photo.order_on_page)}
              width={photo.width}
              height={photo.height}
              sizes="(max-width: 640px) 100vw, 50vw"
              className="h-auto w-full"
            />
          </li>
        ))}
      </ul>
    </section>
  );
}
