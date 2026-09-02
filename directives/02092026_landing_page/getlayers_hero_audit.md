# GetLayers hero audit — P-5

> Run 02-09-2026 at Kaushik's request, after he asked whether the hero scrim change came from the library or from me.
> **It came from me.** This audit is the library answer, run the same way P-3a was run.
> The test, set before the audit: **does it let a buyer see the room in ten seconds, without weakening a single word of copy?**
> Breadth: all 28 `role: hero` Compositions read individually; Sections filtered by role; Gradients searched in our own words; Scenes and Backgrounds ruled out as categories, with the reason stated rather than implied.

## What ruled out four of the five catalogues before any taste

- **Backgrounds (78): out by locked default.** B3-L5 locks the hero to Kaushik's real footage. Every Background is stock video of an abstract thing, and a stock room is not a SPANdesign room (principle 6). Not a judgement call, a rule.
- **Scenes (114): 113 out, one in — and I had this wrong until Kaushik corrected it.** The blanket argument is sound for 113 of them: a scene and a photograph compete for identical pixels, and the combination rules allow at most one scene above the fold. `hero-mirror-hall` was rejected at P-3a on exactly that basis. **But `lens-refraction` breaks the premise**, because its subject IS an interior and its two interior planes are images we supply, so it does not compete with our photograph — it *is* our photograph. P-3a's scene sweep missed it because I searched for "a real architectural room" and this asset's text is about a lens. See PICK 4. This is the "never strict-filter, judge by reading" rule biting the person who wrote it down: a semantic search is still a filter, and mine excluded the one scene that qualified.
- **Sections: one hero-role entry, already rejected.** The other 10 hero-adjacent Sections are loaders. A loader is a real capability and the house default, but it delays a B2B buyer who is checking whether we did a pool like theirs. Rejected at P-3a, still rejected, named here so the rejection is on the record rather than invisible.
- **Gradients (98): searched, and none belong over a photograph.** Searched as "a calm pale wash that sits behind white text over a bright photograph of a real swimming pool ceiling, without hiding the room". The near misses are instructive: `shoal` (caustic, pool, pale, `light` tone) and `mere` ("a warm pool under a low sun", ripple, `dark` tone) are both thematically perfect for zwembad and both are **surfaces**, not overlays. Putting either over the Ooghduyne photograph would add a second image to a frame that already has one. `shoal` stays where P-3a put it: a candidate for a band that has no photograph, never this one.

That leaves **Compositions**, which is the catalogue P-3a explicitly held out of scope because B3-L7 froze layout. It is where the answer is.

## The 28 hero Compositions, filtered by whether a photograph can be their subject

Twenty of the 28 are built around a shader, a WebGL scene, a 3D model or a particle field — `ai-studio`, `clair`, `clarix`, `cortex`, `flowstate`, `gring-x`, `halcyon`, `helion`, `laocoon`, `lumen`, `negantropy-void`, `new-era`, `noema`, `soda`, `stride`, `vesper` and others. For our hero they are not options: the ground is generated, and ours is a room somebody actually built.

Eight can carry a photograph. Of those, **three independently state the same principle in their own notes**, which is what makes this audit worth having:

| Composition | Its own words |
|---|---|
| `lumora-hero` | "The photographic ground **is** the whitespace — content is pushed to the left column and the right rail **so the centre of the image stays open**." |
| `stackside-hero` | "The frame's center is **left open** so the four corner clusters read as distinct anchors floating over the field." |
| `noema-hero` | "the whole middle of the frame **left empty** so the scene reads through it." |

Three compositions, seeded from three unrelated shipped projects, arriving at the same rule: **content goes to the edges, the middle of the image is left alone.** Our hero does the opposite. It lays a full-width veil over the entire frame and puts the copy in the left third.

So the diagnosis I reached by measuring is the same one the library reached by design. That is worth saying plainly, because it means the fix is not a matter of taste.

## The four picks

### PICK 1 — `lumora-hero` (Composition) · https://www.getlayers.ai/?layer=lumora-hero

