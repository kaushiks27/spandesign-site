import Image from "next/image";
import { useTranslations } from "next-intl";
import { Link } from "@/i18n/navigation";
import type { AppPathname } from "@/i18n/routing";
import { LanguageToggle } from "@/components/LanguageToggle";
import { BRANCHES, PRODUCTS } from "@/lib/content";

/**
 * Sticky translucent header (apple-design §12: chrome is a floating material
 * with content scrolling under it, not an opaque strip that eats a fixed band).
 *
 * `data-translucent` is the hook globals.css uses to make this solid under
 * prefers-reduced-transparency and prefers-contrast: more.
 *
 * S-2 turned this from four same-page anchors into real navigation over thirteen
 * pages, and there was no mobile nav at all before: below `md` the site had no
 * way to reach any page but the home page.
 *
 * Both menus are native `<details>` disclosures. No JavaScript ships for the
 * navigation, they are keyboard operable and correctly announced for free, and
 * they cannot break the way a hover-only dropdown breaks on a touch screen.
 */
export function SiteHeader() {
  const t = useTranslations("nav");
  const tp = useTranslations("products");
  const tb = useTranslations("branches");

  const productLinks = PRODUCTS.map((p) => ({
    href: `/product/${p}` as AppPathname,
    label: tp(`${p}.name`),
  }));
  const branchLinks = BRANCHES.map((b) => ({
    href: `/branch/${b}` as AppPathname,
    label: tb(`${b}.name`),
  }));
  const pageLinks: Array<{ href: AppPathname; label: string }> = [
    { href: "/references", label: t("references") },
    { href: "/about", label: t("about") },
    { href: "/faq", label: t("faq") },
    { href: "/downloads", label: t("downloads") },
    { href: "/contact", label: t("contact") },
  ];

  return (
    <header
      data-translucent
      className="sticky top-0 z-50 w-full border-b border-ink-15/70 bg-[rgb(255_255_255/0.72)] backdrop-blur-xl backdrop-saturate-150"
    >
      <div className="mx-auto flex w-full max-w-[var(--container)] items-center justify-between gap-4 px-6 py-4 sm:px-8">
        <Link href="/" aria-label={t("home")} className="flex shrink-0 items-center">
          <Image
            src="/brand/spandesign-logo.png"
            alt="SPANdesign"
            width={178}
            height={64}
            priority
            className="h-7 w-auto sm:h-8"
          />
        </Link>

        <nav aria-label={t("primary")} className="hidden md:block">
          <ul className="flex list-none items-center gap-7 p-0">
            <li>
              <DisclosureMenu label={t("products")} links={productLinks} />
            </li>
            <li>
              <DisclosureMenu label={t("branches")} links={branchLinks} />
            </li>
            <li>
              <Link href="/references" className="text-sm text-ink-70 transition-colors duration-[var(--dur-fast)] hover:text-ink">
                {t("references")}
              </Link>
            </li>
            <li>
              <Link href="/about" className="text-sm text-ink-70 transition-colors duration-[var(--dur-fast)] hover:text-ink">
                {t("about")}
              </Link>
            </li>
            <li>
              <Link href="/faq" className="text-sm text-ink-70 transition-colors duration-[var(--dur-fast)] hover:text-ink">
                {t("faq")}
              </Link>
            </li>
            <li>
              <Link href="/contact" className="text-sm text-ink-70 transition-colors duration-[var(--dur-fast)] hover:text-ink">
                {t("contact")}
              </Link>
            </li>
          </ul>
        </nav>

        <div className="flex items-center gap-2">
          <LanguageToggle />

          {/* Mobile menu. Before S-2 there was none, so a phone could reach
              nothing but the home page. */}
          <details className="relative md:hidden">
            <summary
              className="flex cursor-pointer items-center gap-2 rounded-full border border-ink-15 px-4 py-1.5 text-sm font-medium text-ink"
              aria-label={t("menu")}
            >
              {t("menu")}
            </summary>
            <div className="absolute right-0 top-[calc(100%+0.75rem)] z-50 max-h-[70vh] w-[min(20rem,calc(100vw-3rem))] overflow-y-auto rounded-[var(--radius-lg)] border border-ink-15 bg-paper p-2 shadow-lg">
              <MenuGroup label={t("products")} links={productLinks} />
              <MenuGroup label={t("branches")} links={branchLinks} />
              <MenuGroup label={t("more")} links={pageLinks} />
            </div>
          </details>
        </div>
      </div>
    </header>
  );
}

function DisclosureMenu({
  label,
  links,
}: {
  label: string;
  links: Array<{ href: AppPathname; label: string }>;
}) {
  return (
    <details className="group relative">
      <summary className="flex cursor-pointer items-center gap-1.5 text-sm text-ink-70 transition-colors duration-[var(--dur-fast)] hover:text-ink">
        {label}
        <span
          aria-hidden="true"
          className="transition-transform duration-[var(--dur-fast)] ease-[var(--ease-out)] group-open:rotate-180 motion-reduce:transition-none"
        >
          <svg width="10" height="6" viewBox="0 0 10 6" fill="none">
            <path d="M1 1l4 4 4-4" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" />
          </svg>
        </span>
      </summary>
      <ul className="absolute left-0 top-[calc(100%+0.75rem)] z-50 grid w-64 list-none gap-0.5 rounded-[var(--radius-lg)] border border-ink-15 bg-paper p-2 shadow-lg">
        {links.map((link) => (
          <li key={link.href}>
            <Link
              href={link.href}
              className="block rounded-[var(--radius-sm)] px-3 py-2 text-sm text-ink-70 transition-colors duration-[var(--dur-fast)] hover:bg-paper-off hover:text-ink"
            >
              {link.label}
            </Link>
          </li>
        ))}
      </ul>
    </details>
  );
}

function MenuGroup({
  label,
  links,
}: {
  label: string;
  links: Array<{ href: AppPathname; label: string }>;
}) {
  return (
    <div className="border-b border-ink-15 py-2 last:border-b-0">
      <p
        className="px-3 py-1 text-xs font-medium uppercase text-ink-50"
        style={{ letterSpacing: "var(--tracking-label)" }}
      >
        {label}
      </p>
      <ul className="grid list-none gap-0.5 p-0">
        {links.map((link) => (
          <li key={link.href}>
            <Link
              href={link.href}
              className="block rounded-[var(--radius-sm)] px-3 py-2 text-sm text-ink-70 transition-colors duration-[var(--dur-fast)] hover:bg-paper-off hover:text-ink"
            >
              {link.label}
            </Link>
          </li>
        ))}
      </ul>
    </div>
  );
}
