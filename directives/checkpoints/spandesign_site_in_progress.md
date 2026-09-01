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
