# Product Requirements Document

**Version:** 1.0
**Date:** 2026-04-11
**Status:** Draft
**Author:** BuLoop IO Team

---

## Table of Contents

1. [Glossary & Custom Terminology](#1-glossary--custom-terminology)
2. [Product Overview](#2-product-overview)
3. [Feature Specifications](#3-feature-specifications)
4. [Prompt Bank](#4-prompt-bank)
5. [Direction Style Schemas](#5-direction-style-schemas)
6. [Technical Architecture](#6-technical-architecture)
7. [UI/UX Flow](#7-uiux-flow)
8. [Non-Functional Requirements](#8-non-functional-requirements)
9. [Phased Delivery Plan](#9-phased-delivery-plan)
10. [Open Questions & Risks](#10-open-questions--risks)
11. [Appendices](#11-appendices)

---

## 1. Glossary & Custom Terminology

This app uses custom terminology to create a distinct brand identity. These terms replace generic AI/creator jargon and must be used consistently throughout the product.

### Proposed Naming Options

**App Name (pick one):**

| Option | Rationale |
|--------|-----------|
| **CastReel** | "Cast" (characters you create) + "Reel" (short-form video). Implies casting actors for content. |
| **FrameCast** | "Frame" (visual composition) + "Cast" (your characters). Cinematic feel. |
| **ReelForge** | "Reel" (content format) + "Forge" (crafting with precision). Implies building something powerful. |
| **Storycast** | "Story" (narrative-driven content) + "Cast" (your characters). Storytelling-first positioning. |
| **Castloop** | "Cast" (characters) + "Loop" (continuous content creation cycle). Ties back to BuLoop brand. |

**In-App Terminology:**

| Generic Term | Custom Term | Definition |
|--------------|-------------|------------|
| AI Influencer / Character | **Cast Member** | A reusable AI-generated persona with locked visual identity and voice |
| Direction Style / Template | **Blueprint** | A pre-built video structure defining scenes, camera work, pacing, and character slots |
| Element / Asset | **Prop** | Any reusable visual element (background, object, clothing) used across content |
| Video Project | **Production** | A single content creation session from Blueprint selection to final video |
| Scene | **Shot** | One segment of a Production with its own visual, audio, and narrative purpose |
| Storyboard / Script | **Screenplay** | The AI-generated narrative breakdown of a Production |
| Final Video | **Reel** | The finished, stitched, downloadable video output |
| User's Character Library | **Cast Library** | The user's collection of saved Cast Members |
| Voice Profile | **Voice Print** | A locked voice definition (accent, tone, pacing, personality) attached to a Cast Member |
| Credits | **Tokens** | The currency used to perform generation actions |

---

## 2. Product Overview

### 2.1 Vision Statement

A platform that empowers creators to produce cinematic, engagement-maximizing short-form video content at scale. This is NOT an AI tool — it is a content amplification engine that handles the entire production pipeline, from character creation to final video export. Creators focus on their message; the platform handles the craft.

The core value proposition: what currently requires 8+ tools (ChatGPT + Nanobanana PRO + Kling + ElevenLabs + Canva + Gigapixel + CapCut + Pixabay), deep prompting expertise, and hours of manual work — this platform consolidates into a single guided workflow that produces professional results in minutes.

### 2.2 Problem Statement

Content creation at scale is the bottleneck for influence. Specifically:

1. **Tool fragmentation** — Creating one short-form video requires bouncing between 8+ tools, each with its own learning curve, pricing, and workflow.
2. **Consistency is nearly impossible** — Maintaining character appearance, voice, and style across dozens of posts requires copy-pasting locked prompts, managing reference images manually, and constant vigilance.
3. **Expertise barrier** — Professional-quality AI content requires knowledge of cinematography (lens types, lighting, composition), prompt engineering (realism stacks, negative prompts), and audio production (voice locking, lip-sync). Most creators lack this expertise.
4. **Time cost** — Even skilled creators spend 2-4 hours per short-form video when orchestrating multiple tools manually.

### 2.3 Target Users (Prioritized)

| Priority | User Segment | MVP Fit |
|----------|-------------|---------|
| **P0** | AI influencer creators — building and running fictional social media personas | MVP launch |
| P1 | UGC ad creators — producing product content for brands | V2 |
| P2 | Brand content teams — internal marketing teams creating campaign assets | V3 |
| P3 | Agencies — managing multiple creator accounts at scale | V4 |

### 2.4 Success Metrics

| Metric | Target | Measurement |
|--------|--------|-------------|
| Time to first Reel | < 15 minutes from signup | Instrumented funnel |
| Cast Member consistency score | > 0.92 visual similarity across 10+ Shots | Embedding cosine similarity |
| Voice consistency | Same ElevenLabs voice ID across all Shots | System-enforced |
| Week-1 user retention | 40% | Analytics |
| Free-to-paid conversion | 5% within first session | Billing events |
| Productions completed per user/week | > 3 | Usage analytics |

### 2.5 Competitive Landscape

| Competitor | What They Do | Our Advantage |
|-----------|-------------|---------------|
| Kling AI | Video generation from images/text | We own the full pipeline — character consistency, voice, screenplay, stitching. Kling is one step in our pipeline. |
| Higgsfield | AI video + avatar creation | We go beyond generation — Blueprints provide narrative structure, not just visual output. |
| HeyGen | Talking head videos | Limited to talking heads. We support multiple video formats and cinematic quality. |
| Nanobanana PRO | Character-consistent image generation | Image generation is one step. We integrate it into a full video production workflow. |

**Our moat:** No competitor owns the full loop from Cast Member creation through screenplay to final stitched Reel with synchronized lip-sync audio. We do.

---

## 3. Feature Specifications

### 3.1 Authentication & User Management

**Description:** Standard auth flow with social login priority.

**User Stories:**
- US-3.1.1: As a new user, I want to sign up with Google or email so I can start creating quickly.
- US-3.1.2: As a returning user, I want to log in and see my dashboard with recent Productions and Cast Members.

**Specification:**
- Auth methods: Google OAuth 2.0, email/password
- JWT-based session management with refresh tokens
- Password reset via email
- User profile: display name, avatar, email, tier, Token balance

**Admin Panel (Basic):**
- User management: view users, disable accounts, view usage stats
- Usage analytics: total Productions, Tokens consumed, active users, generation counts by type
- Managed via authenticated admin routes, not a separate app

---

### 3.2 Cast Member Creation

**Description:** Users create AI-generated characters with locked visual identity. Each Cast Member maintains perfect visual consistency across all Productions.

**User Stories:**
- US-3.2.1: As a creator, I want to describe my character in plain English so the system generates their look without me writing complex prompts.
- US-3.2.2: As a creator, I want to upload reference images so the AI clones that exact look.
- US-3.2.3: As a creator, I want my Cast Member to look identical across every Shot, clothing change, and camera angle.
- US-3.2.4: As a creator, I want to edit my Cast Member's description after creation and regenerate their look.
- US-3.2.5: As a creator, I want to create multiple Cast Members and use different ones across Productions.

**Specification:**

*Inputs:*
- Natural language description (free text): age, gender, ethnicity, body type, facial features, hair, style, personality/vibe
- Reference images (optional): up to 4 images, JPEG/PNG, max 10MB each. Used for visual cloning.
- Name: display name for the Cast Member

*Processing:*
1. LLM expands the natural language description into a detailed generation prompt using the **8-Layer Realism Stack** (see Appendix A). The user never sees or manages this complexity.
2. System auto-appends photorealism triggers, camera/lens language, lighting directives, texture/detail requirements, color/tone control, composition rules, grain/quality settings, and negative prompts.
3. If reference images are provided, they are uploaded as reference inputs to the image generation model for visual cloning (following the reference image locking workflow from `resources/AI_image_and_video_lessons/20_Beginner_Workflow_For_Avatars.md`).
4. System generates 4 initial preview images of the Cast Member in different angles/poses.
5. User selects the best image as the **Master Reference** — this image is locked and included in every future generation call for this Cast Member.

*Output: Cast Member Card*
- Name
- User's original description
- System-generated expanded prompt (stored, not shown to user)
- Master Reference image (S3 URL)
- Additional reference images (S3 URLs)
- Visual embedding vector (for consistency verification)
- Creation timestamp

*Acceptance Criteria:*
- Generated images pass the "subconscious test" — visible pores, natural imperfections, realistic lighting
- Same Cast Member generates visually consistent face across 10+ different scene prompts (cosine similarity > 0.92)
- Reference image upload produces generations that closely match the uploaded face

*Edge Cases:*
- Low-quality reference image → system warns and suggests minimum resolution (1024x1024)
- Contradictory description → LLM resolves and explains choices in a note
- User wants to change appearance mid-Production → generates new Cast Member Card; old one preserved

---

### 3.3 Voice Print Creation

**Description:** Each Cast Member gets a locked voice definition. The Voice Print ensures vocal consistency across all Shots using the voice locking formula.

**User Stories:**
- US-3.3.1: As a creator, I want to define my Cast Member's voice by choosing accent, tone, pacing, and personality so it sounds consistent.
- US-3.3.2: As a creator, I want to preview the voice before committing.
- US-3.3.3: As a creator, I want to clone a voice from an audio sample.
- US-3.3.4: As a creator, I want the same voice used automatically across all Shots.

**Specification:**

*Inputs (structured mode):*
- Accent: dropdown (Australian, American, British, Irish, French, Italian, etc.)
- Tone: dropdown from 16 pre-built templates (see Appendix B):
  - Conversational, Confident, Energetic, Casual, Storytelling, Calm/Thoughtful, Persuasive, Professional, Dramatic, Curious/Analytical, Friendly/Warm, Sarcastic/Playful, Authority/Leader, Reflective/Emotional, Conversational Story Mode, Fast Social Media Style
- Pacing: slider (slow / medium / fast)
- Personality trait: free text (e.g., "bit of vocal rasp", "warm smile in voice")

*Inputs (clone mode):*
- Audio sample upload: 5-30 seconds, clear speech, minimal background noise
- ElevenLabs voice cloning API to create a custom voice ID

*Processing:*
1. System composes the **Voice Blueprint string** by combining all inputs into a locked formula:
   `"[accent], [tone template], [pacing], [personality trait]"`
   Example: `"light Australian accent, relaxed and confident, medium pace, bit of vocal rasp"`
2. This exact string is copy-pasted verbatim into every voiceover generation call — never modified between Shots.
3. Voice preview: generates a 5-second sample using a standard test line.

*Output: Voice Print Card*
- Voice Blueprint string (locked)
- ElevenLabs voice ID (for cloned voices)
- Accent, tone, pacing, personality selections
- Preview audio URL (S3)
- Linked Cast Member ID

*Acceptance Criteria:*
- Voice sounds consistent across all Shots in a Production
- Preview accurately represents final output quality
- Cloned voice matches source audio characteristics

---

### 3.4 Blueprint Templates (Direction Styles)

**Description:** Pre-built video structures that define the narrative arc, Shot count, timing, camera work, lighting, and Cast Member slots. Three Blueprints ship at launch. Users cannot create custom Blueprints in MVP (de-scoped).

**User Stories:**
- US-3.4.1: As a creator, I want to pick a video style template so I don't have to plan Shots manually.
- US-3.4.2: As a creator, I want to see a preview of each Blueprint before choosing.
- US-3.4.3: As a creator, I want each Blueprint to tell me exactly how many Cast Members are needed and what role they play.

**Launch Blueprints:**

#### Blueprint 1: UGC Selfie / Talking Head
- **Format:** 1-3 Shots, 15-45 seconds
- **Cast Member Slots:** 1 (primary speaker)
- **Narrative Arc:** Hook → Message → CTA
- **Visual Style:** Smartphone selfie quality, natural lighting, authentic environments
- **Best For:** Personal brand content, product reviews, opinion pieces

#### Blueprint 2: Problem → Solution (Product Ad)
- **Format:** 3-4 Shots, 15-30 seconds
- **Cast Member Slots:** 1 (primary subject)
- **Narrative Arc:** Pain Point → Product Reveal → Transformation → Social Proof
- **Visual Style:** Lighting shifts from harsh/muted to bright/warm, fast cuts
- **Best For:** Product ads, UGC ads, brand promotions

#### Blueprint 3: Day-in-the-Life Lifestyle
- **Format:** 4-6 Shots, 30-60 seconds
- **Cast Member Slots:** 1-2 (primary + optional secondary)
- **Narrative Arc:** Morning → Routine → Transition → Main Moment → Evening → CTA
- **Visual Style:** Montage editing, lighting progresses through day, warm tones
- **Best For:** Lifestyle content, brand integration, aspirational posts

Full JSON schemas for each Blueprint are in [Section 5](#5-direction-style-schemas).

---

### 3.5 Scene-by-Scene Production Pipeline

**Description:** The core product experience. A multi-step, user-guided pipeline that takes a selected Blueprint + assigned Cast Members through the full content creation workflow. Each step generates output, lets the user review/edit, and proceed or regenerate.

**User Stories:**
- US-3.5.1: As a creator, I want to see all my Shots laid out as a storyboard so I understand the full video before generating.
- US-3.5.2: As a creator, I want to pick between 2 generated images per Shot so I get the best result.
- US-3.5.3: As a creator, I want to regenerate any single step without losing progress on other steps.
- US-3.5.4: As a creator, I want to be notified when heavy tasks (video gen, lip-sync, stitching) are done so I can browse the app while waiting.
- US-3.5.5: As a creator, I want to edit the AI-generated screenplay before images are created.

**Pipeline Steps (State Machine):**

```
TEMPLATE_SELECTED
    → CHARACTERS_ASSIGNED
        → SCREENPLAY_GENERATED → SCREENPLAY_APPROVED
            → IMAGE_PROMPTS_GENERATED → IMAGE_PROMPTS_APPROVED
                → IMAGES_GENERATED → IMAGES_SELECTED (per Shot)
                    → VIDEO_PROMPTS_GENERATED → VIDEO_PROMPTS_APPROVED
                        → VIDEOS_GENERATED (per Shot)
                            → VO_PROMPTS_GENERATED → VO_PROMPTS_APPROVED
                                → VOICEOVER_GENERATED (per Shot)
                                    → LIPSYNC_APPLIED (per Shot)
                                        → STITCHING_IN_PROGRESS
                                            → FINAL_REEL_READY
                                                → DOWNLOADED
```

**Transitions:**
- Every `*_GENERATED` state has two outbound paths:
  - → `*_APPROVED` (user approves)
  - → `*_GENERATED` (user regenerates — costs Tokens)
- `IMAGES_GENERATED` produces 2 options per Shot → user picks 1 → `IMAGES_SELECTED`
- Any approved state can revert to its generation state (user changes mind — costs Tokens)

**Step-by-Step Detail:**

#### Step A: Blueprint Selection + Cast Member Assignment
1. User selects a Blueprint from the 3 available.
2. System shows Cast Member slot requirements (e.g., "This Blueprint needs 1 primary speaker").
3. User assigns existing Cast Members to slots OR creates new Cast Members inline.
4. User enters a **topic/theme** in natural language (e.g., "morning coffee routine promoting Brand X cold brew").

#### Step B: Screenplay Generation
1. System sends to LLM: Blueprint schema + Cast Member descriptions + user's topic/theme.
2. LLM returns structured Screenplay:
   ```json
   {
     "theme": "string",
     "topic": "string",
     "hook": "string (the opening line/moment)",
     "shots": [
       {
         "shot_number": 1,
         "name": "Hook",
         "script_text": "string (what the Cast Member says/does)",
         "visual_description": "string (what the viewer sees)",
         "duration_seconds": 3,
         "emotional_beat": "curiosity",
         "cast_members_present": ["primary"]
       }
     ]
   }
   ```
3. User reviews the full Screenplay on a dedicated page.
4. User can edit any field inline (script text, visual description, timing).
5. Regeneration: full Screenplay or individual Shot.

#### Step C: Image Prompt Generation
1. For each Shot, system auto-composes the image prompt by combining:
   - Cast Member's expanded base prompt (from Cast Member Card)
   - Shot's visual description (from Screenplay)
   - Blueprint's camera/lighting/style hints for this Shot position
   - 8-Layer Realism Stack (auto-appended, see Appendix A)
   - Negative prompts (auto-appended)
2. User sees the composed prompt and can edit.
3. See [Section 4.1](#41-image-generation-prompts) for gold-standard prompt examples.

#### Step D: Image Generation
1. 2 images generated per Shot (user picks the best one).
2. Cast Member's Master Reference image included in every generation call for consistency.
3. All Shots fire in parallel (async).
4. User reviews image pairs per Shot and selects one.
5. Regeneration available per Shot (costs Tokens).

#### Step E: Video Prompt Generation
1. For each Shot, system composes video prompt:
   - Selected image as start frame
   - Camera movement from Blueprint schema (e.g., "slow push-in", "handheld micro-shake")
   - Motion description from Screenplay
   - Duration from Blueprint
2. User reviews and can edit.
3. See [Section 4.2](#42-video-generation-prompts) for prompt structure.

#### Step F: Video Generation
1. Async background task — heavy compute.
2. One video clip per Shot (3-10 seconds each, per Kling/Veo capabilities).
3. User gets notification when complete.
4. Regeneration per Shot available.

#### Step G: Voiceover Prompt Generation
1. For each Shot that has dialogue/narration, system composes voiceover text:
   - Script text from Screenplay, formatted with "..." pauses and punctuation for natural delivery (per voice lessons: frequent punctuation gives the prompt rhythm)
   - Voice Blueprint from Voice Print Card appended to every call
2. User reviews delivery text and can edit for pacing/emphasis.
3. See [Section 4.3](#43-voiceover-prompts) for prompt structure.

#### Step H: Voiceover Generation
1. ElevenLabs TTS API call per Shot.
2. Locked voice ID from Voice Print Card — same voice across all Shots.
3. User previews audio per Shot before proceeding.
4. Regeneration per Shot available.

#### Step I: Lip-Sync Application
1. For each Shot with voiceover, lip-sync is applied to the video clip.
2. Video clip + voiceover audio → lip-synced video.
3. Background task, notification on complete.

#### Step J: Stitching
1. All Shot clips combined in sequence.
2. Cross-Shot timing adjustments applied.
3. Background music added (if Blueprint includes it).
4. Background task, notification on complete.

#### Step K: Final Review + Download
1. User previews the complete Reel.
2. Download options: 1080p, 30fps, 9:16, H.264 MP4.
3. Watermark applied if free tier.
4. Reel saved to user's Content Library.

---

### 3.6 Token System (Credits)

**Description:** All generation actions consume Tokens. Tokens are the platform currency.

**Token Costs (placeholder — to be finalized based on API cost modeling):**

| Action | Token Cost |
|--------|-----------|
| Screenplay generation (full) | 1 |
| Screenplay Shot regeneration | 1 |
| Image prompt generation (per Production) | 1 |
| Image generation (per image, 2 per Shot) | 2 |
| Video prompt generation (per Production) | 1 |
| Video generation (per clip) | 5 |
| Voiceover prompt generation (per Production) | 1 |
| Voiceover generation (per Shot) | 2 |
| Lip-sync (per Shot) | 3 |
| Final stitch | 2 |
| Cast Member creation (4 preview images) | 4 |
| Voice Print preview | 1 |

**Example: Full Production cost estimate (3-Shot Blueprint):**
- Screenplay: 1
- Image prompts: 1
- Images: 6 (2 per Shot x 3 Shots)
- Video prompts: 1
- Videos: 15 (5 per Shot x 3 Shots)
- VO prompts: 1
- Voiceover: 6 (2 per Shot x 3 Shots)
- Lip-sync: 9 (3 per Shot x 3 Shots)
- Stitch: 2
- **Total: ~42 Tokens** (without regeneration)

**Tiers:**

| Tier | Tokens/Month | Watermark | Price |
|------|-------------|-----------|-------|
| Free | 50 | Yes | $0 |
| Pro | 500 | No | TBD |
| Scale | 2000 | No | TBD |

**Implementation:**
- Tokens tracked server-side, atomic decrement before job dispatch.
- Insufficient Tokens → block action, show upgrade prompt.
- Failed generation due to system error → auto-refund Tokens.
- Token transaction history log per user.
- Regeneration is unlimited as long as user has Tokens.

---

### 3.7 User Profile & Content Library

**User Stories:**
- US-3.7.1: As a creator, I want all my Cast Members, Voice Prints, and Productions saved so I can return to them.
- US-3.7.2: As a creator, I want to browse my generated assets organized by Production.
- US-3.7.3: As a creator, I want to reuse a Cast Member across multiple Productions.

**Specification:**
- **Cast Library:** All Cast Members with their Master Reference images, descriptions, and Voice Prints.
- **Production History:** All Productions with current pipeline state, generated assets, and final Reels.
- **Asset Organization:** `/{user_id}/productions/{production_id}/shots/{shot_number}/{asset_type}/`
- Cast Members and Voice Prints are user-level (reusable across Productions).
- Productions are project-level.

**Storage:**
- All generated assets stored in S3 (or equivalent cloud storage).
- Signed URLs for asset access (time-limited, secure).
- Retention: free tier assets deleted after 30 days of inactivity; paid tier assets retained indefinitely.

---

### 3.8 Background Processing & Notifications

**Specification:**
- Heavy tasks (image gen, video gen, lip-sync, stitching) run as async background jobs.
- Job queue: Redis-backed task queue (Celery or Bull equivalent).
- Real-time status updates via WebSocket (SSE fallback).
- In-app notification bell + optional browser push notifications.
- User can navigate away from the Production pipeline page and return to see progress.
- Job states: `queued → processing → completed → failed`
- Failed jobs: auto-retry once, then refund Tokens and notify user.

---

## 4. Prompt Bank

This section contains gold-standard example prompts for every generation type in the pipeline. These examples serve as templates and quality benchmarks for the Prompt Engine. Every prompt generated by the system should aspire to this level of detail and specificity.

**Critical principle from lessons:** Professional AI content succeeds by making imperfections and realistic details visible, NOT by making everything perfect and polished. The "subconscious test" — when something is too smooth and too perfect, people instantly clock it as fake.

### 4.1 Image Generation Prompts

#### 4.1.1 Template Structure

Every image prompt follows this composition:

```
[SUBJECT DESCRIPTION]
+ [CAMERA & LENS SPECIFICATION]
+ [LIGHTING SETUP]
+ [SKIN/TEXTURE REALISM DETAILS]
+ [COLOR & TONE]
+ [COMPOSITION & FRAMING]
+ [ENVIRONMENT/BACKGROUND]
+ [MOOD & QUALITY DIRECTIVES]
+ [NEGATIVE PROMPTS]
```

#### 4.1.2 Gold-Standard Example: UGC Selfie (Talking Head Blueprint, Shot 1)

**What a good output looks like:** An image indistinguishable from a real iPhone selfie. Visible skin pores, natural redness, slight imperfections. The viewer should not be able to tell this is AI-generated. Natural smartphone perspective with slight wide-angle distortion. Authentic environment (bedroom, bathroom, car) visible but blurred. Expression is mid-action, not posed.

```
A realistic handheld mirror selfie of a trendy, attractive, tanned influencer young woman
in a modern bathroom, framed from mid-torso to top of head, captured in real time with a
front-facing smartphone camera. She stands slightly angled with her left shoulder forward,
arm extended toward the mirror, holding the phone naturally at face level. Calm, neutral
expression with softly parted lips, no smile.

Shot on a smartphone rear camera around 26-28mm equivalent, eye-level perspective,
natural arm-length distance. Soft, warm indoor bathroom lighting from overhead recessed
lights, even illumination with gentle highlights on cheekbones and nose, minimal shadows,
neutral white balance.

Preserve authentic high-quality skin texture with visible pores, natural blush, subtle
redness and imperfections — no smoothing, no filters, no artificial glow. Dark brown
shoulder-length hair worn loose with soft waves, natural volume, slight middle part,
a few flyaways. Defined dark eyebrows, natural makeup look.

Wearing a fitted black sleeveless top and black bottoms, black leather shoulder bag with
gold hardware on the left shoulder, gold bangle bracelet on the right wrist, small dangling
earrings, minimal jewelry. Fine-line tattoos visible on the left arm.

Clean bathroom background with white walls, doorway visible behind her, towel hanging on
a rack, light gray tiled floor. Background softly out of focus. Sharp focus on face.
High resolution, candid, believable smartphone photography with no retouching.

Negative prompts: No cartoon, no anime, no CGI, no plastic skin, no over-smoothing,
no glamour lighting, no artificial glow, no studio backdrop, no fake bokeh, no Instagram
filter look, no distorted face, no warped eyes.
```

#### 4.1.3 Gold-Standard Example: Product Ad (Problem→Solution Blueprint, Shot 2)

**What a good output looks like:** A hero product shot with soft, professional lighting. The product is clearly visible at eye level. The Cast Member interacts with the product naturally — holding, touching, demonstrating. Lighting shifts to warmer, brighter tones compared to the "problem" Shot. The mood is aspirational but authentic.

```
Ultra-realistic cinematic close-up of a beautiful young woman in her late 20s, holding a
sleek skincare bottle at eye level with both hands, examining it with genuine curiosity.
Shot on a full-frame mirrorless camera with a 50mm lens at f/1.8, creating natural
shallow depth of field.

Soft, directional window light from the left creating gentle highlights across her
cheekbones, nose bridge, and the product surface. Warm color temperature (3500K).
Subtle rim light from behind for separation. Product packaging catches light with
natural reflections — not overly glossy.

Her skin is extremely detailed and natural — visible pores across the T-zone, subtle
freckles, faint redness around the cheeks, natural oil sheen on forehead. No beauty
retouching. Her expression is genuine curiosity mixed with pleasant surprise — eyebrows
slightly raised, lips softly parted. Mid-moment, not posed.

Background is a clean, modern bathroom with marble countertop and plants, softly blurred.
Color grading: warm, inviting, slightly golden highlights. The product packaging is
tack-sharp. Cinematic quality, editorial lifestyle photography.

9:16 vertical framing optimized for TikTok/Reels.

Negative prompts: No cartoon, no CGI, no plastic skin, no beauty filter, no cold lighting,
no harsh shadows, no stock photo pose, no over-saturated colors.
```

#### 4.1.4 Gold-Standard Example: Lifestyle (Day-in-the-Life Blueprint, Shot 1 — Morning)

**What a good output looks like:** An intimate bedroom moment. Soft morning light filtering through curtains. The Cast Member looks natural and unposed — just woken up, slightly messy hair, no makeup, authentic "first moment of the day" energy. The environment feels lived-in and real.

```
Ultra-realistic close-up portrait of a young woman in her early 20s, just waking up in
bed, captured in a candid, unposed moment. She lies on white bedding with her head on a
pillow, one hand near her face, eyes half-open with a sleepy, gentle expression. Messy
blonde hair spread naturally across the pillow with flyaway strands catching the light.

Shot on a full-frame camera with an 85mm portrait lens at f/2.0, shallow depth of field.
Soft natural morning light filtering through sheer white curtains from the right, creating
warm golden highlights across her face and shoulders. Light wraps gently around her features
with soft shadow falloff on the pillow side. Color temperature: warm 4000K morning light.

Skin is completely natural — visible pores, slight pillow marks on cheek, natural redness
from sleep, no makeup, no retouching. Slight puffiness under eyes from just waking.
Lips are dry and natural. Baby hairs visible along the hairline.

White linen bedding with natural wrinkles and folds. Bedside table barely visible with a
glass of water and phone. Bedroom has warm wood tones and soft neutral colors, all blurred
in background.

Mood: intimate, peaceful, authentic morning. Feels like a candid phone photo taken by
a partner. 9:16 vertical framing.

Negative prompts: No makeup, no styled hair, no posed expression, no studio lighting,
no smooth skin, no glamour aesthetic, no bright colors, no CGI, no cartoon.
```

#### 4.1.5 Gold-Standard Example: Cinematic Athletic Shot

**What a good output looks like:** A dynamic, editorial-quality image with professional lighting and specific camera language. Sports photography level quality with authentic physical details (sweat, muscle tension, focused expression).

```
Ultra-realistic cinematic close-up portrait of a female CrossFit athlete in her early 30s,
captured immediately after an intense workout in a raw, unposed moment. Camera at eye level,
slightly to her right at a 3/4 angle, focusing on her face from ear to past nose.

Her skin displays authentic exertion response — visible beads of sweat across forehead,
temples, and upper lip. Skin is flushed with deep blotchy redness across cheeks, neck,
and upper chest — the patchy redness of real effort. Pores visibly dilated, olive
Mediterranean complexion showing through the flush. Realistic imperfections: faded acne
scars on left cheek, small mole near jawline. Fine vellus hair catching light and holding
tiny sweat droplets.

Harsh overhead fluorescent gym lighting mixed with natural daylight from industrial windows.
Multiple catchlights in eyes, unflattering cross-shadows, greenish color cast on skin.
Shot on Sony A7R V with 90mm f/2.8 at f/2.8, full-frame, shallow depth of field.

Background: blurred industrial CrossFit gym — out-of-focus pull-up rigs, stacked bumper
plates, rubber flooring. Hexagonal bokeh from overhead tube lights.

Color grading: natural — greenish fluorescent cast uncorrected, realistic exertion redness.
Mood: raw, powerful, authentic. Feels like behind-the-scenes from a fitness documentary.

8K, extreme realism, true-to-life textures, no stylization.

Negative prompts: No cartoon, no plastic skin, no smoothing, no beauty lighting, no glamour
fitness aesthetic, no perfect makeup, no dry skin, no posed expression, no ring light.
```

---

### 4.2 Video Generation Prompts

#### 4.2.1 Template Structure (Kling O1/3.0 Omni Compatible)

Video prompts follow the Kling prompt structure:

```
[SUBJECT DESCRIPTION + REFERENCE ELEMENT]
+ [MOVEMENT/ACTION DESCRIPTION]
+ [CAMERA MOVEMENT]
+ [SCENE/ENVIRONMENT]
+ [CINEMATIC LANGUAGE (lighting, style, atmosphere)]
+ [DURATION: Xs]
```

For multi-shot storyboard narration (Kling 3.0 Omni):
```
Shot 1 (Xs): [camera framing]. [subject action]. [dialogue if any].
Shot 2 (Xs): [camera framing]. [subject action]. [dialogue if any].
...
```

#### 4.2.2 Gold-Standard Example: UGC Selfie Video (Single Shot)

**What a good output looks like:** A short video clip that feels like an authentic selfie recording. Subtle natural movements — blinking, micro-expressions, slight head movements. NOT frozen or robotic. The camera perspective matches a handheld smartphone. Duration: 3-5 seconds.

```
Take [@CastMember_Reference] as the start frame.

The woman holds her phone at selfie distance, looking directly into the camera lens.
She begins speaking mid-sentence with natural enthusiasm, slight head tilt to the right,
eyebrows raised. Subtle handheld camera shake — natural smartphone recording feel.
Natural blinking every 2-3 seconds. Micro-expressions shift from curious to excited.
Background remains softly blurred.

Subtle motion: hair moves slightly from indoor air, natural breathing visible in
shoulders. Warm indoor lighting consistent throughout.

Duration: 5s. 9:16 vertical. Cinematic realism, not robotic.
```

#### 4.2.3 Gold-Standard Example: Product Reveal Video (Problem→Solution, Shot 2)

**What a good output looks like:** A smooth, controlled camera movement that reveals the product. The transition from "problem" to "solution" is visible in the lighting shift. The Cast Member's interaction with the product feels natural. Duration: 3-5 seconds.

```
Take [@CastMember_Reference] as the start frame.

Slow push-in camera movement from medium shot to close-up. The woman reaches for a
skincare bottle on the counter, picks it up with her right hand, and holds it near her
face. Her expression shifts from tired/frustrated to curious as she examines the product.

Lighting transitions from cool, flat overhead to warmer side lighting as she picks up
the product — subtle mood shift. Product label is clearly visible and in focus.
Background softly blurs as camera pushes in.

Natural hand movement, realistic grip on bottle. Slight reflection on product packaging.

Duration: 5s. 9:16 vertical. Smooth dolly-in, cinematic product reveal.
```

#### 4.2.4 Gold-Standard Example: Lifestyle Morning Scene Video

**What a good output looks like:** A slow, intimate clip of the Cast Member waking up. Gentle movements — stretching, eyes opening, adjusting to light. Morning light creates a warm, peaceful atmosphere. Duration: 5 seconds.

```
Take [@CastMember_Reference] as the start frame.

The woman slowly opens her eyes, blinks twice against the morning light. She turns
her head slightly on the pillow, a sleepy half-smile forming. Her hand reaches up
to push hair away from her face. Soft morning light intensifies slightly as she
adjusts. Natural breathing visible. Subtle fabric movement as she begins to sit up.

Camera: static or very slow subtle zoom-in. No sudden movements. Intimate, personal
perspective — like waking up next to someone.

Warm golden morning light. Peaceful, gentle motion. Realistic sleepy movements.

Duration: 5s. 9:16 vertical. Cinematic, intimate, lifestyle.
```

#### 4.2.5 Gold-Standard Example: Multi-Shot Storyboard (Kling 3.0 Omni Format)

**What a good output looks like:** A complete multi-shot video with smooth transitions between camera angles and actions. Each shot has specific framing, duration, and action. Dialogue is synchronized with lip movement.

```
@CastMember_Primary as Element.

Shot 1 (2s): Close-up, front view. @CastMember_Primary looks directly into camera with
a knowing smile and says, "Okay so hear me out..."

Shot 2 (3s): Medium shot, slight angle. @CastMember_Primary holds up a product in their
right hand, tilting it toward camera. Natural gesture, relaxed posture. Says, "I found
this last week and I'm obsessed."

Shot 3 (2s): Extreme close-up on the product in hand. Slow rotation showing label.
Warm lighting reflects off packaging. No dialogue.

Shot 4 (3s): Medium close-up, front view. @CastMember_Primary applies/uses the product,
genuine reaction — eyebrows raise, slight nod of approval. Says, "See? I told you.
Game changer."

Shot 5 (2s): Close-up, slight low angle. @CastMember_Primary smiles confidently,
makes eye contact with camera. Says, "Link in bio. You're welcome."

Cinematic handheld feel, warm indoor lighting, 9:16 vertical. Natural pacing between shots.
```

---

### 4.3 Voiceover Prompts

#### 4.3.1 Template Structure

Voiceover prompts combine the delivery text with the Voice Print:

```
[DELIVERY TEXT with punctuation and pauses]
+
[VOICE BLUEPRINT: "accent, tone, pacing, personality"]
```

**Critical rules from lessons:**
- Use "..." for natural breathing pauses
- Add punctuation frequently for rhythm
- Keep dialogue lines SHORT (under 8 seconds per Shot)
- Short sentences help the avatar stay in rhythm
- Language must sound naturally spoken, not scripted

#### 4.3.2 Gold-Standard Example: UGC Hook Delivery

**What a good output sounds like:** Natural, conversational speech with proper emphasis on key words. Pauses feel like natural breathing, not robotic gaps. The accent and personality come through clearly. Pacing matches the energy of the content.

```
Delivery text:
"Okay so... hear me out. I found something last week... and I'm literally obsessed.
Like, I can't stop using it."

Voice Blueprint:
"light Australian accent, relaxed and confident, medium pace, bit of vocal rasp"
```

#### 4.3.3 Gold-Standard Example: Product Ad Narration

**What a good output sounds like:** Confident, persuasive delivery with strategic pauses before key claims. Emphasis on benefit words. Slightly faster pacing than conversational to match ad energy.

```
Delivery text:
"You know that feeling... when nothing works? Yeah. I was there.
Then I tried this... and honestly? Within three days... my skin completely changed.
No filter. No edit. Just... results."

Voice Blueprint:
"subtle American accent, confident persuasive rhythm, medium-fast pace, slight emphasis
on key words with small pauses before statements"
```

#### 4.3.4 Gold-Standard Example: Lifestyle Narration

**What a good output sounds like:** Warm, reflective tone. Slower pacing with longer pauses. Feels like someone sharing a genuine moment, not selling anything. The voice carries emotional authenticity.

```
Delivery text:
"There's something about mornings... when the world is still quiet.
Before the notifications. Before the noise.
Just... this moment. Coffee. Sunlight. Silence.
I started doing this three months ago... and honestly?
It changed everything."

Voice Blueprint:
"light British accent, expressive storytelling cadence, slower pace, voice carries
curiosity and subtle emotional shifts"
```

---

### 4.4 Lip-Sync Prompts

#### 4.4.1 Specification

Lip-sync is applied as a post-processing step, not a prompt-based generation. The system:

1. Takes the generated video clip (from Step F)
2. Takes the generated voiceover audio (from Step H)
3. Applies lip-sync model to synchronize mouth movements with audio

**Quality Requirements:**
- Mouth movements must match phonemes accurately
- Natural jaw movement range — no over-exaggeration
- Micro-expressions (brow movement, eye squinting during emphasis) should be preserved from original video
- No visible artifacts around mouth/jaw area
- Audio-video sync must be within 50ms

**Best Practices (from lessons):**
- Short dialogue lines (under 8 seconds) produce better lip-sync
- Avoid rapid speech — if delivery feels too fast, lip-sync quality drops
- Natural punctuation in voiceover text helps lip-sync timing
- If consistency breaks, ElevenLabs Voice Changer (speech-to-speech) can be used as a backup to re-voice the entire Reel with a consistent voice

---

### 4.5 Screenplay Generation Prompts

#### 4.5.1 Template Structure

The Screenplay generation prompt sent to the LLM follows this structure:

```
You are a viral short-form video screenwriter. Create a screenplay for a [DURATION]-second
[BLUEPRINT_NAME] video about [USER_TOPIC].

BLUEPRINT STRUCTURE:
[Full Blueprint schema with Shot definitions]

CAST MEMBERS:
[Cast Member names and descriptions]

REQUIREMENTS:
- The first 3 seconds MUST hook the viewer — visually disruptive or emotionally engaging
- Every Shot must have a specific purpose in the narrative arc
- Dialogue must sound naturally spoken, not scripted
- Keep dialogue per Shot under 8 seconds of speech
- Visual descriptions must include specific camera angles, lighting, and composition
- The overall tone should be [BLUEPRINT_MOOD]

OUTPUT FORMAT:
Return a JSON object with theme, topic, hook, and shots array (see schema).
```

#### 4.5.2 Gold-Standard Example: UGC Selfie Screenplay

**Input:** Blueprint = UGC Selfie/Talking Head, Topic = "reviewing a new protein powder", Cast Member = "Sophia, 24, fitness enthusiast, blonde, casual athletic style"

**What a good Screenplay looks like:**

```json
{
  "theme": "Authentic product discovery",
  "topic": "New protein powder review — genuine first impressions",
  "hook": "Direct eye contact with immediate value claim",
  "shots": [
    {
      "shot_number": 1,
      "name": "Hook",
      "script_text": "Okay so... hear me out. I've tried like twenty protein powders this year... and this one? Different.",
      "visual_description": "Ultra-close-up selfie perspective, slightly above eye level. Sophia in her kitchen, post-workout glow, hair in messy ponytail. Natural morning light from window. iPhone front-camera perspective at arm's length. She makes direct eye contact with lens, eyebrows slightly raised.",
      "duration_seconds": 3,
      "emotional_beat": "curiosity + confidence",
      "cast_members_present": ["primary"]
    },
    {
      "shot_number": 2,
      "name": "Product Demo",
      "script_text": "It actually dissolves... like, completely. No chalky chunks. And the taste? I don't even need to mix it with anything.",
      "visual_description": "Medium shot, Sophia holding the protein container in one hand, scooping with the other. Kitchen counter visible. She demonstrates mixing in a clear shaker bottle. Natural overhead kitchen lighting mixed with window light. Casual, unscripted feel.",
      "duration_seconds": 8,
      "emotional_beat": "genuine surprise + demonstration",
      "cast_members_present": ["primary"]
    },
    {
      "shot_number": 3,
      "name": "CTA",
      "script_text": "If you're still drinking the chunky stuff... stop. Link is in my bio. You're welcome.",
      "visual_description": "Close-up selfie again, same perspective as Shot 1. Sophia takes a sip from the shaker, genuine satisfied expression. Direct eye contact, slight smile, confident nod at the end.",
      "duration_seconds": 4,
      "emotional_beat": "confident recommendation",
      "cast_members_present": ["primary"]
    }
  ]
}
```

---

## 5. Direction Style Schemas

### 5.1 Blueprint JSON Schema (Base)

Every Blueprint follows this schema:

```json
{
  "id": "string (kebab-case unique identifier)",
  "name": "string (display name)",
  "description": "string (1-2 sentence description)",
  "category": "string (e.g., 'ugc', 'ad', 'lifestyle')",
  "preview_thumbnail_url": "string (S3 URL)",
  "preview_video_url": "string (S3 URL)",
  "aspect_ratio": "9:16",
  "duration": {
    "min_seconds": "number",
    "max_seconds": "number"
  },
  "shot_count": {
    "min": "number",
    "max": "number"
  },
  "cast_member_slots": [
    {
      "slot_id": "string",
      "role": "string (e.g., 'speaker', 'subject', 'secondary')",
      "required": "boolean",
      "description": "string"
    }
  ],
  "narrative_arc": "string (e.g., 'Hook → Message → CTA')",
  "shots": [
    {
      "shot_number": "number",
      "name": "string",
      "narrative_purpose": "string",
      "duration": {
        "min_seconds": "number",
        "max_seconds": "number"
      },
      "camera": {
        "shot_type": "string (close-up, medium, wide, extreme-close-up)",
        "angle": "string (eye-level, low, high, slightly-above)",
        "lens": "string (26mm, 35mm, 50mm, 85mm)",
        "perspective": "string (selfie, cinematic, documentary)",
        "movement": "string (static, push-in, pull-out, handheld, dolly, pan)"
      },
      "lighting": {
        "type": "string (natural, studio, mixed, practical)",
        "quality": "string (warm, cool, neutral, dramatic)",
        "direction": "string (front, side, back, overhead, window)",
        "notes": "string"
      },
      "visual_style": {
        "realism_level": "string (ultra-photorealistic, cinematic, editorial)",
        "aesthetic": "string (UGC/authentic, commercial, lifestyle, dramatic)",
        "color_grade": "string",
        "grain": "string"
      },
      "audio": {
        "type": "string (voiceover, dialogue, music-only, silent)",
        "pacing": "string",
        "music": "string or null",
        "sfx": "string or null"
      },
      "cast_member_slots_used": ["string (slot_ids)"],
      "prompt_hints": {
        "image_prompt_suffix": "string",
        "video_prompt_suffix": "string",
        "negative_prompts": "string"
      }
    }
  ],
  "editing_notes": {
    "pacing": "string",
    "transitions": "string",
    "platform_target": "string"
  },
  "is_active": "boolean",
  "created_at": "datetime"
}
```

---

### 5.2 Blueprint 1: UGC Selfie / Talking Head

```json
{
  "id": "ugc-selfie-talking-head",
  "name": "UGC Selfie / Talking Head",
  "description": "Direct-to-camera selfie content. Authentic, personal, highest-converting format for product reviews, opinions, and personal brand building.",
  "category": "ugc",
  "aspect_ratio": "9:16",
  "duration": { "min_seconds": 15, "max_seconds": 45 },
  "shot_count": { "min": 1, "max": 3 },
  "cast_member_slots": [
    {
      "slot_id": "primary",
      "role": "speaker",
      "required": true,
      "description": "The main person speaking to camera"
    }
  ],
  "narrative_arc": "Hook → Message/Demo → CTA",
  "shots": [
    {
      "shot_number": 1,
      "name": "Hook",
      "narrative_purpose": "Grab attention in the first 3 seconds with direct eye contact and a compelling opening line",
      "duration": { "min_seconds": 2, "max_seconds": 5 },
      "camera": {
        "shot_type": "close-up",
        "angle": "slightly-above",
        "lens": "26mm",
        "perspective": "selfie",
        "movement": "static with subtle handheld shake"
      },
      "lighting": {
        "type": "natural",
        "quality": "warm",
        "direction": "front or window-side",
        "notes": "Smartphone-quality feel. Ring light or window light. Visible on skin with natural shadows."
      },
      "visual_style": {
        "realism_level": "ultra-photorealistic",
        "aesthetic": "UGC/authentic",
        "color_grade": "warm, natural, slightly muted",
        "grain": "subtle smartphone sensor noise"
      },
      "audio": {
        "type": "voiceover",
        "pacing": "fast hook delivery, confident",
        "music": null,
        "sfx": null
      },
      "cast_member_slots_used": ["primary"],
      "prompt_hints": {
        "image_prompt_suffix": "iPhone front-camera selfie, visible skin pores, natural imperfections, shallow DOF, vertical TikTok composition, arm-length distance, 9:16",
        "video_prompt_suffix": "subtle handheld camera shake, natural blinking every 2-3 seconds, micro-expressions, mid-sentence mouth movement",
        "negative_prompts": "no CGI, no plastic skin, no beauty filter, no over-smoothing, no studio lighting, no posed expression"
      }
    },
    {
      "shot_number": 2,
      "name": "Message / Demo",
      "narrative_purpose": "Deliver the core message, demonstrate product, or share the key insight",
      "duration": { "min_seconds": 8, "max_seconds": 25 },
      "camera": {
        "shot_type": "medium",
        "angle": "eye-level",
        "lens": "26mm",
        "perspective": "selfie",
        "movement": "slight natural movement as person gestures"
      },
      "lighting": {
        "type": "natural",
        "quality": "warm",
        "direction": "front or window-side",
        "notes": "Same lighting as Hook for continuity. Product should be well-lit if present."
      },
      "visual_style": {
        "realism_level": "ultra-photorealistic",
        "aesthetic": "UGC/authentic",
        "color_grade": "warm, natural, slightly muted",
        "grain": "subtle smartphone sensor noise"
      },
      "audio": {
        "type": "voiceover",
        "pacing": "natural conversational, with pauses for emphasis",
        "music": null,
        "sfx": null
      },
      "cast_member_slots_used": ["primary"],
      "prompt_hints": {
        "image_prompt_suffix": "medium shot showing hands and product if applicable, natural gesture mid-frame, authentic environment visible, 9:16",
        "video_prompt_suffix": "natural hand gestures, product interaction if applicable, authentic body language, continuous eye contact with camera",
        "negative_prompts": "no stiff pose, no robotic movement, no perfect symmetry, no studio backdrop"
      }
    },
    {
      "shot_number": 3,
      "name": "CTA",
      "narrative_purpose": "Close with a confident call-to-action or final takeaway",
      "duration": { "min_seconds": 3, "max_seconds": 8 },
      "camera": {
        "shot_type": "close-up",
        "angle": "slightly-above",
        "lens": "26mm",
        "perspective": "selfie",
        "movement": "static"
      },
      "lighting": {
        "type": "natural",
        "quality": "warm",
        "direction": "front",
        "notes": "Same as previous shots for continuity"
      },
      "visual_style": {
        "realism_level": "ultra-photorealistic",
        "aesthetic": "UGC/authentic",
        "color_grade": "warm, natural",
        "grain": "subtle smartphone sensor noise"
      },
      "audio": {
        "type": "voiceover",
        "pacing": "confident, slightly slower for emphasis on CTA",
        "music": null,
        "sfx": null
      },
      "cast_member_slots_used": ["primary"],
      "prompt_hints": {
        "image_prompt_suffix": "confident expression, slight smile, direct eye contact, close framing on face, 9:16",
        "video_prompt_suffix": "confident nod, slight smile forming, direct engagement with viewer",
        "negative_prompts": "no fake smile, no over-excited expression, no abrupt ending"
      }
    }
  ],
  "editing_notes": {
    "pacing": "Fast — first clip under 3 seconds. Hard cuts between shots.",
    "transitions": "Hard cuts only. No fancy transitions. Authenticity over polish.",
    "platform_target": "TikTok, Instagram Reels, YouTube Shorts"
  }
}
```

---

### 5.3 Blueprint 2: Problem → Solution (Product Ad)

```json
{
  "id": "problem-solution-ad",
  "name": "Problem → Solution",
  "description": "Classic advertising framework. Show the pain, reveal the product, demonstrate transformation, close with social proof. Fast-paced with visual storytelling.",
  "category": "ad",
  "aspect_ratio": "9:16",
  "duration": { "min_seconds": 15, "max_seconds": 30 },
  "shot_count": { "min": 3, "max": 4 },
  "cast_member_slots": [
    {
      "slot_id": "primary",
      "role": "subject",
      "required": true,
      "description": "The person experiencing the problem and discovering the solution"
    }
  ],
  "narrative_arc": "Pain Point → Product Reveal → Transformation → Social Proof + CTA",
  "shots": [
    {
      "shot_number": 1,
      "name": "Pain Point Hook",
      "narrative_purpose": "Show the problem viscerally. The viewer should feel the frustration within 2 seconds.",
      "duration": { "min_seconds": 2, "max_seconds": 4 },
      "camera": {
        "shot_type": "close-up",
        "angle": "slightly-low",
        "lens": "35mm",
        "perspective": "cinematic",
        "movement": "static or slight handheld"
      },
      "lighting": {
        "type": "natural",
        "quality": "cool",
        "direction": "overhead",
        "notes": "Harsh, unflattering. Emphasize tiredness, frustration. Muted, slightly desaturated. This is the 'before' state."
      },
      "visual_style": {
        "realism_level": "ultra-photorealistic",
        "aesthetic": "dramatic",
        "color_grade": "cool, desaturated, muted tones",
        "grain": "subtle film grain for mood"
      },
      "audio": {
        "type": "voiceover",
        "pacing": "slow, frustrated, relatable",
        "music": "subtle tension/melancholy undertone",
        "sfx": null
      },
      "cast_member_slots_used": ["primary"],
      "prompt_hints": {
        "image_prompt_suffix": "frustrated expression, tired eyes, harsh overhead lighting creating unflattering shadows, muted color palette, 'before' state, 9:16",
        "video_prompt_suffix": "subtle frustrated gesture — hand on forehead, or looking down, or sighing. Natural, not exaggerated.",
        "negative_prompts": "no smile, no bright colors, no warm lighting, no happy expression"
      }
    },
    {
      "shot_number": 2,
      "name": "Product Reveal",
      "narrative_purpose": "Introduce the product as the solution. The visual mood shifts — lighting warms, colors pop.",
      "duration": { "min_seconds": 3, "max_seconds": 8 },
      "camera": {
        "shot_type": "medium",
        "angle": "eye-level",
        "lens": "50mm",
        "perspective": "cinematic",
        "movement": "slow push-in toward product"
      },
      "lighting": {
        "type": "mixed",
        "quality": "warm",
        "direction": "side with soft fill",
        "notes": "Transition to warmer lighting. Product should be well-lit with subtle rim light. The mood shift is visible."
      },
      "visual_style": {
        "realism_level": "ultra-photorealistic",
        "aesthetic": "commercial",
        "color_grade": "warmer than Shot 1, colors beginning to pop",
        "grain": "clean, less grain than Shot 1"
      },
      "audio": {
        "type": "voiceover",
        "pacing": "curious, building interest",
        "music": "subtle shift to hopeful/uplifting undertone",
        "sfx": null
      },
      "cast_member_slots_used": ["primary"],
      "prompt_hints": {
        "image_prompt_suffix": "person holding or reaching for product, genuine curiosity expression, product label visible, warmer lighting than previous shot, 9:16",
        "video_prompt_suffix": "smooth reach for product, natural grip, examining with interest. Lighting transition visible.",
        "negative_prompts": "no stock photo pose, no overly dramatic reveal, no dark lighting"
      }
    },
    {
      "shot_number": 3,
      "name": "Transformation",
      "narrative_purpose": "Show the result. Before/after visual contrast. The Cast Member is transformed — confident, glowing, satisfied.",
      "duration": { "min_seconds": 5, "max_seconds": 12 },
      "camera": {
        "shot_type": "close-up",
        "angle": "eye-level",
        "lens": "85mm",
        "perspective": "cinematic",
        "movement": "slow dolly around subject or push-in"
      },
      "lighting": {
        "type": "natural",
        "quality": "warm, golden",
        "direction": "side with golden fill",
        "notes": "Full transformation — warm, golden, aspirational. Rim light for separation. This is the 'after' state."
      },
      "visual_style": {
        "realism_level": "ultra-photorealistic",
        "aesthetic": "commercial/editorial",
        "color_grade": "warm, golden highlights, rich contrast, saturated",
        "grain": "minimal, clean"
      },
      "audio": {
        "type": "voiceover",
        "pacing": "confident, satisfied",
        "music": "uplifting, energetic undertone",
        "sfx": null
      },
      "cast_member_slots_used": ["primary"],
      "prompt_hints": {
        "image_prompt_suffix": "confident expression, glowing skin, warm golden lighting, product visible in frame, 'after' transformation state, aspirational, 9:16",
        "video_prompt_suffix": "confident smile forming, touching face/skin/hair showing results, satisfied nod",
        "negative_prompts": "no tired expression, no cool lighting, no muted colors"
      }
    },
    {
      "shot_number": 4,
      "name": "Social Proof + CTA",
      "narrative_purpose": "Close with credibility and urgency. Star rating, testimonial line, or confident endorsement.",
      "duration": { "min_seconds": 2, "max_seconds": 5 },
      "camera": {
        "shot_type": "close-up",
        "angle": "slightly-low",
        "lens": "50mm",
        "perspective": "cinematic",
        "movement": "static"
      },
      "lighting": {
        "type": "natural",
        "quality": "warm",
        "direction": "front, even",
        "notes": "Clean, confident lighting. Same warmth as Shot 3."
      },
      "visual_style": {
        "realism_level": "ultra-photorealistic",
        "aesthetic": "commercial",
        "color_grade": "warm, clean, polished",
        "grain": "minimal"
      },
      "audio": {
        "type": "voiceover",
        "pacing": "confident, direct, slightly slower for emphasis",
        "music": "continuation of uplifting tone, fades at end",
        "sfx": null
      },
      "cast_member_slots_used": ["primary"],
      "prompt_hints": {
        "image_prompt_suffix": "confident direct eye contact, slight knowing smile, product in hand or visible, authority pose, 9:16",
        "video_prompt_suffix": "direct camera engagement, confident nod, product held up briefly",
        "negative_prompts": "no uncertain expression, no looking away, no weak body language"
      }
    }
  ],
  "editing_notes": {
    "pacing": "FAST. 2-3 second cuts maximum. First Shot must be under 3 seconds. Quick montage energy.",
    "transitions": "Hard cuts. Possible jump cut between Shot 1 and 2 for dramatic contrast.",
    "platform_target": "TikTok, Instagram Reels, Paid Social Ads"
  }
}
```

---

### 5.4 Blueprint 3: Day-in-the-Life Lifestyle

```json
{
  "id": "day-in-the-life-lifestyle",
  "name": "Day-in-the-Life",
  "description": "Aspirational lifestyle montage following a Cast Member through their day. Warm, cinematic, relatable. Perfect for brand integration and personal brand building.",
  "category": "lifestyle",
  "aspect_ratio": "9:16",
  "duration": { "min_seconds": 30, "max_seconds": 60 },
  "shot_count": { "min": 4, "max": 6 },
  "cast_member_slots": [
    {
      "slot_id": "primary",
      "role": "subject",
      "required": true,
      "description": "The main person whose day we follow"
    },
    {
      "slot_id": "secondary",
      "role": "secondary",
      "required": false,
      "description": "Optional second person for interaction scenes"
    }
  ],
  "narrative_arc": "Morning → Routine → Transition → Main Moment → Evening → CTA",
  "shots": [
    {
      "shot_number": 1,
      "name": "Morning Moment",
      "narrative_purpose": "Establish intimacy. The viewer enters the Cast Member's private morning world.",
      "duration": { "min_seconds": 3, "max_seconds": 8 },
      "camera": {
        "shot_type": "close-up",
        "angle": "eye-level",
        "lens": "85mm",
        "perspective": "cinematic",
        "movement": "static or very slow zoom-in"
      },
      "lighting": {
        "type": "natural",
        "quality": "warm, soft",
        "direction": "window-side",
        "notes": "Soft morning light through sheer curtains. Golden, dreamy. The kind of light that makes everything look beautiful without trying."
      },
      "visual_style": {
        "realism_level": "ultra-photorealistic",
        "aesthetic": "lifestyle/intimate",
        "color_grade": "warm golden, slightly soft, gentle contrast",
        "grain": "subtle warm grain"
      },
      "audio": {
        "type": "voiceover",
        "pacing": "slow, reflective, intimate",
        "music": "soft ambient lo-fi or acoustic, very low volume",
        "sfx": "subtle morning ambience (birds, distant traffic)"
      },
      "cast_member_slots_used": ["primary"],
      "prompt_hints": {
        "image_prompt_suffix": "bedroom setting, natural morning light, sleepy authentic expression, messy hair, no makeup, white bedding, intimate close-up, 9:16",
        "video_prompt_suffix": "slow eye opening, gentle head turn, peaceful waking movements, soft breathing",
        "negative_prompts": "no makeup, no styled hair, no bright lighting, no alert expression, no studio look"
      }
    },
    {
      "shot_number": 2,
      "name": "Routine Activity",
      "narrative_purpose": "Show the Cast Member in their element — a routine that defines them. Quick, energetic cuts.",
      "duration": { "min_seconds": 5, "max_seconds": 12 },
      "camera": {
        "shot_type": "medium",
        "angle": "eye-level",
        "lens": "35mm",
        "perspective": "cinematic",
        "movement": "handheld follow or tracking shot"
      },
      "lighting": {
        "type": "natural",
        "quality": "neutral to warm",
        "direction": "overhead + window",
        "notes": "Brighter than morning shot. Kitchen or bathroom lighting. Mix of natural and practical lighting."
      },
      "visual_style": {
        "realism_level": "ultra-photorealistic",
        "aesthetic": "lifestyle/authentic",
        "color_grade": "natural, slightly warm, moderate contrast",
        "grain": "minimal"
      },
      "audio": {
        "type": "voiceover",
        "pacing": "natural, conversational",
        "music": "lo-fi beat builds slightly in energy",
        "sfx": "practical sounds (coffee machine, water, movement)"
      },
      "cast_member_slots_used": ["primary"],
      "prompt_hints": {
        "image_prompt_suffix": "kitchen or bathroom setting, mid-action (making coffee, applying skincare), casual outfit, natural lighting, candid moment, 9:16",
        "video_prompt_suffix": "purposeful movement, natural routine actions, quick progression feel",
        "negative_prompts": "no posed moment, no looking at camera, no stiff body language"
      }
    },
    {
      "shot_number": 3,
      "name": "Transition / New Location",
      "narrative_purpose": "Move the story to a new setting. Show the Cast Member in the world — commuting, arriving, walking.",
      "duration": { "min_seconds": 3, "max_seconds": 8 },
      "camera": {
        "shot_type": "medium to wide",
        "angle": "eye-level or slightly-low",
        "lens": "35mm",
        "perspective": "cinematic",
        "movement": "tracking or slow pan"
      },
      "lighting": {
        "type": "natural",
        "quality": "varies by time of day",
        "direction": "environmental",
        "notes": "Outdoor or car lighting. Natural daylight. Slightly brighter and more dynamic than indoor shots."
      },
      "visual_style": {
        "realism_level": "ultra-photorealistic",
        "aesthetic": "lifestyle/cinematic",
        "color_grade": "natural, slightly warm, environment-driven",
        "grain": "subtle"
      },
      "audio": {
        "type": "voiceover",
        "pacing": "natural, transitional",
        "music": "beat continues, slight energy increase",
        "sfx": "environmental (car door, footsteps, city sounds)"
      },
      "cast_member_slots_used": ["primary"],
      "prompt_hints": {
        "image_prompt_suffix": "car interior or outdoor walking shot, casual confidence, natural environment, golden hour preferred, 9:16",
        "video_prompt_suffix": "walking, driving, or transitional movement, environmental interaction",
        "negative_prompts": "no static pose, no indoor setting, no dark lighting"
      }
    },
    {
      "shot_number": 4,
      "name": "Main Content Moment",
      "narrative_purpose": "The highlight of the day. This is where the product/brand/achievement lives. The most polished Shot.",
      "duration": { "min_seconds": 8, "max_seconds": 15 },
      "camera": {
        "shot_type": "medium",
        "angle": "eye-level",
        "lens": "50mm",
        "perspective": "cinematic",
        "movement": "slow dolly or orbital movement"
      },
      "lighting": {
        "type": "natural or mixed",
        "quality": "golden, warm, aspirational",
        "direction": "golden hour side-light or well-lit interior",
        "notes": "Most cinematic lighting of the entire Reel. This is the money shot — lighting should be beautiful."
      },
      "visual_style": {
        "realism_level": "cinematic",
        "aesthetic": "lifestyle/editorial",
        "color_grade": "warm golden, slightly saturated, rich contrast",
        "grain": "cinematic film grain"
      },
      "audio": {
        "type": "voiceover",
        "pacing": "confident, engaged",
        "music": "beat peaks here, most energy",
        "sfx": null
      },
      "cast_member_slots_used": ["primary"],
      "prompt_hints": {
        "image_prompt_suffix": "aspirational moment, product interaction or achievement showcase, golden hour or beautiful lighting, cinematic composition, 9:16",
        "video_prompt_suffix": "confident interaction with product or environment, natural satisfaction expression, cinematic movement",
        "negative_prompts": "no bland lighting, no static framing, no disconnected expression"
      }
    },
    {
      "shot_number": 5,
      "name": "Evening / Reflective",
      "narrative_purpose": "Wind down. Show the Cast Member in a cozy, relaxed state. Create emotional closure.",
      "duration": { "min_seconds": 3, "max_seconds": 8 },
      "camera": {
        "shot_type": "close-up",
        "angle": "eye-level",
        "lens": "85mm",
        "perspective": "cinematic",
        "movement": "static or very slow pull-out"
      },
      "lighting": {
        "type": "practical",
        "quality": "warm, amber",
        "direction": "lamp or candle light",
        "notes": "Soft ambient evening lighting — lamp glow, TV glow, candle light. Warm and cozy. Low contrast."
      },
      "visual_style": {
        "realism_level": "ultra-photorealistic",
        "aesthetic": "lifestyle/intimate",
        "color_grade": "warm amber, low contrast, soft",
        "grain": "subtle warm grain"
      },
      "audio": {
        "type": "voiceover",
        "pacing": "slow, reflective, warm",
        "music": "music softens, returns to calm",
        "sfx": null
      },
      "cast_member_slots_used": ["primary"],
      "prompt_hints": {
        "image_prompt_suffix": "couch or bedroom setting, soft lamp light, relaxed expression, cozy clothing, peaceful mood, 9:16",
        "video_prompt_suffix": "gentle relaxation, settling into comfort, peaceful micro-expressions",
        "negative_prompts": "no harsh lighting, no energetic pose, no bright environment"
      }
    },
    {
      "shot_number": 6,
      "name": "CTA / Close",
      "narrative_purpose": "Direct address to viewer. Soft, genuine call-to-action or closing thought.",
      "duration": { "min_seconds": 3, "max_seconds": 8 },
      "camera": {
        "shot_type": "close-up",
        "angle": "eye-level",
        "lens": "50mm",
        "perspective": "cinematic",
        "movement": "static"
      },
      "lighting": {
        "type": "natural or practical",
        "quality": "warm",
        "direction": "soft front light",
        "notes": "Same warm tone as evening shot. Gentle, inviting."
      },
      "visual_style": {
        "realism_level": "ultra-photorealistic",
        "aesthetic": "lifestyle/authentic",
        "color_grade": "warm, soft",
        "grain": "subtle"
      },
      "audio": {
        "type": "voiceover",
        "pacing": "genuine, soft, inviting",
        "music": "fades to silence or very soft",
        "sfx": null
      },
      "cast_member_slots_used": ["primary"],
      "prompt_hints": {
        "image_prompt_suffix": "direct eye contact, gentle smile, warm inviting expression, soft lighting, intimate framing, 9:16",
        "video_prompt_suffix": "warm eye contact with camera, genuine soft smile, slight nod",
        "negative_prompts": "no hard sell expression, no aggressive CTA energy, no bright lighting"
      }
    }
  ],
  "editing_notes": {
    "pacing": "Montage rhythm. 2-3 second cuts for Shots 2-3, longer holds for Shots 1, 4, 5. Music drives pacing.",
    "transitions": "Mix of hard cuts and subtle dissolves between time-of-day shifts.",
    "platform_target": "TikTok, Instagram Reels"
  }
}
```

---

## 6. Technical Architecture

### 6.1 System Overview

```
┌─────────────────────────────────────────────────────┐
│                    Frontend                          │
│              Next.js + taste-skill                   │
│         (Dark theme, orange accents)                 │
└──────────────────────┬──────────────────────────────┘
                       │ REST API + WebSocket
┌──────────────────────┴──────────────────────────────┐
│                 Backend (FastAPI)                     │
│                                                      │
│  ┌──────────┐  ┌──────────────┐  ┌──────────────┐  │
│  │ Auth     │  │ Production   │  │ Prompt       │  │
│  │ Service  │  │ Service      │  │ Engine       │  │
│  └──────────┘  │ (State       │  │ (LLM +       │  │
│                │  Machine)    │  │  Realism     │  │
│  ┌──────────┐  └──────────────┘  │  Stack)      │  │
│  │ Token    │                    └──────────────┘  │
│  │ Service  │  ┌──────────────┐                    │
│  └──────────┘  │ Notification │  ┌──────────────┐  │
│                │ Service      │  │ Asset        │  │
│  ┌──────────┐  │ (WebSocket)  │  │ Storage      │  │
│  │ Admin    │  └──────────────┘  │ Service (S3) │  │
│  │ Service  │                    └──────────────┘  │
│  └──────────┘                                      │
│                                                      │
│  ┌──────────────────────────────────────────────┐   │
│  │          AI Module Registry                   │   │
│  │  ┌─────────┐ ┌─────────┐ ┌─────────┐        │   │
│  │  │ Image   │ │ Video   │ │ Voice   │        │   │
│  │  │ Gen     │ │ Gen     │ │ Gen     │        │   │
│  │  │ Module  │ │ Module  │ │ Module  │        │   │
│  │  └─────────┘ └─────────┘ └─────────┘        │   │
│  │  ┌─────────┐ ┌─────────┐                    │   │
│  │  │ LipSync │ │ Stitch  │                    │   │
│  │  │ Module  │ │ Module  │                    │   │
│  │  └─────────┘ └─────────┘                    │   │
│  └──────────────────────────────────────────────┘   │
│                                                      │
│  ┌──────────────────────────────────────────────┐   │
│  │              Job Queue (Celery + Redis)        │   │
│  └──────────────────────────────────────────────┘   │
└──────────────────────────────────────────────────────┘
                       │
        ┌──────────────┼──────────────┐
        │              │              │
   PostgreSQL      Redis         S3 / CDN
   (relational)  (cache/queue)  (assets)
```

### 6.2 Tech Stack

| Layer | Technology | Rationale |
|-------|-----------|-----------|
| Frontend | Next.js 14+ (App Router) | SSR, file-based routing, React ecosystem |
| UI Design System | taste-skill (soft-skill variant) | Premium, luxury aesthetic with spring animations |
| Styling | Tailwind CSS + shadcn/ui | Utility-first, customizable component library |
| Backend | Python / FastAPI | Async-native, excellent AI/ML ecosystem, type-safe |
| Database | PostgreSQL | Relational data, JSONB for schemas, battle-tested |
| Cache / Queue | Redis | Session cache, job queue backend, real-time pub/sub |
| Task Queue | Celery | Async job processing with retry, monitoring |
| Object Storage | AWS S3 | Generated assets, reference images, final Reels |
| CDN | AWS CloudFront | Fast asset delivery |
| Auth | NextAuth.js (frontend) + JWT (backend) | Google OAuth + email/password |
| Real-time | WebSocket (FastAPI native) | Job status updates, notifications |

### 6.3 Modular AI Architecture

**This is the critical design requirement.** Every AI capability is wrapped in a Module that implements a standard interface. Swapping providers means changing one config value.

```python
# execution/ai_modules/base.py

from abc import ABC, abstractmethod
from typing import Any
from pydantic import BaseModel

class ModuleInput(BaseModel):
    """Base input for all AI modules."""
    prompt: str
    reference_images: list[str] = []  # S3 URLs
    parameters: dict[str, Any] = {}

class ModuleOutput(BaseModel):
    """Base output for all AI modules."""
    job_id: str
    status: str  # "completed" | "processing" | "failed"
    result_urls: list[str] = []  # S3 URLs of generated assets
    metadata: dict[str, Any] = {}

class JobStatus(BaseModel):
    job_id: str
    status: str
    progress: float = 0.0  # 0.0 to 1.0
    result_urls: list[str] = []
    error: str | None = None

class AIModule(ABC):
    """Base interface all AI modules must implement."""

    @abstractmethod
    async def generate(self, input: ModuleInput) -> ModuleOutput:
        """Run the generation. Returns output or raises."""
        pass

    @abstractmethod
    async def check_status(self, job_id: str) -> JobStatus:
        """Poll status for async jobs."""
        pass

    @abstractmethod
    def estimate_tokens(self, input: ModuleInput) -> int:
        """Return Token cost estimate before execution."""
        pass

    @property
    @abstractmethod
    def provider_name(self) -> str:
        """e.g., 'nanobanana_pro', 'kling_3', 'elevenlabs'"""
        pass

    @property
    @abstractmethod
    def capability(self) -> str:
        """e.g., 'image_generation', 'video_generation', 'voice_generation'"""
        pass
```

**Module Registry & Configuration:**

```yaml
# config/ai_modules.yaml

image_generation:
  active: "nanobanana_pro"
  available:
    - name: "nanobanana_pro"
      module: "execution.ai_modules.image.nanobanana_pro"
    - name: "seedream_5"
      module: "execution.ai_modules.image.seedream"
    - name: "midjourney"
      module: "execution.ai_modules.image.midjourney"

video_generation:
  active: "kling_3_omni"
  available:
    - name: "kling_3_omni"
      module: "execution.ai_modules.video.kling"
    - name: "veo_3_1"
      module: "execution.ai_modules.video.veo"
    - name: "higgsfield"
      module: "execution.ai_modules.video.higgsfield"

voice_generation:
  active: "elevenlabs"
  available:
    - name: "elevenlabs"
      module: "execution.ai_modules.voice.elevenlabs"

lip_sync:
  active: "heygen"
  available:
    - name: "heygen"
      module: "execution.ai_modules.lipsync.heygen"
    - name: "veo_native"
      module: "execution.ai_modules.lipsync.veo_native"

stitching:
  active: "ffmpeg_local"
  available:
    - name: "ffmpeg_local"
      module: "execution.ai_modules.stitch.ffmpeg"
    - name: "cloud_encoder"
      module: "execution.ai_modules.stitch.cloud"

llm:
  active: "claude_opus"
  available:
    - name: "claude_opus"
      module: "execution.ai_modules.llm.claude"
    - name: "gpt4"
      module: "execution.ai_modules.llm.openai"
```

### 6.4 Prompt Engine

The Prompt Engine is the intelligence layer that composes prompts by combining multiple sources:

```
Prompt Engine Composition Stack:
─────────────────────────────────
1. Cast Member expanded base prompt (from Cast Member Card)
2. Shot-specific context (from Blueprint schema: camera, lighting, style)
3. Screenplay visual description (from user-approved Screenplay)
4. 8-Layer Realism Stack (auto-appended, see Appendix A)
5. Camera movement vocabulary (for video prompts)
6. Voice Blueprint (for voiceover prompts, see Appendix B)
7. Negative prompts (always appended)
8. Quality directives (resolution, format, style enforcement)
```

Prompt templates are stored as versioned configs in `config/prompt_templates/`, not hardcoded. When lessons teach new techniques, templates are updated without code changes.

### 6.5 Data Models

```
User
  ├── id: UUID (PK)
  ├── email: string (unique)
  ├── password_hash: string (nullable, for email auth)
  ├── google_id: string (nullable, for OAuth)
  ├── display_name: string
  ├── tier: enum (free, pro, scale)
  ├── token_balance: int
  ├── is_admin: boolean
  ├── created_at: datetime
  └── updated_at: datetime

CastMember
  ├── id: UUID (PK)
  ├── user_id: FK → User
  ├── name: string
  ├── description: text (user's natural language input)
  ├── expanded_prompt: text (system-generated full prompt)
  ├── master_reference_url: string (S3 URL)
  ├── reference_images: JSONB (array of S3 URLs)
  ├── visual_embedding: vector (for consistency checking)
  ├── created_at: datetime
  └── updated_at: datetime

VoicePrint
  ├── id: UUID (PK)
  ├── cast_member_id: FK → CastMember
  ├── accent: string
  ├── tone: string
  ├── pacing: string
  ├── personality_trait: string
  ├── voice_blueprint: text (the locked string)
  ├── elevenlabs_voice_id: string (nullable, for cloned voices)
  ├── preview_audio_url: string (S3)
  └── created_at: datetime

Blueprint
  ├── id: UUID (PK)
  ├── slug: string (unique, kebab-case)
  ├── name: string
  ├── description: text
  ├── category: string
  ├── schema: JSONB (full Blueprint schema)
  ├── preview_thumbnail_url: string (S3)
  ├── preview_video_url: string (S3)
  ├── is_active: boolean
  └── created_at: datetime

Production
  ├── id: UUID (PK)
  ├── user_id: FK → User
  ├── blueprint_id: FK → Blueprint
  ├── name: string
  ├── topic: text (user's theme/topic input)
  ├── state: enum (all pipeline states)
  ├── cast_assignments: JSONB ({ slot_id: cast_member_id })
  ├── created_at: datetime
  └── updated_at: datetime

Screenplay
  ├── id: UUID (PK)
  ├── production_id: FK → Production
  ├── version: int
  ├── theme: string
  ├── hook: text
  ├── full_script: JSONB (array of shot scripts)
  └── is_approved: boolean

Shot
  ├── id: UUID (PK)
  ├── production_id: FK → Production
  ├── shot_number: int
  ├── screenplay_text: text
  ├── visual_description: text
  ├── image_prompt: text
  ├── image_options: JSONB (array of S3 URLs, max 2)
  ├── selected_image_url: string (S3)
  ├── video_prompt: text
  ├── video_url: string (S3)
  ├── voiceover_text: text
  ├── voiceover_url: string (S3)
  ├── lipsynced_video_url: string (S3)
  └── state: enum (per-shot sub-states)

FinalReel
  ├── id: UUID (PK)
  ├── production_id: FK → Production
  ├── video_url: string (S3)
  ├── duration_seconds: float
  ├── resolution: string
  ├── has_watermark: boolean
  └── created_at: datetime

TokenTransaction
  ├── id: UUID (PK)
  ├── user_id: FK → User
  ├── production_id: FK → Production (nullable)
  ├── action: string (e.g., "image_generation")
  ├── amount: int (negative = spend, positive = refund/purchase)
  ├── balance_after: int
  └── created_at: datetime

Job
  ├── id: UUID (PK)
  ├── production_id: FK → Production
  ├── shot_id: FK → Shot (nullable)
  ├── job_type: string (image_gen, video_gen, voiceover, lipsync, stitch)
  ├── status: enum (queued, processing, completed, failed)
  ├── provider: string
  ├── provider_job_id: string (nullable)
  ├── result_url: string (nullable, S3)
  ├── error_message: text (nullable)
  ├── created_at: datetime
  └── completed_at: datetime (nullable)
```

### 6.6 API Design

```
Auth:
  POST   /api/auth/register
  POST   /api/auth/login
  POST   /api/auth/login/google
  POST   /api/auth/refresh
  POST   /api/auth/forgot-password
  GET    /api/auth/me

Cast Members:
  GET    /api/cast-members                         — list user's Cast Members
  POST   /api/cast-members                         — create Cast Member
  GET    /api/cast-members/{id}                     — get detail
  PATCH  /api/cast-members/{id}                     — update
  DELETE /api/cast-members/{id}
  POST   /api/cast-members/{id}/generate-previews   — generate 4 preview images
  POST   /api/cast-members/{id}/set-master          — set Master Reference image

Voice Prints:
  POST   /api/cast-members/{id}/voice-print         — create/update Voice Print
  GET    /api/cast-members/{id}/voice-print
  POST   /api/cast-members/{id}/voice-print/preview  — generate voice preview
  POST   /api/cast-members/{id}/voice-print/clone    — clone from audio upload

Blueprints:
  GET    /api/blueprints                            — list active Blueprints
  GET    /api/blueprints/{slug}                      — get full schema

Productions:
  GET    /api/productions                           — list user's Productions
  POST   /api/productions                           — create (blueprint + cast + topic)
  GET    /api/productions/{id}                       — get with current state
  DELETE /api/productions/{id}

Pipeline (all under /api/productions/{id}/pipeline):
  POST   /screenplay/generate
  PATCH  /screenplay                                — user edits
  POST   /screenplay/approve

  POST   /image-prompts/generate
  PATCH  /shots/{shot_number}/image-prompt           — user edits
  POST   /image-prompts/approve

  POST   /images/generate                           — async: generates 2 per Shot
  POST   /shots/{shot_number}/image/select           — body: { index: 0|1 }
  POST   /shots/{shot_number}/image/regenerate

  POST   /video-prompts/generate
  PATCH  /shots/{shot_number}/video-prompt
  POST   /video-prompts/approve
  POST   /videos/generate                           — async

  POST   /voiceover-prompts/generate
  PATCH  /shots/{shot_number}/voiceover-text
  POST   /voiceover-prompts/approve
  POST   /voiceovers/generate                       — async

  POST   /lipsync/apply                             — async
  POST   /stitch                                    — async
  GET    /final-reel                                — get download URL

Jobs:
  GET    /api/jobs/{id}                             — poll job status

Tokens:
  GET    /api/tokens/balance
  GET    /api/tokens/history
  POST   /api/tokens/purchase

Admin:
  GET    /api/admin/users                           — list users with usage stats
  GET    /api/admin/users/{id}                       — user detail
  PATCH  /api/admin/users/{id}                       — update tier, disable
  GET    /api/admin/analytics                       — usage dashboard data

WebSocket:
  WS     /ws/notifications                          — real-time job status updates
```

---

## 7. UI/UX Flow

### 7.1 Design System

- **Framework:** taste-skill (soft-skill variant) for premium, luxury aesthetic
- **Theme:** Dark mode primary. Deep charcoal backgrounds (#0A0A0A to #1A1A1A)
- **Accent color:** Orange (#FF6B00) for CTAs, active states, progress indicators
- **Typography:** Premium sans-serif (Inter or similar). Clean, modern, readable.
- **Motion:** Spring animations per taste-skill. Micro-interactions on hover, click, state changes.
- **Spacing:** Generous whitespace. Content breathes. Not cluttered.

### 7.2 Page Map

```
1. Login / Signup
     └── Google OAuth or Email/Password

2. Dashboard
     ├── Recent Productions (card grid)
     ├── Cast Library quick-access (horizontal scroll)
     ├── Token balance
     ├── "New Production" CTA (orange)
     └── Notification bell

3. Cast Studio
     ├── Cast Member gallery (card grid)
     ├── "Create Cast Member" CTA
     ├── Cast Member detail view
     │     ├── Master Reference image
     │     ├── Description
     │     ├── Voice Print details
     │     └── Productions using this Cast Member
     └── Cast Member creation flow
           ├── Step 1: Describe or upload reference
           ├── Step 2: Review 4 generated previews
           ├── Step 3: Select Master Reference
           └── Step 4: Create Voice Print

4. Blueprint Selector
     ├── 3 Blueprint cards with preview thumbnails
     ├── Hover: show preview video
     ├── Click: show full details (shots, duration, cast slots)
     └── "Start Production" CTA

5. Production Studio (the main workspace)
     ├── Top bar: Production name, pipeline progress, Token balance
     ├── Left panel: Shot timeline (vertical storyboard thumbnails)
     ├── Center panel: Active Shot workspace
     │     ├── Image preview / Video preview
     │     ├── Prompt editor (collapsible)
     │     └── Action buttons (Generate, Approve, Regenerate)
     ├── Right panel: Asset picker / Gallery
     │     ├── Image options (pick 1 of 2)
     │     └── Generation history
     └── Bottom bar: Pipeline step navigation (← Previous | Next →)

6. Content Library
     ├── All Productions (filterable by status, date)
     ├── All generated Reels (downloadable)
     └── Asset browser (images, videos, audio by Production)

7. Settings
     ├── Account (email, password, display name)
     ├── Billing (Token balance, purchase, transaction history)
     └── Preferences (notification settings)

8. Admin Panel (admin users only)
     ├── User list with search/filter
     ├── User detail (usage stats, tier, actions)
     └── Analytics dashboard (total users, Productions, Tokens consumed)
```

### 7.3 Key Interaction Patterns

1. **Generate → Review → Edit → Approve → Next** — every pipeline step follows this pattern consistently.
2. **Regeneration** — always available, always shows Token cost before confirming ("Regenerate for 2 Tokens?").
3. **Background processing** — heavy tasks show an animated spinner with step description ("Generating video for Shot 2..."). User can navigate away. Notification bell pulses orange when job completes.
4. **Image selection** — 2 images shown side by side per Shot. User clicks to select. Selected image gets an orange border. Non-selected image fades.
5. **Progress indicator** — top bar shows pipeline steps as connected dots: `○─○─●─○─○─○─○─○─○─○─○` (filled = completed, current = highlighted, empty = pending).

---

## 8. Non-Functional Requirements

| Requirement | Target | Notes |
|-------------|--------|-------|
| Image generation latency | < 30 seconds | Depends on provider |
| Video generation latency | < 3 minutes per Shot | Background task |
| Voiceover generation latency | < 10 seconds per Shot | ElevenLabs TTS |
| Lip-sync latency | < 2 minutes per Shot | Background task |
| Stitch latency | < 1 minute | FFmpeg local or cloud |
| Concurrent users | 1,000 | Job queue auto-scales |
| Uptime | 99.5% | Excluding third-party API downtime |
| Security | JWT auth, signed S3 URLs, HTTPS, no PII in logs | OWASP compliance |
| Output spec | 1080p, 30fps, 9:16, H.264 MP4 | Per TikTok optimization guidelines |
| Storage lifecycle | Free tier: 30 days retention. Paid: indefinite. | S3 lifecycle policies |
| API rate limiting | 100 requests/min per user | Prevent abuse |
| Failed job handling | Auto-retry once, then refund Tokens | User notified |
| Export optimization | NOT 4K/60fps — TikTok downgrades quality | Per lesson 94 |

---

## 9. Phased Delivery Plan

### Phase 1: Foundation
- Project scaffolding (Next.js + FastAPI + PostgreSQL + Redis)
- Auth service (Google OAuth + email/password + JWT)
- User model + database migrations
- Token system (balance, transactions, purchase placeholder)
- S3 integration for asset storage
- Job queue infrastructure (Celery + Redis)
- taste-skill integration + base design system

### Phase 2: Cast Members
- Cast Member creation flow (description + reference image upload)
- Prompt Engine — 8-Layer Realism Stack implementation
- Image generation module (first provider integration)
- Cast Member CRUD + Cast Library UI
- Master Reference image selection and locking

### Phase 3: Voice Prints
- Voice Print creation flow (accent, tone, pacing, personality)
- ElevenLabs TTS integration
- Voice cloning from audio upload
- Voice preview generation
- Voice Print linked to Cast Member

### Phase 4: Blueprints
- Blueprint data model + JSON schema loading
- 3 Blueprint templates loaded into database
- Blueprint selector UI with previews
- Blueprint detail view showing Shot breakdown

### Phase 5: Pipeline Core (Screenplay + Images)
- Production creation flow (Blueprint + Cast Members + topic)
- Screenplay generation via LLM
- Screenplay review/edit page
- Image prompt generation (Prompt Engine composition)
- Image generation (2 per Shot, parallel)
- Image selection UI (side-by-side picker)
- Pipeline state machine implementation
- Regeneration flow with Token deduction

### Phase 6: Pipeline Video + Audio
- Video prompt generation
- Video generation module integration
- Voiceover prompt generation (with Voice Blueprint)
- Voiceover generation (ElevenLabs)
- Background processing + WebSocket notifications

### Phase 7: Pipeline Polish
- Lip-sync module integration
- Video stitching (FFmpeg)
- Final Reel assembly + preview
- Download with watermark (free tier)
- Full pipeline end-to-end testing

### Phase 8: UX + Admin
- Content Library (browse past Productions + Reels)
- Notification system (in-app bell + browser push)
- Admin panel (user management + usage analytics)
- Token purchase flow (payment integration placeholder)
- Error handling + empty states + loading states
- Performance optimization

### Phase 9: Launch Prep
- Watermarking system for free tier
- Billing integration (Stripe)
- Rate limiting + abuse prevention
- Security audit
- Beta testing with real users
- Bug fixes + polish

---

## 10. Open Questions & Risks

### Open Questions

| # | Question | Impact | Decision Needed By |
|---|----------|--------|-------------------|
| 1 | Which image generation API at launch? (Nanobanana PRO, Seedream 5, Kling Image) | Phase 2 | Before Phase 2 starts |
| 2 | Which video generation API at launch? (Kling 3.0 Omni, Veo 3.1) | Phase 6 | Before Phase 6 starts |
| 3 | Which lip-sync provider? (HeyGen, Veo 3.1 native, Kling 3.0 native) | Phase 7 | Before Phase 7 starts |
| 4 | Token pricing — needs cost modeling based on API costs per generation | Phase 9 | Before launch |
| 5 | Custom terminology — final names need user approval | Phase 1 | Before Phase 1 starts |
| 6 | App brand name — final selection from proposed options | Phase 1 | Before Phase 1 starts |

### Risks

| Risk | Severity | Mitigation |
|------|----------|------------|
| **API dependency** — if Kling/ElevenLabs change pricing or terms, margins shift | High | Modular architecture allows swapping providers without code changes |
| **Character consistency** — current SOTA still imperfect for edge cases (extreme poses, unusual lighting) | High | Reference image locking + visual embedding similarity checks + quality gates |
| **Generation latency** — video gen can take minutes, affecting user experience | Medium | Async architecture + clear UX expectations + background processing |
| **Cost structure** — each Reel costs multiple API calls across providers | High | Careful Token pricing, batch processing where possible, caching |
| **Lip-sync quality** — current tools can produce artifacts with certain phonemes | Medium | Short dialogue lines (under 8 seconds), ElevenLabs Voice Changer as fallback |
| **Third-party API downtime** — external services can be unreliable | Medium | Health checks, graceful degradation, auto-retry, user notification |
| **Content moderation** — users may generate inappropriate content | Medium | Terms of service + content policy. Future: automated moderation |

---

## 11. Appendices

### Appendix A: 8-Layer Realism Stack

This stack is auto-appended to every image generation prompt. The user never manages it directly.

| Layer | Purpose | Example Keywords |
|-------|---------|-----------------|
| 1. Core Photorealism Triggers | Establish realism baseline | `photorealistic`, `ultra-realistic`, `real-world photography`, `natural imperfections`, `lifelike details` |
| 2. Camera & Lens | Define perspective and optical character | `35mm lens` (natural), `50mm lens` (human eye), `85mm portrait lens` (faces), `shallow depth of field`, `natural bokeh`, `DSLR photography` |
| 3. Lighting | Prevent fantasy/AI glow | `natural light`, `soft window light`, `golden hour sunlight`, `practical lighting`, `realistic shadows`, `subtle rim light` |
| 4. Texture & Detail | Prevent plastic skin | `visible pores` (most important), `fabric grain`, `skin micro-details`, `slight imperfections`, `dust, scratches, wear` |
| 5. Color & Tone | Ground in reality | `natural color grading`, `muted tones`, `earthy color palette`, `cinematic color balance`, `realistic contrast` |
| 6. Composition | Think like photographer | `rule of thirds`, `candid moment`, `unstaged composition`, `natural framing`, `foreground/background separation` |
| 7. Grain & Quality | Add organic texture | `subtle film grain`, `cinematic grain`, `sharp focus`, `clean but not overly polished`, `HDR used lightly` |
| 8. Negative Prompts | Prevent common AI artifacts | `no cartoon`, `no CGI`, `no 3D render`, `no plastic skin`, `no unrealistic lighting`, `no over-smoothed`, `no artificial glow`, `no game engine` |

**Combined Master Example (for reference):**
```
Ultra-realistic cinematic photography captured as if shot on a full-frame professional DSLR
with a 35mm prime lens at f/1.8, using natural midday sunlight filtered through the atmosphere.
The image exhibits authentic optical depth of field with natural lens falloff, subtle background
bokeh, and gentle edge softness. Surfaces show real-world micro-texture including skin pores,
fabric weave, dust, fingerprints, smudges, scratches, and slight wear — nothing looks
airbrushed. Lighting behaves realistically with light wrap, bounce light, and soft ambient
occlusion. Color grading is neutral and photographic with true whites and natural skin tones.
Fine cinematic film grain and sensor noise in the shadows preserve organic realism.
No cartoon, no CGI, no plastic skin, no unrealistic lighting, no over-smoothed.
```

---

### Appendix B: Voice Print Templates

16 pre-built voice tone templates. User selects one and fills in their accent and personality trait.

| Template | Voice Blueprint String |
|----------|----------------------|
| Conversational | `"speaks with a subtle [accent], natural mid-tempo pacing, friendly and relaxed tone. briefly pauses before key words as if thinking. sentences taper off slightly rather than ending sharply."` |
| Confident | `"light [accent], steady deliberate delivery, calm authority in the voice. controlled pacing with clear pauses between statements. never rushed, every phrase lands with intention."` |
| Energetic | `"subtle [accent], fast lively rhythm, enthusiasm rises when emphasizing a point. delivery feels animated and expressive, like someone excitedly sharing a story."` |
| Casual | `"light [accent], loose conversational pace. sounds like talking with a close friend. occasionally breaks sentences, uses natural filler sounds like 'um' or 'like'. tone is relaxed and informal."` |
| Storytelling | `"light [accent], expressive storytelling cadence. pacing varies naturally — slower during description, faster during exciting moments. voice carries curiosity and subtle emotional shifts."` |
| Calm / Thoughtful | `"subtle [accent], slower reflective pace. soft tone with gentle pauses between ideas. sounds like someone carefully choosing their words while explaining something meaningful."` |
| Persuasive | `"light [accent], confident persuasive rhythm. slightly emphasises important words, small pauses before key statements. tone feels convincing and composed."` |
| Professional | `"subtle [accent], clean controlled delivery, medium pace. clear pronunciation with slight pauses between sentences. tone feels polished and articulate."` |
| Dramatic | `"light [accent], deliberate cinematic pacing. longer pauses for tension, emphasis on emotional words. voice carries weight and seriousness."` |
| Curious / Analytical | `"subtle [accent], thoughtful pace with slight hesitation before ideas. tone sounds inquisitive, as if exploring the topic while speaking."` |
| Friendly / Warm | `"light [accent], gentle rhythm, soft welcoming tone. speech flows smoothly with small pauses that feel natural and reassuring."` |
| Sarcastic / Playful | `"subtle [accent], relaxed tempo with slight vocal smirks in the delivery. emphasis shifts unpredictably to highlight humor or irony."` |
| Authority / Leader | `"light [accent], controlled confident cadence. speaks slowly enough to command attention. strong emphasis on decisive words."` |
| Reflective / Emotional | `"subtle [accent], slower pacing with pauses that feel introspective. voice softens during emotional phrases, almost like thinking out loud."` |
| Conversational Story | `"light [accent], casual narrative rhythm. sounds like someone explaining an experience to a friend. sentences occasionally restart mid thought."` |
| Fast Social Media | `"subtle [accent], quick modern pacing, energetic delivery. short bursts of speech with strong emphasis on key words."` |

---

### Appendix C: Camera Movement Vocabulary

Prompt-ready camera movement strings for video generation (from Kling O1/3.0 Omni documentation):

| Movement | Prompt String | Use Case |
|----------|--------------|----------|
| Static | `"camera is completely static, no movement"` | Talking head, close-ups |
| Push-in | `"slow steady push-in toward subject"` | Building intensity, product reveal |
| Pull-out | `"slow pull-out revealing environment"` | Establishing shots, reveals |
| Dolly left/right | `"smooth dolly tracking left/right"` | Following movement |
| Pan left/right | `"gentle horizontal pan left/right"` | Scanning environment |
| Tilt up/down | `"slow tilt upward/downward"` | Revealing height, scale |
| Orbital | `"camera orbits slowly around subject"` | Hero shots, 360 reveal |
| Handheld | `"subtle handheld camera shake, documentary feel"` | Authenticity, UGC feel |
| Crane up | `"camera cranes upward revealing wider scene"` | Dramatic reveals |
| Zoom in | `"slow lens zoom toward subject"` | Focus, intimacy |
| Whip pan | `"fast whip pan transition to new angle"` | Energy, transitions |
| Low angle | `"camera positioned low, angled upward at subject"` | Power, authority |
| High angle | `"camera positioned high, looking down at subject"` | Vulnerability, overview |
| POV | `"first-person point-of-view perspective"` | Immersion |

---

### Appendix D: Platform Optimization Rules

From `resources/AI_image_and_video_lessons/94_TikTok_Secrets_from_pdf.md`:

| Rule | Detail |
|------|--------|
| Export resolution | 1080p (NOT 4K) |
| Frame rate | 30fps (NOT 60fps — TikTok downgrades quality) |
| First 3 seconds | Must show engaging content — hook must be visually disruptive or emotionally engaging |
| Scene cuts | Maximum 4-5 seconds per scene before viewer attention drops |
| Hashtags | Maximum 4 in metadata |
| Watch time | If viewers scroll at 2 seconds, algorithm flags as low-quality |
| Aspect ratio | 9:16 vertical (portrait) |

---

### Appendix E: Reference Lesson Files

These lesson files from `resources/AI_image_and_video_lessons/` inform the Prompt Engine and should be referenced during implementation:

| Lesson | Content | Used For |
|--------|---------|----------|
| `11_how_to_write_prompts.md` | 6-part prompt methodology | Prompt Engine template structure |
| `20_Beginner_Workflow_For_Avatars.md` | Character creation workflow | Cast Member creation flow |
| `23_Prompt_Bank.md` | 50+ categorized prompt examples | Image prompt templates |
| `33_KlingCameraPDF.pdf.md` | Camera movement vocabulary | Video prompt composition |
| `39_Kling_Omni_Video_Editor.md` | Kling O1/3.0 Omni capabilities & prompt structures | Video generation module |
| `41_Consistent_Character_Voices_in_Veo_3.1.md` | Voice locking formula & 16 templates | Voice Print system |
| `53_8_Step_Workflow.md` | Simplified production pipeline | Pipeline design reference |
| `54_AI_Video_Creation_Workflow.md` | Full 8-step production workflow | End-to-end pipeline design |
| `72_Creating_More_Realistic_Avatars.md` | 8-layer photorealism stack | Realism Stack implementation |
| `94_TikTok_Secrets_from_pdf.md` | Platform optimization rules | Export settings & UX guidelines |

---

*End of PRD*
