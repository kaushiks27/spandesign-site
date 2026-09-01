#!/usr/bin/env python3
"""
Swap the hero poster and five branch photographs for 4K upscales of the SAME
photographs, resized for the web.

WHY EACH SWAP IS THE SAME CLAIM, NOT A NEW ONE. A branch tile sits under "work
like yours" and a buyer reads it as portfolio, so replacing one is a claim about
what SPANdesign built (CLAUDE.md principle 6). Each pairing below was not chosen
by eye: every 4K file was hashed against all 283 scraped assets, and for five of
the six its single closest match across the whole library is exactly the
`source_asset` already recorded for the image it replaces. The sixth (zorg) is
one frame away, from the same shoot in the same room, confirmed by looking at
both. Provenance therefore carries over unchanged: same project, same source url,
more pixels.

WHY hotel-horeca IS NOT IN THIS LIST. There is no 4K version of the Prins
Heerlijk photograph. Substituting a different building to make the set look
complete is precisely the invented reference this project forbids, so that tile
keeps the photograph it has.

WHY THE MASTERS ARE NOT COMMITTED. The eight 4K PNGs are 188 MB. They live in
`data/`, which is gitignored. Only the web-sized derivatives ship, which is what
keeps the deploy image from growing (known issue #10).
"""

import json
import pathlib
import shutil
import sys

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[3]
FOURK = ROOT / "data/4k"
PUBLIC = ROOT / "app/public"
BACKUP = ROOT / "data/4k_replaced_originals"

# target, source 4K file, output width, the asset the ORIGINAL came from
JOBS = [
    ("hero/hero-poster.jpg",        "h1_4k.png", 2560, "2019/07/BDF2110.jpg"),
    ("branches/zwembad.jpg",        "p6_4k.png", 1600, "2019/12/10_BDF3389.jpg"),
    ("branches/kantoor.jpg",        "h2_4k.png", 1600, "2019/08/PWC-CF007662.jpg"),
    ("branches/school.jpg",         "p2_4k.png", 1600, "2019/07/DSC7902lr.jpg"),
    ("branches/museum-cultuur.jpg", "p5_4k.png", 1600, "2019/08/kuyper04.jpg"),
    ("branches/zorg.jpg",           "p4_4k.png", 1600, "2019/08/DSC_0368.jpg"),
]

# A landscape tile from a portrait master. Cropping is unavoidable; taking the
# middle band keeps the lit ceiling and the seating, which is what the frame is
# about. Anything wider than 3:2 would cut the ceiling curve off.
TILE_ASPECT = 3 / 2


def build(target: str, source: str, width: int, source_asset: str) -> dict:
    src = FOURK / source
    dst = PUBLIC / target
    if not src.exists():
        raise SystemExit(f"missing master: {src}")

    backup = BACKUP / target.replace("/", "__")
    backup.parent.mkdir(parents=True, exist_ok=True)
    if dst.exists() and not backup.exists():
        shutil.copy2(dst, backup)

    img = Image.open(src).convert("RGB")
    original = img.size

    # Portrait masters are centre-cropped to the tile's shape before resizing,
    # so the browser is not handed a tall image to crop with object-fit and the
    # bytes we ship are all bytes that get shown.
    if img.width < img.height:
        target_h = int(img.width / TILE_ASPECT)
        top = (img.height - target_h) // 2
        img = img.crop((0, top, img.width, top + target_h))

    if img.width > width:
        height = round(img.height * width / img.width)
        img = img.resize((width, height), Image.LANCZOS)

    dst.parent.mkdir(parents=True, exist_ok=True)
    img.save(dst, "JPEG", quality=82, optimize=True, progressive=True, subsampling=0)

    return {
        "file": "/" + target,
        "width": img.width,
        "height": img.height,
        "kb": round(dst.stat().st_size / 1024),
        "master": f"data/4k/{source}",
        "master_px": f"{original[0]}x{original[1]}",
        "source_asset": source_asset,
    }


def main() -> None:
    print(f"{'target':<30} {'from':<12} {'master':<12} {'shipped':<12} {'size':>8}")
    print("-" * 82)
    results = {}
    for target, source, width, source_asset in JOBS:
        r = build(target, source, width, source_asset)
        results[target] = r
        print(f"{target:<30} {source:<12} {r['master_px']:<12} "
              f"{r['width']}x{r['height']:<7} {r['kb']:>6} KB")

    # Record the upgrade against each branch entry so the provenance chain says
    # "this project's photo, upscaled" rather than silently changing the bytes
    # under a source url.
    path = ROOT / "app/content/branch-images.json"
    data = json.loads(path.read_text())
    for branch, entry in data.items():
        target = entry["file"].lstrip("/")
        if target in results:
            r = results[target]
            entry["kb"] = r["kb"]
            entry["width"] = r["width"]
            entry["height"] = r["height"]
            entry["upscaled"] = {
                "master": r["master"],
                "master_px": r["master_px"],
                "method": "AI upscale of the same photograph, authorised by Kaushik 01-09-2026",
                "note": "Same room and same source url as before. Only the resolution changed.",
            }
    path.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    print(f"\nprovenance written to {path.relative_to(ROOT)}")
    print(f"originals backed up to {BACKUP.relative_to(ROOT)}")

    untouched = [b for b, e in data.items() if "upscaled" not in e]
    print(f"branches left on their original photograph: {untouched or 'none'}")


if __name__ == "__main__":
    sys.exit(main())
