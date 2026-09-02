# GetLayers library audit — P-3a

> B3-L9 deliverable. Written 02-09-2026 against the live MCP, after Gate 2 passed (`getlayers_start` returned its guide).
> The test every candidate had to pass, set before the audit ran: **does it make a photograph of a real room read better, or does it only decorate?**
> Breadth is B3-L11: all Sections and all Templates read individually, the other three catalogues reached by `getlayers_search` in our own words.

## First, two numbers I got wrong

Last session I measured the library from getlayers.ai's public pages. Two of those numbers were artefacts of the page, not properties of the library, and the MCP's own `catalogHealth` corrects them.

| Catalogue | I reported | Actually | Why I was wrong |
|---|---|---|---|
| Sections | 10 | **21** | The public Sections tab hides the 10 loader sections. There are 11 content sections + 10 loaders. |
| Gradients | 1088 | **98** | The public page's `numberOfItems` counts **saved palette rolls**, not gradients. One gradient (`roscid`) alone ships 48 rolls. I counted variants and called them assets. |
| Scenes | 114 | 114 | correct |
| Backgrounds | 78 | 78 | correct |
| Templates | 42 | 42 | correct |

Also present and not previously counted: **43 Styles, 109 Compositions, 39 Palettes, 15 Fonts.**

This is lesson L27 repeating: a number that looks plausible gets no second look. The fix is the same one L4 states — a count has one authoritative source, and here it is the MCP, not the marketing page. Logged as **L30**.

## What ruled most of the library out, and it was not taste

GetLayers' own combination rules carry a hard constraint that decides three of the five catalogues before any judgement:

> **`tone` never mixes — for Scenes and Backgrounds.** Their contrast is baked (shader constants, video), so a dark one re-skinned light turns to mud. Sections and Styles are different: a section's tone is just which tokens shipped, and repainting it to the committed Style across tone is the whole point.

Our site is **light** — paper ground, ink text, one blue. So:

- **Scenes (114): ruled out as a category.** Searched in our own words ("calm daylight across a smooth white stretched ceiling in a real architectural room"). Every result is an abstract object — a helix, an ice planet, chess pieces, a Parthenon at dusk. None is a room. The nearest miss is `blocky-grid` ("a flawless white plane that erupts into glass tiles wherever the cursor passes, sky-blue showing from beneath", light, still, cost `light`), which rhymes with a white ceiling and our blue by accident. It still decorates rather than helping a photograph, so it does not make the shortlist. Noted here so the rejection is on the record rather than invisible.
- **Backgrounds (78): ruled out twice over.** Searched for "calm interior of a real building, daylight on a ceiling". The best matches are `blue-glass-panels`, `particle-ocean`, `moon-walk` — all abstract renders; not one is a real interior. Independently, B3-L5 already locks the hero to Kaushik's real footage, and principle 6 says a stock room is not a SPANdesign room.
- **Compositions (109): out of scope, not rejected.** They restructure a section's layout, and B3-L7 freezes composition for this slice. They belong to a later slice if the home page is ever re-laid-out.

That leaves **Sections** and **Templates**, which is where the audit actually happened.

## The 11 content Sections, judged

| Section | What it is | Verdict |
|---|---|---|
| `cards-almanac` | A quiet column of cards that pin and pile as you scroll, each settling flat over the last | **PICK 1** |
| `carousel-spotlight` | A concave ring of gallery cards on a bright editorial stage, snapping to whichever work faces you | **PICK 2** |
| `colonnade` | Chapter columns on warm paper, each sliding its panel up in one conveyor | Close. Light-toned and calm, but it is a features accordion; our product and branch tiles already read fine and B3-L7 freezes their layout |
| `showcase-equator` | Split purple-and-beige stage, a deck of reel-cards moving with a category list | Rejected. The branch × product idea is right, but it is dense and its colour is a second Style fighting ours |
| `slider-slipstream` | Portrait cards on a tilted belt receding into black | Rejected. The belt skews and shrinks every photograph and never lets one rest. It decorates with our rooms |
| `slider-spectra` | Coverflow fan on near-black, centre card haloed to its own hue | Rejected. Product-shot furniture, and the halo invents a colour per card |
| `carousel-under-the-radar` | A crown of ink-in-water cards spun by hand between oversized type | Rejected. Its card art is abstract ink; the section is built to show art, not rooms |
| `cards-cascade` | A deck that fans, crests, folds forward and cascades into a pit | Rejected. The motion is the subject. Pure decoration |
| `mirror-hall` / `hero-mirror-hall` | A rotunda of glowing cards on a black reflective pool, light rippling on water | Rejected, and deliberately. This is the first thing on the screenshot and the most seductive item in the library. It is WebGL, near-black, and it puts a ripple over a photograph. A ceiling read through a ripple is a ceiling you cannot judge |
| `roadmap-ascent` | Dark scroll-pinned timeline climbing to a rising count | Rejected. We have no timeline, and no confirmed number to count to (L5) |

