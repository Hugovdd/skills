# Preview artifact

One Artifact per plug-in, republished to the same URL every review round. It shows the drafts exactly as the site will, so Hugo reviews the real page and not a description of it.

## Build it

1. Put the drafts in one scratchpad folder: `<slug>.mdx` (marketing), `<slug>-docs.mdx`, `copy-sheet.html`, `demos.html`. In an audit run add the shipped page as `<slug>.shipped.mdx` (`git show origin/main:apps/web/src/content/plugins/<slug>.mdx`).
2. Copy the media the drafts reference from altar-react `origin/main` into `media/` (from `apps/web/public/plugins/<slug>/`) and `media/docs/` (from `apps/web/public/images/docs/plugins/<slug>/`), keeping sub-folders. `git show origin/main:<path> > <file>` reads them without touching the checkout. New media from this run goes in the same place.
3. Render:

   ```sh
   python3 assets/render_preview.py --slug <slug> --marketing <slug>.mdx \
     [--shipped <slug>.shipped.mdx] --docs <slug>-docs.mdx \
     --sheet copy-sheet.html --demos demos.html --label "Round 1, <date>" --out index.html
   ```

   Any demo whose file doesn't exist yet renders as a striped "To build" tile with its alt text, so planned loops show where they go. A component the renderer doesn't know renders as "Unrendered component": add it to `render_preview.py` (mirror the site component in `apps/web/src/components/mdx/`) rather than editing the HTML by hand.
4. Publish `index.html` with the Artifact tool, `root` set to the folder and every `media/...` file in `files`. Artifact pages can't load media from motionaltar.com, so the files travel with the page. Keep it under 16 MB per file; the Grain run was about 13 MB in all.

## What goes in each tab

- **Marketing page**: the template as the site renders it (breadcrumb, product name H1, subhead, dek, Download, offer line from `plan`, top film, body, facts card), with the `<title>` and meta description and their lengths above it.
- **Shipped page** (audit runs): the live page through the same renderer, for side-by-side reading.
- **Docs**: the docs page with its on-this-page list.
- **Copy sheet**: subhead options (clear, distinctive, bold; one recommended), the hook, a shipped-vs-proposed table of every section title with the reason and steer, the numbered decisions, and the review notes from `review-marketing-copy`, `unslop` and the SEO check.
- **Demos and examples**: the genre, the demo list (job, source, status pill), the Higgsfield recommendation with cost and prompts, and the example material plan.

`assets/examples/grain/` holds the Grain dry run's four inputs: start each new sheet from those.

## Check before publishing

Look once in a browser at 1280 px and phone width (headless Chrome clamps windows to 500 px; compare `innerWidth` with `scrollWidth` rather than trusting the screenshot crop). Play one loop, drag one wipe, open each tab. The page is dark only, like the site.
