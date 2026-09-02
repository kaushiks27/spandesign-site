"use client";

import { useEffect, useRef, type ReactNode } from "react";

/**
 * The sticky-pile mechanic, ported from the GetLayers Section `cards-almanac`
 * (materialized 02-09-2026, P-3b).
 *
 * WHAT IS PRESERVED, AND WHY IT IS NOT TUNED HERE. The asset's contract marks
 * `motion` and `composition` as preserve: "the per-card sticky offset and DOM
 * order ARE the mechanic... the rAF incline and the reveal-on-arrival stagger
 * are tuned against scroll; leave the constants." Every number in CONFIG below
 * is the shipped value. Anything we wanted to change lives in the skin instead
 * (globals.css), which the same contract marks mutable.
 *
 * WHY THIS COMPONENT HOLDS NO CONTENT. The six cards are server-rendered by
 * `ProofStrip` and arrive as `children`, so no project name, photograph or url
 * crosses the client boundary and the whole stack is in the HTML a crawler
 * reads. This file ships behaviour only: it finds the cards by data attribute
 * and drives them.
 *
 * WHY THE HIDDEN STATE IS ARMED FROM JS. The reveal starts from opacity 0. If
 * that were plain CSS, a failed or blocked bundle would leave six cards of
 * invisible text. `is-armed` is set here, after mount, so without JavaScript the
 * section degrades to six readable photographs that simply do not animate.
 */

const CONFIG = {
  baseVh: 5, // floor: never pin a card higher than this
  peekPx: 34, // vertical offset per card, so each earlier card peeks above the next
  revealPx: 480, // distance over which an incoming card eases from arriving to pinned
  revealAt: 0.5, // reveal a card's photograph and text once half of it is on screen
  persp: 1500, // 3D perspective (px) per card
  arriveTilt: 15, // deg an incoming card is inclined as it rises, easing flat at the pin
  buriedTilt: 3, // deg each buried card reclines per card stacked on top
  scaleStep: 0.035, // how much each buried card shrinks per card on top
  dimStep: 0.02, // how much each buried card dims per card on top
  liftPx: 4, // how much each buried card tucks up per card on top
} as const;

const clamp = (x: number, a: number, b: number) => Math.min(b, Math.max(a, x));

