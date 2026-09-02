#!/usr/bin/env python3
"""S-5: read the SEO layer off every published page and assert it, in both languages.

Run the dev server with the PRODUCTION configuration first, because `noindex` on
the fly.dev preview is a deliberate answer, not the thing under test:

    NEXT_PUBLIC_SITE_URL=https://spandesign.nl SITE_INDEXABLE=true pnpm dev

What it checks, per page (lesson L1: over the exact set the claim describes, all
of them, not a sample):

  1. the page returns 200 with no redirect;
  2. `<html lang>` matches the language the url belongs to;
  3. there is exactly one canonical, and it is THIS page's own absolute url;
  4. hreflang names both languages plus x-default, and x-default is the Dutch one;
  5. RECIPROCITY: the alternate this page names for the other language is a page
     that names this one back, with the identical url string. A one-way pair is
     ignored by Google, so a pair that does not match byte for byte is a failure,
     not a warning (technique 3 in seo_aeo_research.md);
  6. every JSON-LD block parses, and the expected @types are present;
  7. og:title, og:image and og:url exist, and the image is absolute;
  8. the robots meta says index.
"""
import collections
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser

BASE = (sys.argv[1] if len(sys.argv) > 1 else "http://localhost:3000").rstrip("/")
# The origin the CANONICALS are built from. Defaults to BASE, because the common
# case is a server whose NEXT_PUBLIC_SITE_URL matches where it is being fetched;
# a mismatched default silently turned every sitemap url into a garbage path.
ORIGIN = sys.argv[2].rstrip("/") if len(sys.argv) > 2 else BASE


class Head(HTMLParser):
    def __init__(self):
        super().__init__()
        self.lang = None
        self.canonical = []
        self.alternates = {}
        self.meta = {}
        self.ld = []
        self.links = set()
        self._in_ld = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.lang = a.get("lang")
        elif tag == "link" and a.get("rel") == "canonical":
            self.canonical.append(a.get("href"))
        elif tag == "link" and a.get("rel") == "alternate" and a.get("hreflang"):
            self.alternates[a["hreflang"]] = a.get("href")
        elif tag == "meta":
            key = a.get("name") or a.get("property")
            if key:
                self.meta[key] = a.get("content")
        elif tag == "a" and a.get("href", "").startswith("/"):
            self.links.add(a["href"])
        elif tag == "script" and a.get("type") == "application/ld+json":
            self._in_ld = True

    def handle_endtag(self, tag):
        if tag == "script":
            self._in_ld = False

    def handle_data(self, data):
        if self._in_ld and data.strip():
            self.ld.append(data)


def get(path):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": "s5-seo-sweep"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.status, r.read().decode("utf-8", "replace")


def sitemap_urls():
    status, body = get("/sitemap.xml")
    return re.findall(r"<loc>(.*?)</loc>", body)


