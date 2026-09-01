# Checkpoint — spandesign-site (rolling)

> Supersedes `workspace_setup_in_progress.md`, which covered B-0 only.

## 01-09-2026 — S-0 bootstrap ✅

**Built.** `app/` scaffolded: Next.js 16.3.3, React 19.2.8, TypeScript 5.9.3, Tailwind 4.3.3, `next-intl` 4.14.1. Dutch at `/`, English at `/en`, header toggle that keeps the current page. `<html lang>` derived from the route. All copy in `messages/*.json`; language endonyms in the routing config so no one "translates" them. Deployed to Fly `ams`, org `aura-442`, at https://spandesign-site.fly.dev. `spandesign-site-db` (unmanaged Postgres, `ams`) created and attached, `DATABASE_URL` a deployed secret, table-less until S-4. `git init` → private repo `kaushiks27/spandesign-site`, `main` at `20514c8`, 774 files, no `data/`, no `.env`.

**Gate 2 installs**, each verified by running it: 10 emilkowalski skills into `.claude/skills/` (copied from `26_ Xyvorine_Engine`, no network); `flyctl` v0.4.96 → `~/.fly/bin`, added to `~/.zshrc`, already authed; open-design 0.21.1 from the DMG (sha256 matched), shim at `~/.local/bin/opendesign`, MCP in `.mcp.json`.

**Green checks:** `pnpm lint`, `pnpm exec tsc --noEmit`, `pnpm build` all exit 0 on a clean `.next`. Live re-verified after the final deploy: `/` 200 `lang="nl"` Dutch, `/en` 200 `lang="en"` English, toggle hrefs `/` and `/en`, no browser-language redirect in either direction, http → https 301.

**Found and fixed.** `next-intl`'s `<Link locale=…>` forces a locale prefix, which rendered Dutch as `/nl` and would have published a duplicate URL for every page — invisible in a browser because it 307s. Rewrote the toggle on `getPathname`. Also: Next 16 renamed `middleware.ts` → `proxy.ts`; pnpm 11 renamed `onlyBuiltDependencies` → `allowBuilds`; deleted `create-next-app`'s `CLAUDE.md`/`AGENTS.md` as a second instruction source. Lessons L8–L12.

**Found, open.** Known issue #6: the bundle README's open-design install line does not install anything (three separate errors in one command). Known issue #7: the Postgres superuser password was printed into the transcript by `flyctl postgres create`; rotated the same session (`ALTER ROLE` confirmed), old value deleted, blast radius limited by the DB having no public IP and the app using a separate user.

**Resolved.** Issues #1 (private repo settles `context/`), #2 (installs), #3 (`<html lang>`, for the new site), #4 (`od` collision, sidestepped by naming the shim `opendesign`).

**Next step.** S-1: design system + home page. Step 0 intent-lock first, then Gate 3 (`apple-design` + open-design, 3 variants, one chosen), tokens from the logo, then the home page. `page.tsx` is a placeholder written to be thrown away.

## 01-09-2026 — S-1 design system + home page 🟡 (awaiting verify)

**Gate 3 first: open-design was repaired, not worked around.** Kaushik chose repair over the in-repo fallback. It had never run: its native modules are built for Electron's ABI (145) and the S-0 shim invoked system node (ABI 137), and the installer leaves every native module plus all ten `@open-design/*` packages in `node_modules/.ignored/` where bare-specifier resolution cannot see them. Fixed with `ELECTRON_RUN_AS_NODE=1` against the app's own binary plus symlinks out of `.ignored/`; `~/.local/bin/opendesign` rewritten and commented. Proven by the daemon listening on 7456, `opendesign tools directions --json` returning data, and the MCP `list_projects` call succeeding. Known issue #8, lesson L14. 0.21.1 is the latest release, so "reinstall it" was never the fix.

**Three home variants generated through open-design**, project `spandesign-home-s1`: editorial-quiet, architectural-grid, immersive. Kaushik chose **C, immersive**. Variant B had printed an unconfirmed "20.000 tot 250.000 euro" price block, which principle 6 forbids; it is not in the build. Kaushik also caught a label-over-CTA collision in C's branch tiles, which the React rebuild makes structurally impossible (normal flow, `mt-auto`, nothing absolutely positioned but the photo).

**Colour is measured, not chosen.** The logo is flat two-colour across 149,426 opaque pixels: `#1D1D1B` (87.3%) and `#0085CA` (12.7%). The logo blue is 4.03:1 on white and cannot carry body text, so the palette splits into `--brand` (large text and non-text) and `--brand-text` `#0072AD` (5.24:1). The scrim is 0.65 rather than the obvious 0.55 because the worst case behind hero text is a blown-out white ceiling, where 0.55 measures 3.79:1 and fails.

**Built.** `globals.css` token layer; `directives/design_system.md`; `lib/content.ts`; `lib/hero.ts` (checks the video on disk at build time, so dropping `hero.webm`/`hero.mp4` in ships it with no code change); components `SiteHeader`, `Hero`, `PromiseLine`, `QuizEntry`, `ProductTiles`, `BranchTiles`, `ProofStrip`, `ContactBlock`; full NL and EN copy. `content/proof.json` (15 buildings) and `content/branch-images.json` are generated from the scraped pages, so every name, city and photo carries its source url. Hero poster and six branch photos cut from real project assets.

