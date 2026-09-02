#!/usr/bin/env python3
"""
Build the two photographic planes the `lens-refraction` scene refracts.

WHY THE SCENE CAN BE USED AT ALL. Its contract says "the scene is two
photographic interior planes seen through a glass lens ... re-skinning means
replacing the two images". That is what makes it the only Scene of 114 that
survives principle 6: it does not put a stock room on SPANdesign's hero, it puts
a SPANdesign room there. These are those two images.

WHY THESE TWO ROOMS.
  LEFT  - Ooghduyne, the room the hero already shows. The Dutch subline is about
          a swimming pool that echoes, so the picture has to stay a swimming
          pool or the copy stops matching the photograph.
  RIGHT - RMR, Moergestel: a high-gloss stretch ceiling with the room reflected
          in it, over an upholstered stretched wall. Its `products` field is
          ["spanplafond"], so the floating card is the product itself.
          Interpolis was the first choice and was rejected after looking at it
          rendered: all three of its frames are the same "Zeehuis" signage wall,
          and in the lens the lettering reads as another company's sign rather
          than as anything SPANdesign made. Chosen from the projects NOT already
          on the home page - the hero, six branch tiles and six proof-stack cards
          spend ten of the thirty-six between them, and no photograph may appear
          twice on one page.

WHY THESE SHAPES. The right plane is the scene's own 3 x 3, so it is square.

The LEFT plane is the one deliberate departure from the scene's composition, and
it is here because the scene assumes a full-screen canvas and our hero is a wide,
short band. At its shipped 4 x 5.266 it left bare ground either side of it and a
hard vertical edge where it stopped - Kaushik's words were "empty background and
sharp corners". So the left plane is now sized to cover the hero frame, and this
file cuts its source to a wide 16:9 instead of the old 0.760 portrait. The exact
cover crop is done at runtime by the scene's own image shader, which draws
"cover"; giving it a landscape source means that crop starts from the frame the
photographer actually shot.
"""

import math
import pathlib

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = ROOT / "app/public/hero/lens"

# The scene's own camera, so the aspect is derived rather than typed.
FOV_DEG, CAM_Z = 15, 20
VIEWPORT_H = 2 * math.tan(math.radians(FOV_DEG) / 2) * CAM_Z

JOBS = [
    {
        "name": "plane-left.jpg",
        "src": ROOT / "data/4k/h1_4k.png",
        "aspect": 16 / 9,
        "width": 1800,
        "note": "Ooghduyne, the hero's own room. 4K master h1_4k, the same master "
                "that produced hero-poster.jpg (asset 2019/07/BDF2110.jpg).",
    },
    {
        "name": "plane-right.jpg",
        "src": ROOT / "directives/01092026_spandesign_site/assets/2019/08/J4A1801_2_3_4_5-bewerkt.jpg",
        "aspect": 1.0,
        "width": 1100,
        "note": "RMR, Moergestel. High-gloss stretch ceiling over an upholstered "
                "stretched wall. Source asset 2019/08/J4A1801_2_3_4_5-bewerkt.jpg, "
                "page https://spandesign.nl/rmr-inspiratieruimtes-moergestel/",
    },
]
QUALITY = 82


def build(job: dict) -> None:
    src = job["src"]
    if not src.exists():
        raise SystemExit(f"missing source: {src}")
    im = Image.open(src).convert("RGB")

    # Centre-crop to the plane's aspect. Taking it centrally keeps the lit
    # ceiling in both frames; an edge crop would cut the thing being sold.
    want = job["aspect"]
    have = im.width / im.height
    if have > want:
        w = round(im.height * want)
        left = (im.width - w) // 2
        im = im.crop((left, 0, left + w, im.height))
    elif have < want:
        h = round(im.width / want)
        top = (im.height - h) // 2
        im = im.crop((0, top, im.width, top + h))

    h = round(job["width"] / want)
    im = im.resize((job["width"], h), Image.Resampling.LANCZOS)

    OUT.mkdir(parents=True, exist_ok=True)
    dst = OUT / job["name"]
    im.save(dst, "JPEG", quality=QUALITY, optimize=True, progressive=True)
    kb = round(dst.stat().st_size / 1024)
    print(f"{job['name']:16s} {im.width}x{im.height}  aspect {want:.3f}  {kb} KB   <- {src.name}")


if __name__ == "__main__":
    print(f"scene viewport height at z=0: {VIEWPORT_H:.3f} world units\n")
    for j in JOBS:
        build(j)