export function ProofStack({
  children,
  /**
   * "Kaart 1 van 6" … "Kaart 6 van 6", already formatted in the page's
   * language. Formatted on the server rather than templated here: the message
   * is ICU, and reassembling one from a raw string in the browser is how a
   * plural or a right-to-left ordering quietly comes out wrong.
   */
  announcements,
}: {
  children: ReactNode;
  announcements: string[];
}) {
  const stackRef = useRef<HTMLDivElement>(null);
  const liveRef = useRef<HTMLParagraphElement>(null);

  // Held in a ref, not a dependency. `announcements` is built with .map() in the
  // parent, so it is a new array identity every render; depending on it would
  // tear down and re-attach the scroll listener each time.
  const announceRef = useRef(announcements);
  useEffect(() => {
    announceRef.current = announcements;
  }, [announcements]);

  useEffect(() => {
    const stack = stackRef.current;
    if (!stack) return;

    const cards = Array.from(
      stack.querySelectorAll<HTMLElement>("[data-proof-card]"),
    );
    if (cards.length === 0) return;

    // The dim overlays, resolved once. CONFIG.dimStep is applied to these as an
    // opacity rather than to the card as `filter: brightness()`; the two are the
    // same multiplication, but opacity does not cost a filter pass per frame.
    const dims = cards.map((el) =>
      el.querySelector<HTMLElement>("[data-proof-dim]"),
    );

    stack.classList.add("is-armed");

    const n = cards.length;
    const shown = new Array<boolean>(n).fill(false);
    let restTops: number[] = [];
    let cardH = 400;
    let lastCur = -1;
    let queued = false;

    const motionQuery = window.matchMedia("(prefers-reduced-motion: reduce)");

    /**
     * How much of the top of the viewport the site's own sticky header owns.
     *
     * The asset centres the pile in the whole viewport, because a standalone
     * section has no chrome above it. This page does: a 65px translucent header
     * pinned at top:0. Centring against the full height put the deepest card's
     * top edge one pixel under it once `liftPx` had tucked the pile up, so the
     * earliest rooms lost their peek behind the nav. Measured, never assumed —
     * the header is 67px at 375 and 65px at 1280, and it will change again.
     */
    function chromeTop() {
      const header = document.querySelector("header");
      if (!header) return 0;
      const pos = getComputedStyle(header).position;
      if (pos !== "sticky" && pos !== "fixed") return 0;
      return Math.round(header.getBoundingClientRect().height);
    }

    function layout() {
      const vh = window.innerHeight;
      const chrome = chromeTop();
      cardH = cards[0].offsetHeight; // layout height, unaffected by the transform
      // Centre the pile in the space the header leaves, so the middle card sits
      // mid-viewport and the rest fan around it without hiding under the nav.
      const centred =
        chrome + (vh - chrome - cardH) / 2 - ((n - 1) / 2) * CONFIG.peekPx;
      const base = Math.max(centred, chrome + (CONFIG.baseVh / 100) * vh);
      restTops = cards.map((el, i) => {
        const t = Math.round(base + i * CONFIG.peekPx);
        el.style.setProperty("--proof-top", `${t}px`);
        // Set here, not in update(): it is a function of DOM order alone, so
        // rewriting it every frame was six style invalidations for no change.
        el.style.zIndex = String(10 + i);
        return t;
      });
    }

    function update() {
      queued = false;
      const reduce = motionQuery.matches;
      const vh = window.innerHeight;
      const revealLine = vh - CONFIG.revealAt * cardH;
      const hideLine = vh - 0.04 * cardH; // re-arm once it has scrolled almost fully back below

      const risen: number[] = [];
      const tops: number[] = [];
      cards.forEach((el, i) => {
        const top = el.getBoundingClientRect().top;
        tops[i] = top;
        risen[i] = clamp(
          (restTops[i] + CONFIG.revealPx - top) / CONFIG.revealPx,
          0,
          1,
        );
      });

      // buried = how many later cards are currently stacked over this one (continuous)
      let suffix = 0;
      for (let i = n - 1; i >= 0; i--) {
        const b = suffix;
        const el = cards[i];

        const dim = dims[i];
        if (reduce) {
          el.style.transform = "";
          if (dim) dim.style.opacity = "";
        } else {
          const rx = CONFIG.arriveTilt * (1 - risen[i]) - CONFIG.buriedTilt * b;
          el.style.transform =
            `perspective(${CONFIG.persp}px) translateY(${(-b * CONFIG.liftPx).toFixed(2)}px) ` +
            `rotateX(${rx.toFixed(2)}deg) scale(${(1 - CONFIG.scaleStep * b).toFixed(4)})`;
          if (dim) dim.style.opacity = (CONFIG.dimStep * b).toFixed(4);
        }

        if (!shown[i] && tops[i] <= revealLine) {
          el.classList.add("is-in");
          shown[i] = true;
        } else if (shown[i] && tops[i] >= hideLine) {
          el.classList.remove("is-in");
          shown[i] = false;
        }

        suffix += risen[i];
      }

      const cur = clamp(Math.round(risen.reduce((a, r) => a + r, 0)), 1, n);
      if (cur !== lastCur && liveRef.current) {
        lastCur = cur;
        liveRef.current.textContent = announceRef.current[cur - 1] ?? "";
      }
    }

    function onScroll() {
      if (!queued) {
        queued = true;
        requestAnimationFrame(update);
      }
    }

    function onResize() {
      layout();
      onScroll();
    }

    // A visitor can turn reduced motion on while the page is open; re-running
    // update() strips the transforms immediately rather than at the next scroll.
    function onMotionChange() {
      update();
    }

    layout();
    update();
    window.addEventListener("scroll", onScroll, { passive: true });
    window.addEventListener("resize", onResize);
    motionQuery.addEventListener("change", onMotionChange);

    return () => {
      window.removeEventListener("scroll", onScroll);
      window.removeEventListener("resize", onResize);
      motionQuery.removeEventListener("change", onMotionChange);
      stack.classList.remove("is-armed");
      cards.forEach((el, i) => {
        el.style.transform = "";
        el.style.zIndex = "";
        el.classList.remove("is-in");
        const dim = dims[i];
        if (dim) dim.style.opacity = "";
      });
    };
  }, []);

  return (
    <div ref={stackRef} className="proof-stack">
      {children}
      {/* Scroll room so the last card can rise fully and rest on top of the pile. */}
      <div className="proof-tail" aria-hidden="true" />
      <p ref={liveRef} className="sr-only" aria-live="polite" />
    </div>
  );
}
