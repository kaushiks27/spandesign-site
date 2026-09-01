"""Download every media/PDF file referenced by the scraped spandesign.nl pages.

Input : data/spandesign/site/*.md (raw page markdown from bundle 1, S-1)
Output: directives/01092026_span_design_prio1_2/to_other_repo/assets/<path from wp-content/uploads>
        + assets/manifest.json  (source_url, local_path, sha256, bytes, content_type, fetched_at, referenced_by)
Idempotent: a file whose sha256 already matches the manifest is not re-downloaded.
No LLM, no paid API. Plain HTTP to spandesign.nl only.
"""
from __future__ import annotations
import hashlib, json, re, sys, time, urllib.request, urllib.error
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = ROOT / "data/spandesign/site"
OUT = ROOT / "directives/01092026_span_design_prio1_2/to_other_repo/assets"
MANIFEST = OUT / "manifest.json"
PAT = re.compile(r'(?:https?:)?//spandesign\.nl/(wp-content/uploads/[^\s)"\'<>]+?\.(?:jpe?g|png|webp|gif|svg|pdf|mp4))', re.I)
REL = re.compile(r'\]\((/wp-content/uploads/[^\s)"\'<>]+?\.(?:jpe?g|png|webp|gif|svg|pdf|mp4))\)', re.I)

def main() -> int:
    refs: dict[str, set[str]] = {}
    for md in sorted(SITE.glob("*.md")):
        text = md.read_text(errors="replace")
        for m in PAT.finditer(text):
            refs.setdefault(m.group(1), set()).add(md.stem)
        for m in REL.finditer(text):
            refs.setdefault(m.group(1).lstrip("/"), set()).add(md.stem)
    old = json.loads(MANIFEST.read_text()) if MANIFEST.exists() else {"files": []}
    known = {f["source_url"]: f for f in old["files"]}
    files, failed = [], []
    for i, rel in enumerate(sorted(refs), 1):
        url = f"https://spandesign.nl/{rel}"
        local = OUT / rel.replace("wp-content/uploads/", "")
        if url in known and local.exists() and hashlib.sha256(local.read_bytes()).hexdigest() == known[url]["sha256"]:
            rec = known[url]; rec["referenced_by"] = sorted(refs[rel]); files.append(rec); continue
        local.parent.mkdir(parents=True, exist_ok=True)
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (BuLoop asset archive)"})
            with urllib.request.urlopen(req, timeout=60) as r:
                data = r.read(); ctype = r.headers.get("Content-Type", "")
        except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError) as e:
            failed.append({"source_url": url, "error": str(e)}); print(f"[{i}/{len(refs)}] FAIL {url}: {e}", file=sys.stderr); continue
        local.write_bytes(data)
        files.append({"source_url": url, "local_path": str(local.relative_to(OUT)), "sha256": hashlib.sha256(data).hexdigest(),
                      "bytes": len(data), "content_type": ctype, "fetched_at": datetime.now(timezone.utc).isoformat(),
                      "referenced_by": sorted(refs[rel])})
        print(f"[{i}/{len(refs)}] ok {rel} ({len(data)} B)")
        time.sleep(0.15)
    MANIFEST.write_text(json.dumps({"generated_at": datetime.now(timezone.utc).isoformat(), "source_pages": len(list(SITE.glob('*.md'))),
                                    "unique_refs": len(refs), "downloaded": len(files), "failed": failed, "files": files}, indent=2, ensure_ascii=False))
    print(f"done: {len(files)} ok, {len(failed)} failed, manifest -> {MANIFEST}")
    return 0 if not failed else 1

if __name__ == "__main__":
    sys.exit(main())
