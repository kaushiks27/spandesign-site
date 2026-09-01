# Hero video walkthrough, photo → image prompt → video prompt → loop

> For Kaushik, step by step, on Higgsfield. Written 01-09-2026 from the lessons indexed in
> [`ai_img_vid_lessons/README.md`](ai_img_vid_lessons/README.md). Locked defaults L6, L7, L12 in
> [`slicing_plan.md`](slicing_plan.md). Output: one 10 to 15 second muted loop for the home page (S-1).
> Every photo below is SPANdesign's own work, from `assets/` (source url in `assets/manifest.json`). Nothing is stock.

## The idea in one line

Eight real SPANdesign ceilings, each animated with one slow camera move, cut into one loop. The viewer never sees a
person or a logo, only rooms where the ceiling is the hero. That is the 20,000 euro look: restraint, real work, light.

## Rules that come from the lessons

1. **Upscale before you animate** (lesson 25). Higher input pixels give the video model more to work with.
2. **Relight first if the photo is flat** (lesson 26, Higgsfield Relight). Soft warm light from the ceiling side.
3. **One camera move per shot, named with the Kling keywords** (`lessons/kling_video_guide.md` p.8 to 22):
   `fixed lens`, `camera zoom in`, `camera pullback`, `camera pan up / down`, `camera tilt up / down`, `tracking shot`.
   Add `slow` for a hero loop; `fast` only for the slide shot.
4. **Prompt skeleton** (lesson 11): purpose, role, format, style, constraints. Written once, reused per shot.
5. **Kling 3.0 likes structured shot prompts** (lesson 36): Shot / Details / Camera / Mood. That is the format below.
6. **No people, no text, no new objects.** The model must not repaint the ceiling. Say so in every prompt.

## Step 1. The eight photos (plus three reserves)

| # | Photo (in `assets/`) | Project, page slug | Why it is in | Size | Camera move |
|---|---|---|---|---|---|
| 1 | `2019/07/BDF2110.jpg` | Zwembad Ooghduyne, Julianadorp (`subtropisch-zwembad-ooghduyne-julianadorp`) | Folded origami ceiling, warm edge light, wide symmetrical. The opener. | 2000×1333 | slow camera tilt down |
| 2 | `2019/07/BDF2212.jpg` | Ooghduyne, second view | Triangles with skylights over green water. | 2000×1333 | slow camera zoom in |
| 3 | `2019/12/10_BDF3389.jpg` | Zwembad Aquamar, Katwijk (`zwembad-aquamar-katwijk`) | Radial white ceiling, light bars, slide. Shows a pool without echo. | 1336×891 | slow camera pan up |
| 4 | `2019/12/1_BDF3468.jpg` | Zwembad De Schelp, Bergen op Zoom (`zwembad-de-schelp-bergen-op-zoom`) | Floating panel with LED edge over lanes. | 1336×891 | slow camera pullback |
| 5 | `2019/07/DSC7902lr.jpg` | De Rooi Pannen, Tilburg (`scholengemeenschap-de-rooi-pannen-tilburg`) | Gothic vault office, white, quiet. School plus heritage in one frame. | 1766×1179 | slow camera tilt up |
| 6 | `2019/07/XELION.jpg` | Xelion, Delft (`xelion-delft`) | Printed light ceiling and LED lines, blue mood. The "light objects" product. | 2000×1333 | slow camera zoom in |
| 7 | `2019/08/kuyper04.jpg` | De Kuyper Royal Distillers, Schiedam (`de-kuyper-royal-distillers-schiedam`) | Wavy backlit ceiling over a purple room. Drama. | 1037×834 | fixed lens |
| 8 | `2019/08/PWC-CF007662.jpg` | PwC (`price-waterhouse-cooper`) | Green office atrium, white ceiling, daylight. The office buyer sees himself. | 1500×885 | slow camera pan down |
| R1 | `2019/12/4_BDF3670.jpg` | Heilige Adrianuskerk, Esbeek | Brick, wood roof, white panels. Reserve for shot 5. | 1336×891 | slow camera tilt up |
| R2 | `2019/12/1_BDF3358.jpg` | Aquamar, lane pool | Reserve for shot 3 or 4. | 1336×891 | slow camera pan up |
| R3 | `2019/12/4_BDF3511.jpg` | De Schelp, glass corridor | Reserve, symmetrical one-point. | 1336×891 | slow camera zoom in |