The 10 loaders were read too. They are a real capability — GetLayers' `revealChoreography` treats a gated loader as the house default — but a loader is a first-impression instrument for a page you see once, and it delays a B2B buyer who is checking whether we did a pool like theirs. Not recommended, and not in the three picks.

## The 42 Templates, judged

No template is adoptable: B3-L7 freezes tokens, type, section order and copy, and every template is a whole page. They were read for a different reason, which the skill explicitly supports — **a template can be a reference for a technique** (`getlayers_source`, study the composition, apply it).

Thirty-four of the 42 are built around a WebGL abstraction (particles, orbs, shaders, point clouds, nebulae). Eight are built around a photograph or footage of a real thing. Of those, two are close enough to our material to be worth reading at build time:

- **`aerra`** — a landing page for **a single finished house on a mountain slope**. The closest thing in the library to selling a real building. Its useful technique: every photograph drifts against the scroll inside its own clip box; statistics count up out of a blur resolving off the same spring that drives the number. That parallax-inside-a-clip-box is a way to give a still room photograph life without touching the photograph.
- **`wanderlust`** — the interface is assembled **around a window cut into the footage**, the window arriving first and alone, scaling up "like a lens opening on the shot", everything else gathering after it on a 55 ms stagger.

Recorded as references for P-3b. Neither is a pick.

## The three picks

### PICK 1 — `cards-almanac` (Section) · https://www.getlayers.ai/?layer=cards-almanac

> "A quiet column of dispatch cards that pin and pile as you scroll, each one settling flat over the last."

**Why it survived.** It is the only section that gives each photograph the **whole frame, one at a time, and then holds it still**. Nothing tilts, shrinks or orbits. The word in its own description is *quiet*.

**What it would do here.** `ProofStrip` today is the weakest thing on the home page: fifteen named buildings rendered as **text in a three-column list**, while 241 real project photographs sit unused in `public/projects/`. This turns the proof strip from a list of names into rooms you can see, one settling over the last as you scroll. That is the home page's first job — trust in ten seconds — done with the asset we already own.

**Cost.** Scroll-driven CSS, no WebGL. It makes `ProofStrip` a client component.

### PICK 2 — `carousel-spotlight` (Section) · https://www.getlayers.ai/?layer=carousel-spotlight

> "A concave ring of gallery cards curving through a bright editorial stage, snapping to whichever work faces you."

**Why it survived.** Two words: **bright** and **snapping**. It is the only carousel in the library that is light-toned by default and that comes to rest on one work instead of drifting. A buyer looking for a pool can stop on the pool.

**What it would do here.** An alternative home for the same proof content, or a way to show the six branches as rooms rather than tiles. It is the more conventional, more clickable answer; Pick 1 is the calmer one.

**Cost.** CSS 3D. Also makes its host a client component.

### PICK 3 — `shoal` (Gradient) · https://www.getlayers.ai/?layer=shoal

> "Pale light refracted through a slow swell — an airy caustic field that gathers and drifts under the pointer."
> `light` tone · `calm` · `subtle` motion · `sparse` · cost **light** · default roll is **blue · light · muted**

**Why it survived.** This is the one asset in 373 whose **subject is the physical thing SPANdesign's ceilings live under**. Caustics are what light does on the ceiling of a swimming pool, and zwembad is the flagship branch. Its own tags say `caustic`, `water`, `refraction`, `pool`, `pale`, `high-key`. It is a single fragment shader, so it costs almost nothing, it is safe above the fold, and it tints to our brand blue through CONFIG rather than by hand-picking a hex.

**What it would do here.** Atmosphere behind a quiet band — the dark `QuizEntry` block, or the pool branch — where there is no photograph to compete with. It is the only pick that adds nothing to any photograph, which is also the honest argument against it.

**Cost.** One shader. No video bytes.

## Recommendation, and Kaushik's decision

**CHOSEN 02-09-2026 by Kaushik: PICK 1, `cards-almanac`.** He took the recommendation as written. It is the input to P-3b; nothing else from this audit is built.

**Pick 1, `cards-almanac`.**

It is the only one of the three that fixes something measurably weak rather than adding something new. The proof strip is the home page's trust argument and it is currently typed out as a list of names. Pick 2 is the same idea with more movement and less rest, which loses on the stated test. Pick 3 is genuinely beautiful and genuinely decoration; it is the one I would add second, never first.

## What is still owed before any code

- `getlayers_materialize` on the chosen section, translated into our stack (server components, Tailwind 4 tokens, `--ease-*` / `--dur-*`).
- The `apple-design` + `emil-design-eng` + `review-animations` pass on the proposal (B3-L2), which can still cut it.
- `prefers-reduced-motion` proven, both languages, 375 and 1280.
- Lighthouse before and after with P-1's script, because this adds the first JS animation dependency the site has carried. P-4 exists for exactly that number.
