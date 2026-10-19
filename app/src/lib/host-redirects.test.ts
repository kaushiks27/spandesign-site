import { strict as assert } from "node:assert";
import { test } from "node:test";
import { hostRedirects } from "./host-redirects.ts";

test("a preview build redirects nothing, so fly.dev cannot loop onto itself", () => {
  assert.deepEqual(hostRedirects("https://spandesign-site.fly.dev"), []);
});

test("the live build sends www and fly.dev to spandesign.pro, path kept, permanent", () => {
  const rules = hostRedirects("https://spandesign.pro/");
  assert.equal(rules.length, 6, "root, files and pages, for www and for fly.dev");
  for (const r of rules) {
    assert.ok(r.destination.startsWith("https://spandesign.pro/"));
    assert.equal(r.permanent, true);
  }
  // Pages keep their trailing slash so the redirect is one hop, not two.
  assert.ok(rules.some((r) => r.source === "/:path+" && r.destination.endsWith(":path+/")));
  // Files must come before pages, or /robots.txt would be sent to /robots.txt/.
  const fileIdx = rules.findIndex((r) => r.source.includes("\\."));
  const pageIdx = rules.findIndex((r) => r.source === "/:path+");
  assert.ok(fileIdx >= 0 && fileIdx < pageIdx);
  const hosts = rules.map((r) => new RegExp(`^${r.has[0].value}$`));
  const matches = (h: string) => hosts.some((re) => re.test(h));
  assert.ok(matches("www.spandesign.pro"));
  assert.ok(matches("spandesign-site.fly.dev"));
  // The main address must never match its own rule, or every page loops.
  assert.ok(!matches("spandesign.pro"));
  // A dot in the host is a literal dot, not "any character".
  assert.ok(!matches("wwwXspandesign.pro"));
});
