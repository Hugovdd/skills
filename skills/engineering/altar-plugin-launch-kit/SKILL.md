---
name: altar-plugin-launch-kit
description: Produce the launch kit for an Altar plug-in once it builds - marketing page, docs page, demo direction (including when new Higgsfield clips beat existing footage) and the example material plan (comps, presets, recipes) - previewed as one Artifact for Hugo before any altar-react PR. Use when a plug-in is built or about to ship and needs its page, docs, demos or launch copy, or to audit a shipped plug-in page against Hugo's rules; not for researching how to build the plug-in (altar-research-tool).
---

# Launch an Altar plug-in

The pipeline is `altar-research-tool` (how to build it) → build tickets → **this skill** (what to say and show) → altar-react's own `altar-plugin-page` skill (AE feature loops, encoding, wiring, verify, PR). This skill owns direction, copy and the preview. Hugo approves the preview before anything lands in altar-react, and approves every Higgsfield spend before it happens.

Read [steers](references/steers.md) before step 1, every run. It is Hugo's accumulated direction with the reason and source for each rule; the copy, the demos and the preview all answer to it.

## Inputs

Start from whatever exists, newest first:

- **Shipped code**: `plugins/<slug>/` in `~/Desktop/+/GitHub/altar-react` (read `origin/main`, the local checkout lags), its README status line and `package.json` `ship` flag.
- **Build issue**: the parent ticket (`gh issue view <n> --comments`) and `docs/designs/altar-<slug>.md`.
- **Research handoff**: `~/Desktop/+/GitHub/jsxer-hugo/scratch/<product>/` (survey, reference spec, handoff).
- **Existing pages**: `apps/web/src/content/plugins/<slug>.mdx` and `content/docs/plugins/<slug>.mdx`. When they exist this is an **audit** run: the preview shows the shipped page next to the proposed one.

Read-only in altar-react until Hugo approves. Work in your scratchpad.

## 1. Ground truth

Build the **fact sheet**: product name, slug, plan (free or pro, from `docs/designs/business-model.md` and the content `plan` field), every control with default and range (design doc, docs page, `get_guide <slug>` on the Altar MCP), the spec line (bit depth, MFR, GPU, hosts, OS; `altar-plugin-page` step 1 lists the source flags), and the honest limits. Done when every fact the copy will use has a source next to it, and anything unsettled is a `TODO(#issue)`, never a guess.

## 2. Demo direction

Pick the **genre** this effect lives in and plan every demo inside it. Follow [demo direction](references/demo-direction.md): research how the category is sold, list the hero and 4-6 grid demos as jobs the effect does, and choose a source for each: existing Altar footage, an AE build, or a new Higgsfield generation. Done when each demo has a one-line reason it fits the genre and a named source, and every Higgsfield line carries the model, a prompt draft, a credit estimate and "needs Hugo's OK".

## 3. Example material plan

Plan what ships alongside the page: example comps on Drive, presets, and docs recipes. Format and rules are in [page formats](references/page-formats.md#example-material-plan). Done when every recipe has exact values and a note of whether it was tried in AE, and every example comp names its Drive path and what it proves.

## 4. Copy

Draft both pages in the house format ([page formats](references/page-formats.md)): the marketing MDX and the docs MDX, ready to drop into the repo. Then:

1. Run `review-marketing-copy` on the marketing draft as a full review; apply what survives the steers.
2. Run `unslop` on every line of final copy, both pages.
3. Check the steers one by one against the draft and note any you broke on purpose.

Done when the **copy sheet** exists: headline and subhead options (3 each, one recommended), the hook, every section title, the numbered decisions Hugo should check, and in an audit run a shipped-vs-proposed table with the reason for each change.

## 5. Preview

Build one Artifact with tabs: Marketing page, Docs, Copy sheet, Demo and examples. It must look like the live site, not a mock-up. Render it with `assets/render_preview.py` as [preview artifact](references/preview-artifact.md) describes; the Grain dry run in `assets/examples/grain/` is the reference build. Publish it and give Hugo the link. Done when every tab renders at 375 px and 1280 px, every image or loop resolves, and the copy in the preview is character-for-character the MDX you drafted.

## 6. Review rounds

Hugo's notes come back by number, quote or screenshot. Apply them, republish to the same Artifact URL, and list what changed. When a note is general (it would apply to the next plug-in too), add it to [steers](references/steers.md) with its reason, date and source in the same change. Rounds end when Hugo approves the preview.

## 7. Hand off to the build

Only after approval:

1. Generate any approved Higgsfield media (drafts first, see demo direction), then build the loops and wire the page with altar-react's `altar-plugin-page` skill from its loop step on: your genre and demo list replace its genre research, your copy replaces its copy step.
2. Open the PRs with `create-altar-pr`: docs and marketing page as separate PRs, as with #1336 and #1337. Both stay `private-preview` until the plug-in ships.
3. If a steer changed how pages are built (layout, components, the template), make the same change in `altar-plugin-page` inside that PR, so the two skills agree.

## 8. Lesson

Append one entry to [lessons](references/lessons.md): the plug-in, the genre, what Hugo changed in review and why, Higgsfield spend, and what the next run should do differently. A lesson that is really a rule moves to steers.
