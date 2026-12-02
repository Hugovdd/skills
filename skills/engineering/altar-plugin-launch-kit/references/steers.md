# Hugo's steers for plug-in launch material

Each rule is something Hugo asked for or corrected, with the reason he gave and where he said it. Newer rules win where two pull apart. Add to this file in the same change as the work that taught it.

Sources are Claude Code transcripts under `~/.claude/projects/`. Short names used below:

- **bot**: `-Users-hugo--orca-bots-altar-mbp/dbf0b6d0-...jsonl`, the Altar MBP bot chat that built Chromatic Distortion (tickets #1319-#1329, docs PR #1336, page PR #1337), and its Orca item comments.
- **glass**: `-Users-hugo-Desktop---GitHub-altar-react/dd618bf7-...jsonl`, the Glass page rebuild.
- **grain**: `-Users-hugo-Desktop---GitHub-altar-react/793f262e-...jsonl`, the Grain ship, docs and page.
- **opal**: `-Users-hugo-Desktop---GitHub-altar-react/0a1b93db-...jsonl`, the Opal and LightSweep promos.
- **main**: other sessions in `-Users-hugo-Desktop---GitHub-altar-react/`, found by date.

## The page is a product page

1. **The H1 is the product name** ("Altar Chromatic Distortion"); the what-it-does line is the subhead under it. *Why:* with the job as the title, the Chromatic Distortion page "looks more like an article than a product page". The template now does this for every plug-in. (bot, 2026-12-02 00:40)
2. **Sell the effect itself, not the setup.** Not how to do it in After Effects or that it follows the shape: the look, its features, and visual proof of each. *Why:* the first Glass pages were "more about how to do it within After Effects". (glass, 2026-11-17 07:17)
3. **Every feature gets a visual.** A short loop or a still per claim; the controls panel shown as it looks on the layer; "works on anything with alpha" shown, not listed. *Why:* "It will need to have visual examples." (glass, 2026-11-17 07:17) Text with nothing visual is "hard to digest". (main, 2026-10-08 11:01)

## Copy

4. **Sell the outcome in broad, plain claims.** It looks great, it is the best of its kind, your work looks sick, it takes your work to the next level, it adds the detail. *Why:* "Most people don't know what that means" about samples, light spectrums or multi-frame rendering; "their work needs to look sick". (bot item 4, 2026-12-02 01:10)
5. **Technical detail goes low on the page**: Good to know, the comparison table, the docs. Never in the subhead, hook or feature titles. *Why:* same note; "the details can be further down the page or in the table". (bot item 4, 2026-12-02 01:10)
6. **Few subheads, fewer and bigger statements.** Cut text rather than keep it all. *Why:* round 3 "too many subtitles now as we're trying to keep all the text on the page, and it's just confusing". (bot item 4, 2026-12-02 01:10)
7. **Clever copy has a hierarchy.** Wordplay lives in the H2s and the opening line only. Feature titles are the plain name of the thing (Frost, Rim Light, Dispersion), with no subtext: the visual explains it. *Why:* "slightly too much clever copy". (glass, 2026-11-17 07:59)
8. **World-class, creative copy is the bar**: one-liners, puns, play on words, Apple and Raycast as the reference. Give options for the lines that matter. *Why:* asked for repeatedly (main, 2026-10-28 09:03; glass, 2026-11-17 07:17; main, 2026-11-15 05:56 "a few options for clever world-class marketing copy").
9. **Short titles, simple pages, Raycast as the site reference.** Don't sell what users assume (undo, "makes real edits"). *Why:* users "assume they can undo regardless, so it shouldn't be presented as a feature". (main, 2026-10-08 10:36, 11:01)
10. **Copy goes through the copy skills and an SEO/AEO pass** before Hugo sees it. *Why:* "has this gone through our marketing copy skill or any SEO audit?" (main, 2026-11-06 06:12)
11. **Write as Hugo**: British spelling, direct, one idea per sentence, plain dash, never an em dash. (global rules; `~/VOICE.md`)

## Claims and comparisons

12. **No comparison rows that make Altar look worse.** "Other hosts" came out. Keep the page honest by putting real limits in Worth knowing instead. *Why:* "it makes us look worse". (bot, 2026-12-02 00:40)
13. **Claim only what Altar has.** Borrow structure and language from competitor pages, never their features. Missing features (presets, Mocha) are not table rows; they are honest lines in Worth knowing. *Why:* "make sure we only include features we have" (main, 2026-10-28 08:25); presets dropped from the Chromatic Distortion table until the preset browser (#1349) ships (bot, 2026-12-02 01:02).
14. **Comparisons are rich, visual and built for search** (SEO and AEO), against the competitors and against building it by hand. *Why:* asked for "rich visual competitors comparisons with SEO and AEO optimisations". (main, 2026-11-06 07:02) Ticks centre in their cells. (glass, 2026-11-17 07:59)
15. **Offer by plan.** "Free download" only for a free plug-in; a Pro plug-in offers the trial. Grain is free; Gradient, LightSweep, Opal and Chromatic Distortion are Pro. *Why:* (main, 2026-11-21 13:30; bot, 2026-12-02 02:53) The template renders the offer from `plan`, so set `plan: pro` in frontmatter.

## Demos

16. **Demos fit the plug-in's genre, researched fresh every time.** Grain on indie film, Glass on Apple-style UI animation, Chromatic Distortion on fast music-video cuts. Keep the strongest existing demos and add genre ones. *Why:* the Chromatic Distortion loops "seem very catered to our glass plugin". (bot, 2026-12-02 00:40)
17. **Photographic effects get gorgeous footage, not stages.** For Grain: before/after stills with a draggable divider, and a moody, high-contrast 3-5 s indie film with a few shots, generated in Higgsfield. *Why:* Hugo's redirect mid-build, replacing per-control loops. (grain, 2026-11-20 02:56 summary)
18. **The effect must read at page size.** Hugo judges strength on the page, not at 1:1: the first two Grain stills had too little, the third too much. Captions state the real settings, and copy that says "a preset and nothing else" must stay true after tweaks. (grain, 2026-11-20 04:09)
19. **Get close and get creative.** Material bigger than the frame, recognisable objects (a counter, a chrome button), macro moments. *Why:* "I think that's what makes it look so nice." (opal, 2026-11-06 10:23)
20. **Generated b-roll shares one motion style**: slow motion, low shutter, light flares, so a set reads as one. (main, 2026-10-12 13:46) Generations go through the Higgsfield MCP, Seedance 2.5 for video. (main, 2026-10-25 00:28, 2026-10-27 01:31)
21. **UI demos are animated, not screen-recorded**, using recreated AE-like UI that can be reused across videos. (main, 2026-10-02 14:16)

## Example material and docs

22. **Example comps come from a reference when Hugo gives one**: three distinct variations of it, then a softer or sparser pass if asked, and reverse-engineer the reference's settings into Altar units. *Why:* "I just want to use them as examples of things that can be done with this plugin." (bot, 2026-12-01 11:32, 11:51, 12:12)
23. **Docs sit closest to the product; marketing can be less literal.** The same animation can serve both. (main, 2026-10-12 09:07)
24. **Docs and the marketing page are part of done.** Hugo has had to ask for them after the build each time. (main, 2026-11-06 05:01; grain, 2026-11-20 02:18; main, 2026-11-27 13:58)
25. **Hugo reviews a live preview before merge**, with the copy decisions numbered so he can answer by number. (bot, 2026-12-02 00:26; 2026-12-02 05:41 asked for Artifacts as that preview)
