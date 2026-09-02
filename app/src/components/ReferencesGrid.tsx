"use client";

import { useLocale, useTranslations } from "next-intl";
import { useCallback, useMemo, useSyncExternalStore } from "react";
import { ProjectCard, type ProjectCardData } from "@/components/ProjectCard";
import type { Locale } from "@/i18n/routing";
import {
  filterProjects,
  filtersToSearch,
  NO_FILTERS,
  parseFilters,
  type Filters,
} from "@/lib/projects";
import { BRANCHES, PRODUCTS, type Branch, type Product } from "@/lib/taxonomy";

export type GridItem = ProjectCardData & {
  branch: Branch | null;
  products: Product[];
};

/**
 * The grid with its filters. Client component, and the only one this slice adds.
 *
 * Why the filter runs in the browser and not on the server: the page then
 * stays a static, prerendered document with all 36 cards in its HTML (what a
 * crawler and a reader without JavaScript both get), and a filter change costs
 * no request at all. The URL is kept in sync with `history.replaceState`, so
 * `/referenties?branche=zwembad&product=akoestisch` is a link someone can send,
 * exactly as the slicing plan wrote it. On such a deep link the server HTML
 * shows all 36 for one frame and the filter applies on hydration; that trade
 * was chosen over a client-only grid, which would have hidden every card from
 * the static HTML.
 *
 * The filter state is READ from the URL (`useSyncExternalStore` over
 * `location.search`) rather than held in React state, so the back button, a
 * pasted link and a click all go through the same code path.
 */

const listeners = new Set<() => void>();
function subscribe(cb: () => void) {
  listeners.add(cb);
  window.addEventListener("popstate", cb);
  return () => {
    listeners.delete(cb);
    window.removeEventListener("popstate", cb);
  };
}
const getSearch = () => window.location.search;
const getServerSearch = () => "";

export function ReferencesGrid({ items }: { items: GridItem[] }) {
  const t = useTranslations("referencesPage");
  const tb = useTranslations("branches");
  const tp = useTranslations("products");
  const locale = useLocale() as Locale;

  const search = useSyncExternalStore(subscribe, getSearch, getServerSearch);
  const filters = useMemo(() => parseFilters(search, locale), [search, locale]);

  const setFilters = useCallback(
    (next: Filters) => {
      const url = `${window.location.pathname}${filtersToSearch(next, locale)}`;
      window.history.replaceState(window.history.state, "", url);
      listeners.forEach((cb) => cb());
    },
    [locale],
  );

  const shown = useMemo(() => filterProjects(items, filters), [items, filters]);

  // Counts per option are computed against the OTHER axis's current filter,
  // so a chip tells the reader what choosing it would show, not a global total.
  const branchCount = (b: Branch | null) =>
    filterProjects(items, { branch: b, product: filters.product }).length;
  const productCount = (p: Product | null) =>
    filterProjects(items, { branch: filters.branch, product: p }).length;

  return (
    <section className="mx-auto w-full max-w-[var(--container)] px-6 pb-[var(--space-3xl)] sm:px-8">
      <div
        data-translucent
        className="-mx-6 border-y border-ink-15/70 bg-[rgb(255_255_255/0.72)] px-6 py-4 backdrop-blur-xl backdrop-saturate-150 sm:-mx-8 sm:px-8 md:sticky md:top-[calc(4rem+1px)] md:z-30"
      >
        <form
          aria-label={t("filtersLabel")}
          onSubmit={(e) => e.preventDefault()}
          className="mx-auto grid w-full max-w-[var(--container)] gap-3"
        >
          <ChipRow
            label={t("filterBranch")}
            allLabel={t("all")}
            allCount={branchCount(null)}
            allSelected={filters.branch === null}
            onAll={() => setFilters({ ...filters, branch: null })}
            options={BRANCHES.map((b) => ({
              key: b,
              label: tb(`${b}.name`),
              count: branchCount(b),
              selected: filters.branch === b,
              onSelect: () => setFilters({ ...filters, branch: filters.branch === b ? null : b }),
            }))}
          />
          <ChipRow
            label={t("filterProduct")}
            allLabel={t("all")}
            allCount={productCount(null)}
            allSelected={filters.product === null}
            onAll={() => setFilters({ ...filters, product: null })}
            options={PRODUCTS.map((p) => ({
              key: p,
              label: tp(`${p}.name`),
              count: productCount(p),
              selected: filters.product === p,
              onSelect: () =>
                setFilters({ ...filters, product: filters.product === p ? null : p }),
            }))}
          />
        </form>
      </div>

      {/* The grid used to run from the page's h1 straight into the cards' h3,
          skipping a level, because the results region had no name. P-1 caught it
          as `heading-order` and an accessibility score of 99. */}
      <h2
        className="mt-10 text-[clamp(1.5rem,3vw,2rem)] font-semibold text-ink"
        style={{ lineHeight: "var(--leading-title)", letterSpacing: "var(--tracking-title)" }}
      >
        {t("resultsHeading")}
      </h2>

      <p aria-live="polite" className="tabular mt-3 text-sm text-ink-50">
        {t("count", { shown: shown.length, total: items.length })}
      </p>

      {shown.length === 0 ? (
        <div className="mt-8 max-w-[var(--measure)]">
          <p className="text-base text-ink-70">{t("empty")}</p>
          <button
            type="button"
            onClick={() => setFilters(NO_FILTERS)}
            className="press mt-5 inline-flex rounded-full border border-ink-15 px-5 py-2 text-sm font-medium text-ink transition-colors duration-[var(--dur-fast)] hover:border-ink-50"
          >
            {t("reset")}
          </button>
        </div>
      ) : (
        <ul className="mt-6 grid list-none grid-cols-1 gap-5 p-0 sm:grid-cols-2 lg:grid-cols-3">
          {shown.map((item, index) => (
            <li
              key={item.slug}
              className={`card-enter ${index === 0 ? "sm:col-span-2 lg:col-span-3" : ""}`}
            >
              <ProjectCard item={item} feature={index === 0} eager={index === 0} />
            </li>
          ))}
        </ul>
      )}
    </section>
  );
}