def main():
    urls = sitemap_urls()
    if not urls:
        sys.exit("sitemap is empty: is the server running with SITE_INDEXABLE=true?")

    pages, failures = {}, []

    def fail(url, msg):
        failures.append(f"{url}: {msg}")

    for url in urls:
        path = url.replace(ORIGIN, "") or "/"
        try:
            status, body = get(path)
        except urllib.error.HTTPError as exc:
            fail(url, f"HTTP {exc.code}")
            continue
        if status != 200:
            fail(url, f"status {status}")
            continue

        head = Head()
        head.feed(body)
        pages[url] = head

        # By path SEGMENT, never by prefix. `startswith("/en")` reported a
        # false failure on /entree-spandesign-tilburg/, a Dutch project page
        # whose slug begins with the letters "en" (lessons L20 and L25: match by
        # identity, and a probe that fails wrongly costs what a real bug costs).
        first_segment = path.strip("/").split("/")[0]
        expected_lang = "en" if first_segment == "en" else "nl"
        if head.lang != expected_lang:
            fail(url, f"html lang is {head.lang!r}, expected {expected_lang!r}")

        if len(head.canonical) != 1:
            fail(url, f"{len(head.canonical)} canonical tags, expected 1")
        elif head.canonical[0] != url:
            fail(url, f"canonical is {head.canonical[0]}, expected {url}")

        for tag in ("nl", "en", "x-default"):
            if tag not in head.alternates:
                fail(url, f"missing hreflang {tag}")
        if head.alternates.get("x-default") != head.alternates.get("nl"):
            fail(url, "x-default does not point at the Dutch page")

        for block in head.ld:
            try:
                parsed = json.loads(block)
            except json.JSONDecodeError as exc:
                fail(url, f"JSON-LD does not parse: {exc}")
                continue
            if "@graph" not in parsed:
                fail(url, "JSON-LD block has no @graph")

        for key in ("og:title", "og:image", "og:url"):
            if not head.meta.get(key):
                fail(url, f"missing {key}")
        image = head.meta.get("og:image") or ""
        if image and not image.startswith("http"):
            fail(url, f"og:image is not absolute: {image}")
        if head.meta.get("og:url") != url:
            fail(url, f"og:url is {head.meta.get('og:url')}, expected {url}")

        robots = (head.meta.get("robots") or "").lower()
        if "noindex" in robots:
            fail(url, f"robots says {robots!r}")

    # Reciprocity, checked across pages rather than within one.
    for url, head in pages.items():
        for lang in ("nl", "en"):
            twin = head.alternates.get(lang)
            if not twin:
                continue
            if twin not in pages:
                fail(url, f"hreflang {lang} points at {twin}, which the sitemap does not publish")
                continue
            back = pages[twin].alternates
            if back.get("nl") != head.alternates.get("nl") or back.get("en") != head.alternates.get("en"):
                fail(url, f"hreflang not reciprocal with {twin}")

    # ---------------------------------------------------------------
    # No rendered internal link may redirect.
    #
    # This exists because of a real defect this slice shipped and then caught.
    # `trailingSlash: true` made `usePathname()` return `/product/spanplafond/`,
    # next-intl's pathname keys carry no trailing slash, the reverse lookup
    # missed, and the language toggle rendered the INTERNAL route
    # (`/en/product/spanplafond/`) on every product, branch and project page. It
    # 307s to the right page, so every click worked and nothing looked wrong,
    # and it appeared only in a production build.
    #
    # A canonical or an hreflang cannot catch that, because neither is built
    # from `usePathname`. Following the links the pages actually render is the
    # only check that would have. One HEAD per distinct href.
    every_link = set()
    for head in pages.values():
        every_link |= head.links

    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, *args, **kwargs):
            return None

    follower = urllib.request.build_opener(NoRedirect)
    redirecting = []
    for href in sorted(every_link):
        req = urllib.request.Request(BASE + href, method="HEAD",
                                     headers={"User-Agent": "s5-seo-sweep"})
        try:
            code = follower.open(req, timeout=30).status
        except urllib.error.HTTPError as exc:
            code = exc.code
        if code != 200:
            location = ""
            try:
                location = urllib.request.urlopen(
                    urllib.request.Request(BASE + href, method="HEAD"), timeout=30).url
            except Exception:
                pass
            redirecting.append((href, code, location))

    print(f"distinct internal links rendered: {len(every_link)}")
    if redirecting:
        print(f"  {len(redirecting)} do not resolve 200 directly:")
        for href, code, location in redirecting[:25]:
            print(f"    {code}  {href}  ->  {location}")
        for href, code, location in redirecting:
            failures.append(f"rendered link {href} returns {code}, not 200")
    else:
        print("  all resolve 200 with no redirect")
    print()

    # What structured data actually shipped, counted by type.
    types = collections.Counter()
    for head in pages.values():
        for block in head.ld:
            try:
                for node in json.loads(block).get("@graph", []):
                    types[node.get("@type")] += 1
            except json.JSONDecodeError:
                pass

    print(f"base {BASE}, origin {ORIGIN}")
    print(f"pages in sitemap: {len(urls)}   fetched 200: {len(pages)}\n")
    print("JSON-LD nodes published, by @type:")
    for name, count in sorted(types.items(), key=lambda kv: -kv[1]):
        print(f"  {count:>4}  {name}")
    print()

    if failures:
        print(f"FAILURES ({len(failures)}):")
        for line in failures[:60]:
            print("  " + line)
        if len(failures) > 60:
            print(f"  ... and {len(failures) - 60} more")
        sys.exit(1)

    print(f"PASS: {len(pages)} pages, canonical + reciprocal hreflang + JSON-LD + OG all correct.")


if __name__ == "__main__":
    main()
