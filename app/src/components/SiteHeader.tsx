import Image from "next/image";
import { useTranslations } from "next-intl";
import { Link } from "@/i18n/navigation";
import { LanguageToggle } from "@/components/LanguageToggle";

/**
 * Sticky translucent header (apple-design §12: chrome is a floating material
 * with content scrolling under it, not an opaque strip that eats a fixed band).
 *
 * `data-translucent` is the hook globals.css uses to make this solid under
 * prefers-reduced-transparency and prefers-contrast: more.
 */
export function SiteHeader() {
  const t = useTranslations("nav");

  const items = [
    { href: "#products", label: t("products") },
    { href: "#branches", label: t("branches") },
    { href: "#references", label: t("references") },
    { href: "#contact", label: t("contact") },
  ];

  return (
    <header
      data-translucent
      className="sticky top-0 z-50 w-full border-b border-ink-15/70 bg-[rgb(255_255_255/0.72)] backdrop-blur-xl backdrop-saturate-150"
    >
      <div className="mx-auto flex w-full max-w-[var(--container)] items-center justify-between gap-6 px-6 py-4 sm:px-8">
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

        <nav aria-label={t("products")} className="hidden md:block">
          <ul className="flex list-none items-center gap-8 p-0">
            {items.map((item) => (
              <li key={item.href}>
                <a
                  href={item.href}
                  className="text-sm text-ink-70 transition-colors duration-[var(--dur-fast)] hover:text-ink"
                >
                  {item.label}
                </a>
              </li>
            ))}
          </ul>
        </nav>

        <LanguageToggle />
      </div>
    </header>
  );
}