function ChipRow({
  label,
  allLabel,
  allCount,
  allSelected,
  onAll,
  options,
}: {
  label: string;
  allLabel: string;
  allCount: number;
  allSelected: boolean;
  onAll: () => void;
  options: Array<{
    key: string;
    label: string;
    count: number;
    selected: boolean;
    onSelect: () => void;
  }>;
}) {
  return (
    <fieldset className="m-0 flex min-w-0 flex-wrap items-center gap-2 border-0 p-0">
      <legend className="float-left mr-2 w-16 shrink-0 text-xs font-medium uppercase text-ink-50" style={{ letterSpacing: "var(--tracking-label)" }}>
        {label}
      </legend>
      <Chip label={allLabel} count={allCount} selected={allSelected} onClick={onAll} />
      {options.map((o) => (
        <Chip key={o.key} label={o.label} count={o.count} selected={o.selected} onClick={o.onSelect} />
      ))}
    </fieldset>
  );
}

/**
 * A filter chip. `aria-pressed` carries the state for assistive tech; the
 * colour carries it for everyone else, and the count is there for both. Press
 * feedback is on pointer-down via `.press` (apple-design §1), and the colour
 * transition is 180ms so the state change is seen but never waited for.
 */
function Chip({
  label,
  count,
  selected,
  onClick,
}: {
  label: string;
  count: number;
  selected: boolean;
  onClick: () => void;
}) {
  return (
    <button
      type="button"
      aria-pressed={selected}
      onClick={onClick}
      className={`press inline-flex items-center gap-1.5 rounded-full border px-3.5 py-1.5 text-sm transition-colors duration-[var(--dur-fast)] ${
        selected
          ? "border-brand bg-brand-wash text-brand-text"
          : "border-ink-15 text-ink-70 hover:border-ink-50 hover:text-ink"
      }`}
    >
      {label}
      <span className={`tabular text-xs ${selected ? "text-brand-text" : "text-ink-50"}`}>{count}</span>
    </button>
  );
}
