# ai_img_vid_lessons, what to read for the SPANdesign hero video

> This folder is a whole-project copy Kaushik dropped in on 01-09-2026. Most of it is about avatars, UGC ads, TikTok and
> an unrelated product PRD. Only the files below matter for the hero video. Everything else stays untouched, ignore it.
> The walkthrough that uses these is [`../hero_video_walkthrough.md`](../hero_video_walkthrough.md).

## Read, in this order

| File | Use it for |
|---|---|
| `AI_image_and_video_lessons/11_how_to_write_prompts.md` | The prompt skeleton: purpose, role, format, style, constraints. Every prompt in the walkthrough follows it. |
| `AI_image_and_video_lessons/13_Cinematography-PDF.md` | Shot and lighting vocabulary (wide, low angle, symmetrical, warm, natural). |
| `AI_image_and_video_lessons/35_Modern_Cinematic_Glossary.pdf.md` | Longer glossary for the same vocabulary. |
| `AI_image_and_video_lessons/25_Upscaling_to_4k_with_Nanobanana_PRO.md` | Upscale BEFORE animating. The upscale prompt template is here. |
| `AI_image_and_video_lessons/26_Changing_The_Lighting_Of_Photos_Instantly.md` | Higgsfield Relight: fix flat interior photos before animating. |
| `lessons/nanobanana_pro_guide.md` | Camera shots, angles and movement keywords for image edits with a reference image. |
| `lessons/kling_video_guide.md` | Camera movement keywords for image-to-video (fixed lens, slow push in, pan, orbit, crane). |
| `AI_image_and_video_lessons/33_KlingCameraPDF.pdf.md`, `34_Kling_AI.md`, `36_Kling_3.0_UPDATE_2026.md`, `37_Kling_Motion_Control.md` | Kling image-to-video specifics; Kling 2.1 Pro is available inside Higgsfield. |
| `AI_image_and_video_lessons/38_Google_Veo_3.md` | Veo as the alternative video model when Kling drifts. |
| `AI_image_and_video_lessons/40_Higgsfield_AI.md` | Higgsfield notes (mostly voice, skip that part for a muted loop). |
| `AI_image_and_video_lessons/54_AI_Video_Creation_Workflow.md` | The prompt → image → upscale → animate → edit order. |
| `AI_image_and_video_lessons/46_Video_Editing.md`, `47_Mastering_Capcut.md` | Trimming the 5 s clips into one 10 to 15 s loop. |
| `api_docs/video_gen/higgsfield/overview.md`, `videos_from_images.md`, `current_lib.md` | Higgsfield API if we ever automate the runs (Python `higgsfield-client`, `HF_KEY`). Not needed for the manual walkthrough. |
| `api_docs/image_gen/google_nano/nanobananapro_api.md` | Nano Banana Pro API, same reason. |

## Ignore for this job

`prd/`, `cast_refs/`, `reference_app/`, `ref_logo/` (that logo is not SPANdesign's), `fonts/`, `canvas_e2e_mockup/`,
`api_docs/voice_gen`, `api_docs/llm`, `api_docs/world_cosistency`, and lessons 20 to 24, 41, 48 to 51, 58 to 126.
