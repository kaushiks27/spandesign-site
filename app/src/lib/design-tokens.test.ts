import { strict as assert } from "node:assert";
import { readdirSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";
import { test } from "node:test";

/**
 * Build-time guards for two defects that shipped and were invisible.
 *
 * Neither is a logic bug, so no unit test of a function would have found
 * either, and both survived a passing typecheck, a clean build and a contrast
 * sweep. They are enforced here because `pnpm verify` runs on every slice.
 */

const SRC = new URL("..", import.meta.url).pathname;

function sourceFiles(dir: string, out: string[] = []): string[] {
  for (const entry of readdirSync(dir)) {
    const path = join(dir, entry);
    if (statSync(path).isDirectory()) sourceFiles(path, out);
    else if (/\.tsx?$/.test(entry) && !entry.endsWith(".test.ts")) out.push(path);
  }
  return out;
}

test("nothing uses Tailwind's named max-width scale, which this theme poisons", () => {
  // `--spacing-sm|md|lg` in globals.css names those steps for EVERY
  // spacing-based utility, `max-w-` included, so `max-w-sm` means 12px here and
  // `max-w-md` means 16px. The admin login rendered as a one-word-wide column
  // with a circular button for four slices because of it, and the page looked
  // deliberate enough that nobody questioned it.
  //
  // Defining a `--container-*` namespace does not reclaim the names: spacing
  // resolves first. So the scale is banned, and widths use explicit tokens.
  const offenders: string[] = [];
  for (const file of sourceFiles(SRC)) {
    const source = readFileSync(file, "utf8");
    for (const match of source.matchAll(/\bmax-w-(xs|sm|md|lg|xl|\dxl)\b/g)) {
      offenders.push(`${file.replace(SRC, "")}: ${match[0]}`);
    }
  }
  assert.deepEqual(
    offenders,
    [],
    "use max-w-[var(--panel)] / --measure / --container instead; see globals.css",
  );
});

test("the width tokens the components reference actually exist", () => {
  // A `max-w-[var(--panel)]` pointing at a token nobody defined is
  // `max-width: <invalid>`, which is silently ignored: the exact failure mode
  // above, wearing a different hat.
  const css = readFileSync(new URL("../app/globals.css", import.meta.url), "utf8");
  const declared = new Set(
    [...css.matchAll(/^\s*(--[a-z0-9-]+)\s*:/gm)].map((match) => match[1]),
  );

  const referenced = new Set<string>();
  for (const file of sourceFiles(SRC)) {
    const source = readFileSync(file, "utf8");
    for (const match of source.matchAll(/(?:max-w|w|min-w)-\[var\((--[a-z0-9-]+)\)\]/g)) {
      referenced.add(match[1]);
    }
  }

  assert.ok(referenced.size > 0, "expected at least one tokenised width");
  const missing = [...referenced].filter((token) => !declared.has(token));
  assert.deepEqual(missing, [], "width tokens used in a component but never declared");
});