> "A full-bleed photographic ground carries a 12-column split: a left 7-column stack of eyebrow, oversized headline, rating row and CTA pair, and a right 5-column column ... an enormous brand wordmark sits low and centred behind everything, and a hairline base rail runs the full width."

**Why it survived.** It is the **only one of 28 whose ground is explicitly a photograph** rather than a render. It keeps everything S-1 settled — full-bleed room, copy on the left, immersive — and adds the three things ours is missing: a headline measure capped at ~18ch, a light right rail that balances the left column without filling it, and a base rail that stops the bottom edge crowding. Its vibes are "editorial, studio, confident, expensive restraint".

**What it would do here.** Our copy already sits left. This gives it proportions from a shipped project instead of from me, and it says where to stop, which is the part I was guessing at. The wordmark and the partner grid are slots we would leave empty; the base rail is where the Ooghduyne caption already wants to live.

**Cost.** Layout change, so B3-L7 has to be lifted for the hero. No new dependency, no runtime.

### PICK 2 — `artist-hero` (Composition) · https://www.getlayers.ai/?layer=artist-hero

> "A viewport-tall 12-column split: a left copy column runs eyebrow → display headline → lead → paired buttons → a three-cell fact ledger under a hairline, while a tall portrait plate fills the right half."

**Why it survived.** It dissolves the problem instead of managing it. No text ever sits on the photograph, so the room runs at **100% brightness with no scrim at all** and the contrast question disappears permanently. Its vibes are "editorial, gallery-quiet".

**What it would do here.** Copy on paper at left, the Ooghduyne ceiling as a tall plate at right. The fact ledger is three cells we cannot honestly fill — the founding year is disputed, there is no confirmed project count (L5) — so they would be dropped or carry the branch names.

**Cost.** It is a different hero from the one Kaushik picked at S-1 (variant C, immersive), and the room becomes half the frame instead of all of it. Trades scale for clarity.

### PICK 3 — `stackside-hero` (Composition) · https://www.getlayers.ai/?layer=stackside-hero

> "A single viewport-tall frame with content pinned to all four corners over a full-bleed textured field."

**Why it survived.** The most literal reading of the shared principle: the middle of the room is untouched by design, not by gradient. "Content is distributed to the four corners so the layout reads as a poised frame rather than a stack."

**What it would do here.** Headline top-left, caption bottom-left, CTAs bottom-right, the ceiling clear through the middle. Genuinely striking on a wide screen.

**Cost.** Four corners of content collapse badly at 375px, where our copy already spans 94% of the width. It is the pick most likely to look worse on Michael's phone, which is the screen he approves on.

### PICK 4 — `lens-refraction` (Scene) · https://www.getlayers.ai/?layer=lens-refraction

**Found by Kaushik, not by my search**, which is worth recording: my own scene search at P-3a used the words "a real
architectural room" and this never surfaced, because the asset's text is about a lens rather than about a room. The
non-negotiable "don't strict-filter, judge by reading" cuts both ways, and a semantic search is still a filter.

> "A heavy glass lens gliding across two quiet interiors, bending and splitting them as it passes."
> `3d` · `luxe` + `calm` · tone **light** · motion **subtle** · density sparse · cost **medium** · 11 knobs · driver `ambient` · `liveRebuild: false`

**Why it survived, and it is the only Scene in 114 that does.** Every other scene in the library is an abstract
object — a helix, an ice planet, chess pieces, a Parthenon. This one's subject **is an interior**, and its contract
settles the question that decides everything:

> "the scene is two photographic interior planes seen through a glass lens, so the only colour knobs are the lens
> itself. **Re-skinning means replacing the two images**, not tinting."

So the two interiors are ours to supply. 94.6% of the 299 KB source is two inlined `data:image/` blobs, which is
those planes. That is what separates it from every rejected Scene and from every Background: it does not put a stock
room on SPANdesign's hero, it puts a SPANdesign room there. And a lens that glides over a ceiling and magnifies it
is on-theme for a company whose product is a taut seamless surface you are meant to look closely at.

