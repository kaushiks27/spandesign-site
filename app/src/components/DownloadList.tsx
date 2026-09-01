import type { DownloadGroup, DownloadItem } from "@/lib/content";

/**
 * The downloads page.
 *
 * Two decisions worth keeping:
 *
 * 1. **File size and format are printed next to every link.** Someone on a phone
 *    deciding whether to open a 3.9 MB PDF deserves to know it is 3.9 MB. The
 *    number comes from the file on disk via `content/downloads.json`, so it can
 *    never drift from the file actually served.
 * 2. **The film is an ordinary external link, not an embed.** An embedded
 *    YouTube player sets cookies before the visitor has consented to anything,
 *    which locked default L13 forbids. `rel="noreferrer"` keeps the referrer off
 *    Google's request too.
 */
export function DownloadList({
  groups,
  groupLabels,
  locale,
  externalLabel,
}: {
  groups: Array<{ group: DownloadGroup; items: DownloadItem[] }>;
  groupLabels: Record<DownloadGroup, string>;
  locale: "nl" | "en";
  externalLabel: string;
}) {
  return (
    <div className="mx-auto w-full max-w-[var(--container)] px-6 pb-[var(--space-2xl)] sm:px-8">
      {groups.map(({ group, items }) => (
        <section key={group} className="mt-[var(--space-2xl)] first:mt-0">
          <h2
            className="text-[clamp(1.25rem,2.5vw,1.75rem)] font-semibold text-ink"
            style={{ letterSpacing: "var(--tracking-title)" }}
          >
            {groupLabels[group]}
          </h2>

          {/* Separated cards for the same reason as RelatedLinks: three of the
              four groups hold an odd number of files, so a painted-gap grid left
              a grey half-row under each of them. */}
          <ul className="mt-6 grid list-none grid-cols-1 gap-4 p-0 sm:grid-cols-2">
            {items.map((item) => {
              const title = locale === "nl" ? item.title_nl : item.title_en;
              const external = item.kind === "link";
              return (
                <li key={item.id} className="h-full">
                  <a
                    href={item.href}
                    {...(external
                      ? { target: "_blank", rel: "noreferrer" }
                      : { download: "" })}
                    className="flex h-full items-baseline justify-between gap-4 rounded-[var(--radius-lg)] border border-ink-15 bg-paper p-6 transition-colors duration-[var(--dur-fast)] hover:border-ink-50"
                  >
                    <span className="text-base font-medium text-brand-text">
                      {title}
                      {external ? (
                        <span className="sr-only"> ({externalLabel})</span>
                      ) : null}
                    </span>
                    <span
                      data-numeric
                      className="shrink-0 text-sm text-ink-50"
                      aria-hidden={external ? "true" : undefined}
                    >
                      {external ? "↗" : `${item.format} · ${item.kb} KB`}
                    </span>
                  </a>
                </li>
              );
            })}
          </ul>
        </section>
      ))}
    </div>
  );
}