Why these eight: three pools (Michael's real niche, research §6), one school, one heritage office, one light ceiling,
one hospitality drama shot, one corporate office. Every one is a room the avatar owns or builds.
Shots 7 and 8 are the smallest files; if they upscale badly, swap R1/R3 in.

## Step 2. Relight (only where needed)

Open `https://higgsfield.ai/app/relight`, upload the photo. Use it on shots 5, 7 and 8 (flat or mixed light).
Drag the light to come from the ceiling side, **soft**, **warm**, brightness one notch up. Do not touch 1 to 4 and 6.
Save as `<n>_relit.png`.

## Step 3. Upscale to 4K (all eight)

In Higgsfield, Nano Banana Pro image edit, attach the photo (relit version where made). Prompt, verbatim:

```
Upscale this image to true ultra-realistic 4K. Preserve the original composition, lighting, colours and every
architectural line exactly. Improve micro-details: the stretch ceiling's matte surface, fabric-like tension seams,
light diffusion, tile grout, metal edges, water reflections, glass. No repainting, no style shift, no added objects,
no people, no text. Maintain the exact original framing and proportions. Cinematic sharpness with subtle grain.
```

Save as `<n>_4k.png`. Check: the ceiling shape is unchanged, no invented fixtures. If it hallucinated, rerun once, then
fall back to the original.

## Step 4. Image-to-video, one shot at a time

In Higgsfield choose image-to-video, model **Kling 2.1 Pro** (or Kling 3.0 if listed), upload `<n>_4k.png` as the first
frame, duration **5 s**, aspect **16:9**, creativity/relevance slider towards relevance so it follows the prompt.
Generate 2 takes per shot, keep the steadier one.

Shared constraints, paste at the end of every prompt:

```
Constraints: architectural film, no people, no text, no new objects, the ceiling and walls do not change shape,
photoreal, steady gimbal, no shake, natural light only, 24 fps.
```

Shot prompts (Shot / Details / Camera / Mood):

**Shot 1, Ooghduyne origami**
```
Shot: wide symmetrical view of a folded white stretch ceiling above an indoor pool, warm orange edge light.
Details: soft daylight through the glass wall, faint steam over still water, folds catch the light slowly.
Camera: slow camera tilt down from the ceiling to the water, very gentle.
Mood: calm, monumental, quiet.
```

**Shot 2, Ooghduyne skylights**
```
Shot: triangular ceiling panels with glowing skylights over a green pool.
Details: skylight glow breathes slightly, light ripples on the water, no other motion.
Camera: slow camera zoom in towards the centre skylight.
Mood: warm, hushed.
```

**Shot 3, Aquamar radial ceiling**
```
Shot: white radial stretch ceiling with linear light bars over a leisure pool, blue slide at right.
Details: water surface moves gently, light bars steady, no people.
Camera: slow camera pan up from the pool to the ceiling centre.
Mood: clean, bright, silent.
```

**Shot 4, De Schelp floating panel**
```
Shot: floating white ceiling panel with an LED edge line above swimming lanes.
Details: LED line stays crisp, lane water ripples softly, glass wall at left.
Camera: slow camera pullback revealing the whole panel.
Mood: precise, modern.
```

**Shot 5, De Rooi Pannen vault**
```
Shot: white gothic vaulted stretch ceiling over a quiet office with an oval table.
Details: soft daylight from the left windows, dust motes faint, nothing else moves.
Camera: slow camera tilt up from the table into the vault.
Mood: heritage meets calm work.
```

**Shot 6, Xelion light ceiling**
```
Shot: printed backlit ceiling and wall showing a mountain scene, LED lines framing a dark lounge.
Details: the backlight breathes very slightly, LED lines steady, blue and white.
Camera: slow camera zoom in towards the printed panel.
Mood: cinematic, cool.
```

**Shot 7, De Kuyper waves**
```
Shot: wavy backlit white ceiling over a deep purple tasting room with a bamboo stair.
Details: light pools on the ceiling shift slowly, magenta glow on the bar, no people.
Camera: fixed lens, static camera, only the light moves.
Mood: dramatic, luxurious.
```

**Shot 8, PwC atrium**
```
Shot: white stretch ceiling over a green-carpet office atrium with a white stair and hanging plants.
Details: plants sway barely, daylight steady.
Camera: slow camera pan down from the ceiling to the stair.
Mood: fresh, professional.
```

## Step 5. Cut the loop (CapCut, lesson 47)

- Order: 1, 5, 3, 6, 4, 8, 2, 7. Pools never back to back; light shot in the middle; drama last, then loop to 1.
- Trim each clip to its cleanest 1.5 to 2 s (skip the first 0.3 s where Kling settles). Total 12 to 15 s.
- Transitions: 0.4 s cross dissolve. No zoom transitions, no flashes.
- Colour: one shared LUT, slightly warm, nothing saturated. No text, no logo, no music (the web version is muted).
- Last frame dissolves into the first frame so the loop hides its seam.

## Step 6. Export for the web

| Item | Spec |
|---|---|
| Master | 1920×1080, 24 fps, ProRes or H.264 high, keep in `data/` (gitignored) |
| `hero.mp4` | H.264, 1920×1080, CRF 28, no audio track, ≤8 MB |
| `hero.webm` | VP9 or AV1, same size, ≤6 MB |
| `hero-poster.jpg` | first frame, 1920×1080, quality 80, ≤250 KB |
| `hero-mobile.mp4` | 960×540, ≤3 MB (served under 768 px) |

Hand all four to S-1. The page plays muted, autoplay, loop, `playsinline`, poster first; under `prefers-reduced-motion`
only the poster shows (L6).

## Higgsfield cost note

Kaushik runs Higgsfield from his own account; there is no Higgsfield key in `.env.local`. If we ever automate: Python
`higgsfield-client`, `HF_KEY`, model `kling-video/v2.1/pro/image-to-video` (`api_docs/video_gen/higgsfield/`). Not needed now.
