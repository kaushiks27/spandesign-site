# Design System — spandesign-site

> Authored at S-1, 01-09-2026. The tokens themselves live in
> [`app/src/app/globals.css`](../app/src/app/globals.css); that file is the code
> source of truth. This page explains **where each value came from**, so a later
> session can tell a measured value from a chosen one and never "tidy" a
> load-bearing number away.
>
> Reference: apple.com product pages, via the `apple-design` skill (Gate 3, locked
> default L7). Anti-references: today's spandesign.nl, and consumer competitors
> like Plameco.

## 1. Colour is measured, not chosen

The brief says colour comes from the SPANdesign logo. It does, literally.

`directives/01092026_spandesign_site/assets/2019/10/Span-Design-Logo-RGB-v2.png`
is 1750×628 with 149,426 opaque pixels. Quantising every one of them returns
**exactly two colours**:

| Colour | Share of opaque pixels | HSL |
|---|---|---|
| `#1D1D1B` | 87.3% (130,427 px) | H 60, S 3.6%, L 11.0% |
| `#0085CA` | 12.7% (18,999 px) | H 200.5, S 100%, L 39.6% |

There is no third colour in the logo. Everything in the palette is either one of
these two or a tint/shade derived from them. No hue was invented.

> The older `2019/07/logo-zwartkopie-1.png` is a 300 px scaled copy whose blues
> are anti-aliasing artefacts averaging around `#00A9F2`. It is **not** a second
> brand blue. Use the RGB v2 file; it is the flat-colour master.

### The two-blue rule

`#0085CA` measures **4.03:1 on white**. WCAG AA needs 4.5:1 for body text, so the
logo blue **cannot legally carry body-size text**, and CLAUDE.md operating
principle 5 makes 4.5:1 non-negotiable. Rather than recolour the client's brand,
the palette splits the blue by job:

| Token | Hex | On white | Allowed use |
|---|---|---|---|
| `--brand` | `#0085CA` | 4.03:1 | Display text **24px+ only**, borders, icons, fills, focus rings, the logo mark. Never body text. |
| `--brand-text` | `#0072AD` | 5.24:1 | Body-size links and any text under 24px. |
| `--brand-deep` | `#005785` | 7.77:1 | Link hover/active. |
| `--brand-wash` | `#EEF7FC` | 1.09:1 | Non-text tint ground only. |

`--brand-text` and `--brand-deep` are the same hue and saturation as the logo blue
(H 200.5, S 100%) with only lightness reduced, so they read as the brand colour
rather than as a different blue.

Collapsing these back into one token reintroduces the accessibility failure. That
is why there are two.

### Ink ramp

| Token | Hex | On white | Use |
|---|---|---|---|
| `--ink` | `#1D1D1B` | 16.88:1 | Body text, headings |
| `--ink-70` | `#55554F` | 7.50:1 | Secondary text |
| `--ink-50` | `#74746D` | 4.71:1 | Muted text (still passes AA) |
| `--ink-15` | `#D6D6D3` | 1.46:1 | Hairlines and rules. **Never text.** |
| `--ink-08` | `#E9E9E7` | 1.22:1 | Section tints. **Never text.** |

Every ratio above was computed, not estimated. Two of them were wrong in the first
draft of this file (7.62 and 4.85) and were corrected against the arithmetic.

### The scrim, and why it is 0.65

Text over photography sits on `--scrim`, `rgb(29 29 27 / 0.65)`.

The obvious value is 0.55, and it is wrong here. SPANdesign photographs **white
ceilings**, so the worst case behind hero text is a near-blown-out highlight, not
a mid-grey:

| Scrim alpha | White text over a white ceiling | over a mid tone |
|---|---|---|
| 0.55 | **3.79:1 — fails** | 8.33:1 |
| 0.65 | 5.26:1 | 9.90:1 |

0.65 passes against the brightest pixel the photography can produce. No text ever
sits on a bare image.

### Committed light

The `prefers-color-scheme: dark` block that `create-next-app` scaffolded was
**removed deliberately**. The palette is derived from a two-colour print logo and
the photography is of white rooms; an auto-inverted version of that is a different
design, and nobody has approved it. If a dark theme is ever wanted it is its own
slice with its own contrast table, not a media query.

