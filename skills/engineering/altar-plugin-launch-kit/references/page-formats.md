# Page formats

The repo is the source of truth for the formats. Read these on `origin/main` before drafting; this file only says which to read and what the house order is.

- Frontmatter schemas: `apps/web/src/content.config.ts` (`plugins` and `docs` collections).
- Marketing template: `apps/web/src/pages/plugins/[slug].astro`. It renders `name` as the H1, `title` as the subhead, `description` under it, the Download button, the offer line from `plan`, and the frontmatter `video`/`poster` as the top film. The MDX body follows.
- MDX components: `apps/web/src/components/mdx/` (`Loop`, `Figure`, `Wipe`, `EffectControls`, `FeatureMatrix`, `Faq`). `altar-plugin-page` step 7 covers their props.
- Reference builds: `content/plugins/chromatic-distortion.mdx` for the current copy rules (round 3, December 2026), `grain.mdx` for photographic demos with `Wipe`. Docs: `content/docs/plugins/chromatic-distortion.mdx` (with recipes) and `grain.mdx`.

## Marketing page

```mdx
---
name: Altar <Name>
plan: pro            # omit for free
title: <the outcome, in the artist's words>
metaTitle: <search phrase, max 52 chars>
description: <one or two outcome sentences, max 160 chars>
order: <hub order>
poster: <slug>-poster.webp
video: <slug>.mp4
visibility: private-preview
---

{/* Media sources: Drive paths and build scripts. Research: docs/designs/altar-<slug>-marketing.md. */}
```

Then, in order:

1. One hook line about the result.
2. The body hero loop, then its H2 (the one place besides the hook for wordplay).
3. The feature grid: `<Loop>` plus a plain H3 per job, no subtext.
4. "Works on" or "Bend it with anything": what the effect can take as input.
5. How to do it in After Effects, three steps, plus one line on asking an AI app through Altar Bridge.
6. `<EffectControls>` at defaults, linking the manual.
7. `<FeatureMatrix>` vs competitors, then vs building it by hand, with the sources line and the `/feedback/` link.
8. Coming from <competitor>, when there is an obvious one to switch from.
9. Good to know (the spec line and technical selling points), then Worth knowing (honest limits).
10. Questions (`<Faq>`), written for search.
11. Version history, when the plug-in has dated releases.

Keep the H2 count low: the Chromatic Distortion page has seven before the tables.

## Docs page

```mdx
---
title: Altar <Name>
nav: Altar <Name>
description: Every control in Altar <Name>, <what it is>, with <recipes, conversions> and how an AI app drives it.
order: <docs order>
keywords: [<search terms, competitor names>]
visibility: private-preview
---
```

Sections, in order: one-line what it is; Where to find it; Set it up; Controls (every control, default, range, units; groups as nested lists); Presets when they exist; Recipes; Coming from <competitor>; Rendering (bit depth, MFR, GPU, determinism); Driving it from an AI app (the Operations and the `get_guide` topic). Docs describe the product exactly; caveats found in testing go in.

## Example material plan

One table per kind, in the preview's Demo tab:

| Kind | Name | What it shows | Exact values | Where it lives | Tried in AE |
| --- | --- | --- | --- | --- | --- |
| Recipe | Super 8 home movie | ... | Preset 8mm, Amount 40% | docs Recipes | yes / not yet |
| Example comp | ... | ... | ... | Drive `Product AE Files/Altar <Name>/examples/<set> v01/` | ... |
| Preset | ... | ... | ... | built-in presets (#1339 format) | ... |

- **Recipes** are a few layers and one set of values at 1920 x 1080. Try each once in AE before it ships; a recipe that only works in some conditions says so (the Chromatic Distortion rainbow smear needs lines closer than the Softness).
- **Example comps** live on Drive, never in git, built through the Altar MCP in the AE slot, saved as new versions (`v01`, `v02`), with a contact sheet beside them.
- **Presets** use the preset format from #1339 once it lands; until then, record them as recipes and as AE animation presets.