**Why the `mirror-hall` rejection does not automatically transfer.** P-3a rejected that section because "a ceiling
read through a ripple is a ceiling you cannot judge" — a ripple over the whole frame. This is one small circle over
an otherwise clean, undistorted photograph, and it magnifies rather than obscures. The honest concern is different
and narrower: `dispersion: 2` splits light into colour fringes, and SPANdesign sells a flawless seamless sheet, so
inside the lens the product is shown distorted. `dispersion` is a CONFIG knob and can go to 0.

**Cost, read from the source rather than from the card.**

| | finding |
|---|---|
| `prefers-reduced-motion` | **0 hits.** The scene does not honour it at all. Our global CSS rule collapses transitions but cannot stop a WebGL rAF loop — `revealChoreography` names this as the library's weakest area and cites two templates shipping it as a bug. Principle 5 makes fixing it mandatory, not optional. |
| touch | **`pointermove` only**, no `pointerType`, no `matchMedia`, no fallback. "The lens follows the pointer, and that IS the interaction." On a phone there is no pointer and the lens sits still. Michael approves go-live on his phone. Giving it an ambient drift means writing motion, the layer the contract marks `preserve`. |
| dependency | Loads **three.js r0.170 from unpkg** at runtime, plus a `.glb` via `GLTFLoader`. The landing page currently ships almost no JavaScript and measures performance **97** with every LCP under 2500 ms. Three would have to be vendored, not hotlinked from a CDN on a client's production site. |
| cost tag | **medium**, above the fold. The combination rules allow at most one scene above the fold; this would be that one. |

**What it would do here.** It replaces the poster entirely: the hero becomes two SPANdesign rooms with a glass lens
drifting across them. The scrim question changes shape rather than disappearing — white copy still needs contrast
over a bright plane.

## Recommendation

**If only one thing is built: pick 1, `lumora-hero`.**

It is the only photograph-native hero composition in the library, it preserves the hero Kaushik already chose, and
its stated principle is exactly the defect measured in known issue #15. Pick 2 is the safest answer to the contrast
problem and the biggest departure from S-1. Pick 3 is the most beautiful on a desktop and the weakest on a phone.

**Pick 4 is the most ambitious and the only one I would gate on a measurement.** It is genuinely the strongest
thematic fit in the whole library and the only Scene that can carry our own rooms. It also carries three pieces of
required work before it is even honest — reduced motion, a touch fallback, and vendoring three.js — on the one page
the site is judged by, whose performance number is currently 97. My recommendation is not "no": it is **build it
behind the number**. Ship the scrim fix regardless, since it is measured and costs nothing; then prototype pick 4,
run `p1_tools/seo_audit.py` on the home page, and keep it only if performance holds at or above 90 at 375. P-4 exists
for exactly this decision, and this is the first thing in batch 3 that genuinely risks it.

Picks 1 and 4 are not exclusive: `lens-refraction` is a "full-bleed photographic ground", which is precisely what
`lumora-hero` asks for. The composition can hold the scene.

**And the scrim work is not in competition with pick 1 — it is how pick 1 holds.** A composition is a skeleton with no colour in it; "keep the centre of the image open" still needs a mechanism that keeps white text legible at the left edge. That is the two-layer scrim, measured: at 1280 the right third went 89.8 → 136.8 and the whole hero 94.4 → 107.2, with 375px unchanged to the decimal and contrast still 0 failures. Pick 1 supplies the proportions; the scrim supplies the contrast. Adopting pick 1 without it would put white text on a bright ceiling.

## What is owed before any of this is built

- Kaushik lifting B3-L7 for the hero, since all three picks change layout.
- The `apple-design` + `emil-design-eng` pass on whichever is chosen, and `/review-animations` if motion is added.
- Contrast re-measured on the rendered DOM, both languages, 375 and 1280.
- Lighthouse, because P-4's number will now cover the pile and the hero together (B3-L14).