## 2. Type

One grotesk for headings and UI, loaded through `next/font` so there is no layout
shift and no third-party font request.

Tracking is **size-specific** (`apple-design` §15). A single global
`letter-spacing` is wrong at one end of the scale or the other: large text reads
too loose, small text too tight.

| Token | Value | Applies to |
|---|---|---|
| `--tracking-display` | `-0.022em` | Hero and section display sizes |
| `--tracking-title` | `-0.014em` | Headings |
| `--tracking-body` | `0em` | Body copy |
| `--tracking-label` | `0.08em` | Letterspaced eyebrow labels |

Leading moves inversely to size: `--leading-display` 1.04, `--leading-title` 1.16,
`--leading-body` 1.6.

Numerals are `tabular-nums lining-nums` on `.tabular`, `<time>` and
`[data-numeric]`, so counts, dimensions and the phone number do not jitter between
values.

Spacing is **rem-based**, never fixed px, so the layout scales with the reader's
own text-size setting instead of breaking against it.

## 3. Motion

Per `animate` + `emil-design-eng`, and `apple-design` §4.

- Springs, critically damped (`damping 1.0`, response `0.3–0.4`) by default.
- Bounce (`damping ~0.8`) **only** after a gesture that carried momentum. Overshoot
  on something that merely faded in is wrong.
- Feedback fires on **pointer-down**, not on release (`--dur-press` 100ms).
- Animate `transform` and `opacity` only.
- Anything draggable animates from its live on-screen value so it can be grabbed
  and reversed mid-flight.

CSS curves for non-gesture motion: `--ease-out` `cubic-bezier(0.22, 1, 0.36, 1)`,
`--ease-in-out` `cubic-bezier(0.65, 0, 0.35, 1)`. Durations `--dur-fast` 180ms,
`--dur-base` 320ms, `--dur-slow` 520ms.

## 4. Accessibility signals

All three user preferences are honoured, not just the famous one:

- **`prefers-reduced-motion`** — transitions collapse, and the hero **video is
  removed entirely** (`[data-hero-video] { display: none }`) so the poster shows and
  no motion is rendered at all. This is locked default L6.
- **`prefers-reduced-transparency`** — `[data-translucent]` surfaces go solid and
  drop their blur.
- **`prefers-contrast: more`** — the ink ramp collapses toward `--ink`, links move
  to `--brand-deep`, and translucent surfaces gain a solid border.

One focus style sitewide: a 2px `--brand` outline at 2px offset. `--brand` is legal
here because a focus ring is a non-text element needing 3:1, and it measures 4.03:1.

## 5. Layout

`--container` 78rem, `--measure` 68ch for body copy. Vertical rhythm between major
sections is `--space-4xl` (9rem). Grids and tables scroll inside their own
`overflow-x: auto` container so the page body never scrolls sideways. Built
mobile-first from 375px; checked at 375 / 768 / 1280.

### Never draw hairlines by letting the container show through

A grid with `gap-px` over a darker background looks like a flush hairline table
and is the wrong construction. Any cell the last row does not fill is painted in
the container colour, so a five-item list in a three-column grid renders a solid
grey rectangle where the sixth card would be. S-2 shipped that in three
components before a screenshot caught it (lesson L18).

Separated cards with a real `gap` and a border each. An incomplete row then has
no cell to leave empty, at any item count and any breakpoint. `BranchTiles` was
already built this way; match it.

## 6. Rules for anyone extending this

1. **No hardcoded hex in a component.** Add a token here first.
2. **Do not merge the two blues.** See §1.
3. **State a contrast ratio only after computing it.** Two were wrong in this
   file's first draft.
4. **Never recolour the logo.** It is the source the palette was measured from.
5. Extend the ramp rather than forking it; a new one-off grey is a bug.
6. **No painted-gap grids.** See §5. Separated bordered cards, always.
7. **Look at the rendered page before handing over.** The measured sweeps in
   `directives/checkpoints/s2_tools/` catch contrast, overflow and broken images.
   They cannot see an empty cell, a collision or a wrong gap.