**Green checks.** `pnpm verify` (lint + tsc + build) exits 0, both locales prerendered. Measured contrast sweep: **0 failures** on `/` and `/en` at 375 and 1280. Hero text over the photograph measured from rendered pixels at 7.13 to 9.35:1. No horizontal overflow (`scrollWidth == clientWidth == 375`). All eight images decode. `lang` correct per route, hreflang emitted, toggle hrefs are `/` and `/en` with no `/nl` regression. All three accessibility preferences verified live.

**Found and fixed in my own work.** I broke my own two-blue rule (`text-brand` on 14px numerals, exactly 4.03:1) and put em dashes in both meta titles, which are a hard ban. Both caught by measurement, not by reading. Lessons L15, L16.

**Not done / honest gaps.** No hero video exists, so the `[data-hero-video]` reduced-motion rule is written but untested against a real video. Product and branch tiles have no destination pages until S-2, so their links are not yet anchors to real routes. Lighthouse ≥90 not yet run. Not committed: Step 5 waits on Kaushik's verify.

**Next step.** Kaushik verifies at 375 and 1280 in both languages. Then commit, flip S-1 to ✅, and pull S-2.

## 01-09-2026 — S-2 content pages ✅ (verified by Kaushik, commit `d937b61`)

**Built.** 13 pages in both languages, 30 published URLs, all prerendered. Four product pages and six branch pages each come from one route keyed by `PRODUCTS` / `BRANCHES`; about, FAQ, downloads and contact are single routes. Eight new shared components (`PageHero`, `Breadcrumbs`, `ProseSection`, `SpecList`, `ProjectList`, `FaqList`, `DownloadList`, `RelatedLinks`) plus a real `SiteFooter`. `FaqList` is native `<details>`, so the FAQ and both navigation menus ship zero JavaScript.

**The URL decision, and why it is the most valuable thing in this slice.** Every Dutch slug is byte-identical to the WordPress URL it replaces. Those pages carry the site's entire Google history, and an identical URL needs no 301 at all, so nothing is lost in a redirect hop. English gets translated slugs so an English search has something to match. `next-intl` cannot localize a dynamic parameter's *value*, so `/branches/[branch]` would have published `/en/sectors/zwembad`; each page therefore has a literal `pathnames` entry and the internal routes are `/product/x` and `/branch/x`. Verified against the installed types, not from memory.

**Data.** `content/projects.json` tags all 36 scraped projects by branch and product. Each tag names the source field it was read from and quotes it, and `build_projects.py` asserts that the quote is still present in that field, so a tag whose evidence disappears fails the build instead of shipping. **Ten projects carry `branch: null`** because the source is a private house, a shop, a showroom, an ice rink, or a page with nothing but a title and photographs. That is an answer, not a gap. `proof.json` was deleted rather than kept as a second copy of the same projects.

**Copy.** Dutch written from `site_text/*.md`, `humanizer` pass, then English. That pass earned its place twice: it caught **a fabricated claim** ("in de vakantie erin, na de vakantie in gebruik", an installation time no source states, removed under L5) and a rule-of-three lead repeated on all ten product and branch pages with eight of ten opening on the same word. Lesson L19.

**Three defects found in my own work.** The header cluster measured `right: 375.72` in a 375px viewport, so every page scrolled a pixel sideways on a phone; the language toggle now shows `NL`/`EN` below `sm` with the full endonym as the accessible name. **My own overflow probe hid that** behind a `+1` tolerance while its summary claimed equality (L17). And a `gap-px` grid over an `ink-15` ground painted unfilled last-row cells as dead grey blocks in three components, which every numeric probe passed and one screenshot caught (L18, now a rule in `design_system.md` §5).

**Green checks, measured on the shipped code.** `pnpm verify` exit 0, 33 pages prerendered. 30 urls × 375 and 1280 × both languages: **0 contrast failures** over every text node, `scrollWidth == clientWidth` everywhere measured strictly with no pixel tolerance, every `<img>` complete with a non-zero `naturalWidth` after scrolling to trigger lazy load. 624 copy strings with 0 em dashes and 0 banned words. `lang` correct per route, hreflang cross-linking the translated slugs both ways, toggle `href`s read out of the served HTML with no `/nl` regression (L11).

**Waiting on Michael.** `copy_signoff_s2.md` + part 2 (every Dutch line, generated from `nl.json`, ending in 5 questions including whether he wants a founding year, a price or a lead time, none of which any source supports) and `project_tags_for_michael.csv` (36 projects, 16 rows need him).

**Not done / honest gaps.** Still no hero video. Lighthouse ≥90 still not run, now two slices old. **Nothing has been deployed to Fly since S-0**, so the live URL still serves the hello page. The project tables name buildings but link nowhere, because detail pages are S-3.

**Next step.** S-3: the references grid at `/referenties` with URL-addressable branch × product filters, project detail pages, related projects. The tagging S-3 was scoped to do is already done and verified, so S-3 inherits `projects.json` and builds on it.
