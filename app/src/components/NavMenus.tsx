"use client";

import { useCallback, useEffect, useId, useRef, useState } from "react";
import { Link } from "@/i18n/navigation";
import type { AppPathname } from "@/i18n/routing";

export type NavMenuLink = { href: AppPathname; label: string };
export type NavMenuSpec = { key: string; label: string; links: NavMenuLink[] };

/**
 * The desktop navigation menus (Products, Sectors).
 *
 * These were two independent native `<details>` elements until S-5. That shipped
 * no JavaScript, which was the point, but it also meant the browser had no
 * reason to close one when the other opened: clicking Products and then Sectors
 * left BOTH panels on screen, overlapping each other. A disclosure is allowed to
 * behave that way. A navigation bar is not.
 *
 * So the two menus now share one piece of state and one component. apple-design
 * §16.4 (familiarity: things that look the same behave the same) and §6
 * (simplicity: the most important thing is the most obvious) both land in the
 * same place here, which is the behaviour apple.com itself has:
 *
 *   - at most one panel is open, ever;
 *   - once a panel IS open, sliding the mouse onto the other trigger swaps to it
 *     immediately, with no click, because the bar is now in "menu mode"
 *     (`onPointerEnter`, mouse only, so a touch screen never fires it);
 *   - Escape closes and hands focus back to the trigger that opened it;
 *   - a press or a focus anywhere outside the menus closes them.
 *
 * What was kept from the `<details>` version: the links stay in the served HTML
 * whether the menu is open or shut, so a crawler still reads all ten navigation
 * targets on every page (that matters for S-5's internal-linking work, and it is
 * why the panel is hidden with `inert` and opacity rather than unmounted).
 *
 * The pattern is a disclosure, not an ARIA menu: a `<button aria-expanded>` that
 * reveals a list of ordinary links. That is the W3C disclosure-navigation
 * pattern, and it is what a list of links actually is. `role="menu"` would
 * promise arrow-key semantics that a set of page links should not have.
 */
export function NavMenus({ menus }: { menus: NavMenuSpec[] }) {
  const [openKey, setOpenKey] = useState<string | null>(null);
  /**
   * Set when a menu is opened from the keyboard, so focus can land on the first
   * link. A ref, not state: nothing renders differently because of it, and as
   * state it would mean a setState inside an effect and a second render for a
   * value nobody draws.
   */
  const focusFirstLink = useRef(false);
  const triggers = useRef(new Map<string, HTMLButtonElement>());
  const panels = useRef(new Map<string, HTMLDivElement>());
  const baseId = useId();

  const closeAndRestoreFocus = useCallback((key: string) => {
    setOpenKey(null);
    triggers.current.get(key)?.focus();
  }, []);

  // Only listen while something is open. Registering three document handlers for
  // a header that is shut on most page views would be three handlers doing
  // nothing on every scroll and every keystroke on the page.
  useEffect(() => {
    if (!openKey) return;

    const isInsideMenus = (target: EventTarget | null) =>
      target instanceof Element && target.closest("[data-nav-menu]") !== null;

    const onPointerDown = (event: PointerEvent) => {
      if (!isInsideMenus(event.target)) setOpenKey(null);
    };
    const onFocusIn = (event: FocusEvent) => {
      if (!isInsideMenus(event.target)) setOpenKey(null);
    };
    const onKeyDown = (event: KeyboardEvent) => {
      if (event.key === "Escape") closeAndRestoreFocus(openKey);
    };

    document.addEventListener("pointerdown", onPointerDown);
    document.addEventListener("focusin", onFocusIn);
    document.addEventListener("keydown", onKeyDown);
    return () => {
      document.removeEventListener("pointerdown", onPointerDown);
      document.removeEventListener("focusin", onFocusIn);
      document.removeEventListener("keydown", onKeyDown);
    };
  }, [openKey, closeAndRestoreFocus]);

  // Arrow-down on a trigger opens the menu AND moves into it. The focus has to
  // wait for the panel to stop being `inert`, so it happens here rather than in
  // the key handler.
  useEffect(() => {
    if (!openKey || !focusFirstLink.current) return;
    focusFirstLink.current = false;
    panels.current.get(openKey)?.querySelector("a")?.focus();
  }, [openKey]);

  return (
    <>
      {menus.map((menu) => {
        const isOpen = openKey === menu.key;
        const panelId = `${baseId}-${menu.key}`;

        return (
          <li key={menu.key} data-nav-menu className="relative">
            <button
              type="button"
              ref={(node) => {
                if (node) triggers.current.set(menu.key, node);
                else triggers.current.delete(menu.key);
              }}
              aria-expanded={isOpen}
              aria-controls={panelId}
              onClick={() => setOpenKey(isOpen ? null : menu.key)}
              onPointerEnter={(event) => {
                // Swap only when a menu is already open, and only for a real
                // mouse. Opening on hover from a closed bar would ambush anyone
                // whose pointer crosses the header on the way somewhere else.
                if (event.pointerType !== "mouse") return;
                setOpenKey((current) => (current === null ? current : menu.key));
              }}
              onKeyDown={(event) => {
                if (event.key !== "ArrowDown") return;
                event.preventDefault();
                focusFirstLink.current = true;
                setOpenKey(menu.key);
              }}
              className="press flex cursor-pointer items-center gap-1.5 text-sm text-ink-70 transition-colors duration-[var(--dur-fast)] hover:text-ink aria-expanded:text-ink"
            >
              {menu.label}
              <span
                aria-hidden="true"
                className="transition-transform duration-[var(--dur-fast)] ease-[var(--ease-out)] motion-reduce:transition-none"
                style={{ transform: isOpen ? "rotate(180deg)" : undefined }}
              >
                <svg width="10" height="6" viewBox="0 0 10 6" fill="none">
                  <path d="M1 1l4 4 4-4" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" />
                </svg>
              </span>
            </button>

            <div
              id={panelId}
              ref={(node) => {
                if (node) panels.current.set(menu.key, node);
                else panels.current.delete(menu.key);
              }}
              // `inert` takes the closed panel out of the tab order and hides it
              // from a screen reader, while leaving the links in the HTML for a
              // crawler. Unmounting would take them out of both.
              inert={!isOpen}
              data-open={isOpen ? "" : undefined}
              className="nav-panel absolute left-0 top-[calc(100%+0.75rem)] z-50 w-64 rounded-[var(--radius-lg)] border border-ink-15 bg-paper p-2 shadow-lg"
            >
              <ul className="grid list-none gap-0.5 p-0">
                {menu.links.map((link) => (
                  <li key={link.href}>
                    <Link
                      href={link.href}
                      onClick={() => setOpenKey(null)}
                      className="block rounded-[var(--radius-sm)] px-3 py-2 text-sm text-ink-70 transition-colors duration-[var(--dur-fast)] hover:bg-paper-off hover:text-ink"
                    >
                      {link.label}
                    </Link>
                  </li>
                ))}
              </ul>
            </div>
          </li>
        );
      })}
    </>
  );
}
