import { existsSync } from "node:fs";
import { join } from "node:path";

/**
 * Whether the hero loop exists yet.
 *
 * Kaushik generates it in Higgsfield per
 * `directives/01092026_spandesign_site/hero_video_walkthrough.md`, which exports
 * `hero.webm` + `hero.mp4` (<=8 MB total, locked default L6).
 *
 * This is checked on disk at build time rather than hardcoded, so the video
 * ships the moment the files are dropped into `app/public/hero/` and the site is
 * rebuilt. No code change, no flag to remember to flip.
 *
 * Server-only: this module must never be imported into a client component.
 */
function heroFileExists(name: string): boolean {
  try {
    return existsSync(join(process.cwd(), "public", "hero", name));
  } catch {
    return false;
  }
}

const webm = heroFileExists("hero.webm");
const mp4 = heroFileExists("hero.mp4");

export const HERO_VIDEO = {
  webm,
  mp4,
  /** Either source is enough for the element to be worth rendering. */
  available: webm || mp4,
} as const;
