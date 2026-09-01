# S-1 verification tools

Kept because lesson L15 requires a **measured** contrast sweep on every user-facing
slice, and L16 requires layout to be asserted on numbers rather than judged from a
screenshot. Re-run these at S-2 and after.

Setup once (system python has no websockets/pillow, and pip cannot write to
/Library on this machine):

    uv venv .venv
    uv pip install --python .venv/bin/python websockets pillow

Then, with `pnpm dev` running:

    .venv/bin/python cdp2.py http://localhost:3000/   1280 900 probe sweep.js     # contrast, all text
    .venv/bin/python cdp2.py http://localhost:3000/en  375 900 probe overflow.js  # horizontal overflow
    .venv/bin/python herocontrast.py http://localhost:3000/ 375 900               # text over photography
    .venv/bin/python cdp3.py http://localhost:3000/ 1280 900 "#branches" out.png  # scrolled screenshot

`sweep.js` resolves every colour through a canvas. Tailwind 4 emits `oklab()`, and
parsing that as rgb produces both false passes and false failures (this bit twice).

`herocontrast.py` is separate because text over a photograph has no CSS background
to read: it hides the text, screenshots, samples the lightest pixel actually behind
each element, and composites the text's real alpha onto it.
