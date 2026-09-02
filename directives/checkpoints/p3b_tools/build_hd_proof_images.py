#!/usr/bin/env python3
"""
Build the two high-resolution proof-stack photographs from the 4K masters.

WHY ONLY TWO. There are eight 4K masters in `data/4k`. Six of them are already
on the home page: h1 is the hero poster and h2/p2/p4/p5/p6 are five of the six
branch tiles. Only p1 and p3 are unused. Every other card in the pile therefore
takes an existing web-sized frame, because using a master that is already a
branch tile would print the same photograph twice within one scroll
(BranchTiles sits directly above ProofStrip).

WHY THESE TWO ARE THE PHOTOGRAPHS THEY CLAIM TO BE. Identity was decided the way
the S-4 swap decided it: a signature over all 283 scraped assets, size variants
collapsed so a thumbnail cannot beat its own full-size original, then the closest
match read against the master by eye. p1 -> 2019/12/1_BDF3468.jpg (Zwembad De
Schelp), separation 1.22x over the next distinct photograph. p3 ->
2019/08/Endemol-3.jpg (Endemol Shine Nederland), separation 1.37x. Both are the
`source_asset` of that project's own 01.jpg, so provenance carries over
unchanged: same project, same source url, more pixels.

WHY 2400px. The card renders at most 1080 CSS px wide, so 2400 covers a 2x
display with room to spare. Next/Image serves a narrower encode to everything
smaller; this file is the master it downsamples from, never what a phone fetches.

WHY 3:2, AND WHY THE CROP TAKES THE SIDES. The masters are 5504x3072 (16:9); the
other four cards in the pile are 3:2 frames from the scraped library. A pile whose
cards change shape halfway down reads as a bug, so every card is 3:2 and these two
are cropped to it. The crop is horizontal and centred: taking it off the top would
cut the stretched ceiling, which is the thing the photograph is of.

WHY THE MASTERS ARE NOT COMMITTED. The eight PNGs are 188 MB and live in
`data/`, which is gitignored. Only these derivatives ship.
"""

import json
import pathlib

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[3]
FOURK = ROOT / "data/4k"
OUT = ROOT / "app/public/proof"
WIDTH = 2400
ASPECT = 3 / 2
QUALITY = 82

# slug, master, the scraped asset this master is a higher-resolution copy of
JOBS = [
    ("zwembad-de-schelp-bergen-op-zoom", "p1_4k.png", "2019/12/1_BDF3468.jpg"),
    ("receptie-endemol-amsterdam", "p3_4k.png", "2019/08/Endemol-3.jpg"),
]


def build(slug: str, master: str, source_asset: str) -> dict:
    src = FOURK / master
    if not src.exists():
        raise SystemExit(f"missing master: {src}")
    OUT.mkdir(parents=True, exist_ok=True)
    dst = OUT / f"{slug}.jpg"

    im = Image.open(src).convert("RGB")
    if im.width < im.height:
        raise SystemExit(f"{master} is portrait; the pile card is landscape")

    # Centre-crop to 3:2 off the SIDES. These masters are wider than 3:2, so the
    # ceiling survives intact; a vertical crop would take the top of the room.
    want_w = round(im.height * ASPECT)
    if want_w > im.width:
        raise SystemExit(f"{master} is narrower than 3:2; cropping would cut the ceiling")
    left = (im.width - want_w) // 2
    im = im.crop((left, 0, left + want_w, im.height))
    print(f"{master:12s} cropped {left}px off each side -> {im.width}x{im.height}")

    h = round(im.height * WIDTH / im.width)
    im = im.resize((WIDTH, h), Image.Resampling.LANCZOS)
    im.save(dst, "JPEG", quality=QUALITY, optimize=True, progressive=True)

    kb = round(dst.stat().st_size / 1024)
    print(f"{master:12s} -> {dst.relative_to(ROOT)}  {WIDTH}x{h}  {kb} KB")
    return {"file": f"/proof/{slug}.jpg", "width": WIDTH, "height": h, "kb": kb,
            "source_asset": source_asset, "master": f"data/4k/{master}"}


if __name__ == "__main__":
    built = {slug: build(slug, m, a) for slug, m, a in JOBS}
    print("\n" + json.dumps(built, indent=2))
