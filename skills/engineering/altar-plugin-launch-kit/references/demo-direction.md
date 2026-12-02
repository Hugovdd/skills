# Demo direction

How to choose what the page shows, and where each demo comes from.

## Find the genre

The genre is the kind of work where artists reach for this effect. Look at how the category is sold before deciding:

- Competitor product pages and demo films (Boris FX, Maxon Red Giant, Video Copilot, aescripts top sellers).
- Template packs and their previews (VideoHive, Envato Elements, Motion Array): the titles name the job ("glitch transitions", "film grain overlays").
- Tutorials from motion designers people follow.

Write down the shots that sell it, then name the genre in a few words. Known genres:

| Plug-in | Genre | Demo shape |
| --- | --- | --- |
| Grain | Indie film | Before/after stills with a wipe, a 3-5 s moody night film |
| Glass | Apple-style UI animation | Per-feature 4 s loops on a branded stage |
| Chromatic Distortion | Music-video cuts and title hits | A hit on every cut, title hits, neon, light leaks, beat drops on footage |
| Opal, LightSweep | Premium type and objects | Macro on material bigger than the frame, counters, chrome buttons |

Plan a body hero plus 4-6 grid demos, each a **job** ("a hit on every cut", "title hits"), never a control name. Keep strong demos from an earlier pass when they still fit.

## Choose a source per demo

Three sources, cheapest first:

1. **Existing Altar footage** on Drive (`Projects/Altar/Product AE Files/Plug-in Promos/<Name>/Footage`, renders under `Renders/`). The Grain promo film (night petrol station, courtyard, kitchen, motel pool, night drive) is already reused by Chromatic Distortion. Owned, free, ready.
2. **An AE build**: abstract stages, type, UI, shapes. Best for effects that work on graphics (Glass, Opal, Gradient, Text Box); the `_Promo Kit/*.jsx` helpers build them (see `altar-plugin-page`).
3. **New Higgsfield generations**: photographic subjects the library lacks.

Use only footage Altar owns or has a documented licence for. No stock unless the repo documents the licence.

### When new Higgsfield clips win

Recommend new clips when at least one holds, and say which:

- **The effect only reads on photographic material** (grain, chroma on cuts, motion blur, depth, lens looks) and the library has no shot in the genre.
- **The page would look like another plug-in's page**: the same footage already carries two or more pages.
- **The effect needs a specific subject to read**: skin and faces for grain, neon and highlights for chroma, fast lateral motion for motion blur, layered depth for depth effects, hard edges and contrast for refraction.
- **Hugo supplied a reference** whose look needs footage we don't have.

Stay with existing footage or AE when the shots already fit the genre, when the effect is graphic, or when the gain is small next to the spend.

Always generate **clean plates**: no grain, no chromatic aberration, no lens effects baked in, because the real Altar effect goes on top in AE. Say so in the prompt. A set shares one world and one motion style (steer 20).

### Writing the prompts

- Video shots: `cinema-director-v3` (Seedance spine). For an AE edit built around generations, follow `ae-genai-edit` (keyframe-first, 480p drafts, contact-sheet review).
- Stills and keyframes: `banana-pro-director-30` or `scenecraft-v1` for locations; `character-builder` when a recurring person matters.
- Avoid brands, logos and real people: the generator rejects them as `ip_detected` (not charged).

### Cost, and asking first

Every generation waits for Hugo's OK. Put the plan in the preview's Demo tab: shot, model, prompt draft, credits. Check `balance` and `estimate_*_cost` on the Higgsfield MCP for live prices; the Grain run (2026-11-20) paid:

| Item | Model and settings | Credits |
| --- | --- | --- |
| Still | `gpt_image_2_6`, quality high, 2k, 16:9 | 2.75 each |
| Film draft | `seedance_2_5` t2v, 480p, 5 s | 15 |
| Film final | finalize at 1080p with `draft_job_id` (pass `prompt` and `mode` again) | 80 |

A page's worth (4-8 stills, two drafts, one final) is roughly 120-150 credits. Draft at 480p, review a contact sheet, and finalize only the take Hugo picks.

## Encode with the effect in mind

Fine-detail effects fight compression: the first Grain film encode was 61 MB and the default WebM smeared the grain. Compare crops of the encode against the render before shipping, and use `encode-loops.sh` from `altar-plugin-page` as the starting point.
