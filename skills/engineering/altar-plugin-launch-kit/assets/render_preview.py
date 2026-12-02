#!/usr/bin/env python3
"""Render an Altar plug-in launch kit preview: the drafted marketing and docs MDX, styled like
motionaltar.com, plus the copy sheet and demo plan, as one tabbed Artifact page.

  python3 render_preview.py --slug grain --marketing grain.mdx --docs grain-docs.mdx \
      --sheet copy-sheet.html --demos demos.html [--shipped grain.shipped.mdx] \
      [--label "Dry run, 2 December 2026"] --out index.html

Media: site paths /plugins/<slug>/x and /images/docs/plugins/<slug>/x become media/x and
media/docs/x; publish those files beside the page with the Artifact tool's `files`. A path with
no file in --media-dir renders as a "to build" placeholder, so planned demos show where they go.

Handles the MDX the plug-in pages use: frontmatter, {/* */} comments, ## and ### headings,
paragraphs, - and 1. lists, **bold**, `code`, [links](...), Markdown tables, the grid <div>s with
raw <h3>, and <Loop>, <Figure>, <Wipe>, <EffectControls>, <FeatureMatrix>, <Faq>.
shortcut: a hand parser for the components above, not real MDX; add a component here when a page
first uses one.
"""
import argparse, html, json, os, re

def js_to_json(s):
    s = re.sub(r'([{,]\s*)([A-Za-z_]\w*)\s*:', r'\1"\2":', s)
    return json.loads(re.sub(r',(\s*[\]}])', r'\1', s))

def props(src):
    """Attributes of one JSX tag: name="x", name={...}, or a bare flag."""
    out, i = {}, 0
    while True:
        m = re.compile(r'\s*([A-Za-z]\w*)(=)?').match(src, i)
        if not m or not m.group(1):
            return out
        key, i = m.group(1), m.end()
        if not m.group(2):
            out[key] = True
            continue
        if src[i] == '"':
            j = src.index('"', i + 1)
            out[key] = src[i + 1:j]
            i = j + 1
        else:
            depth, j = 0, i
            while True:
                depth += {'{': 1, '}': -1}.get(src[j], 0)
                j += 1
                if depth == 0:
                    break
            inner = src[i + 1:j - 1].strip()
            try:
                out[key] = js_to_json(inner)
            except ValueError:
                out[key] = inner
            i = j

def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'`([^`]+)`', r'<code>\1</code>', t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    return re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2" target="_blank" rel="noopener">\1</a>', t)

class Renderer:
    def __init__(self, slug, media_dir):
        self.slug, self.media_dir = slug, media_dir

    def media(self, path):
        for site, local in ((f'/plugins/{self.slug}/', 'media/'), (f'/images/docs/plugins/{self.slug}/', 'media/docs/')):
            if path.startswith(site):
                rel = local + path[len(site):]
                return rel if os.path.exists(os.path.join(self.media_dir, rel)) else None
        return None

    def frame(self, body, caption=None, cls=''):
        cap = f'<figcaption>{inline(caption)}</figcaption>' if caption else ''
        return f'<figure class="frame {cls}"><div class="frame-in">{body}</div>{cap}</figure>'

    def missing(self, p, what):
        return self.frame(f'<div class="todo-media" style="aspect-ratio:{p.get("width", 16)}/{p.get("height", 9)}"><b>To build</b><span>{html.escape(p.get("alt", what))}</span></div>', p.get('caption'))

    def component(self, name, p):
        if name == 'Loop':
            src, webm, poster = self.media(p['src']), self.media(p.get('webm', '')), self.media(p.get('poster', ''))
            if not src:
                return self.missing(p, 'loop')
            pattr = f' poster="{poster}"' if poster else ''
            srcs = (f'<source src="{webm}" type="video/webm">' if webm else '') + f'<source src="{src}" type="video/mp4">'
            return self.frame(f'<video autoplay muted loop playsinline preload="metadata"{pattr} aria-label="{html.escape(p.get("alt", ""))}">{srcs}</video>', p.get('caption'))
        if name == 'Figure':
            src = self.media(p['src'])
            if not src:
                return self.missing(p, 'figure')
            return self.frame(f'<img src="{src}" alt="{html.escape(p.get("alt", ""))}" loading="lazy">', p.get('caption'))
        if name == 'Wipe':
            b, a = self.media(p['before']), self.media(p['after'])
            if not (a and b):
                return self.missing(p, 'wipe')
            return self.frame(
                f'<div class="wipe" style="--wipe:50%"><img src="{a}" alt="{html.escape(p.get("alt", ""))}" loading="lazy">'
                f'<img class="wipe-before" src="{b}" alt="" loading="lazy"><span class="wipe-line"><span>&harr;</span></span>'
                f'<span class="wipe-tag l">Before</span><span class="wipe-tag r">After</span>'
                f'<input type="range" min="0" max="100" value="50" aria-label="Compare before and after"></div>', p.get('caption'))
        if name == 'EffectControls':
            def row(c):
                v = c['value']
                if isinstance(v, str):
                    pct = v.endswith('%')
                    val = f'<span class="ae-num">{html.escape(v[:-1] if pct else v)}</span>{"%" if pct else ""}'
                elif 'popup' in v:
                    val = f'<span class="ae-pop">{html.escape(v["popup"])}<i>&#9662;</i></span>'
                elif 'checkbox' in v:
                    val = f'<span class="ae-check{" on" if v["checkbox"] else ""}"></span>'
                else:
                    val = f'<span class="ae-swatch" style="background:{v["color"]}"></span>'
                tw = '<i class="tw">&#9656;</i>' if isinstance(v, str) else '<i class="tw"></i>'
                return f'<div class="ae-row"><span class="ae-name">{tw}<i class="sw"></i>{html.escape(c["name"])}</span><span class="ae-val">{val}</span></div>'
            rows = ''.join(
                f'<details class="ae-group"{" open" if c.get("open") else ""}><summary class="ae-row"><span class="ae-name grp"><i class="tw">&#9656;</i>{html.escape(c["group"])}</span></summary>{"".join(row(x) for x in c["controls"])}</details>'
                if 'group' in c else row(c) for c in p['controls'])
            cap = f'<figcaption>{inline(p["caption"])}</figcaption>' if p.get('caption') else ''
            return (f'<figure class="ae"><div class="ae-panel"><div class="ae-head"><i class="tw">&#9662;</i><span class="ae-fx">fx</span>'
                    f'<span class="ae-title">{html.escape(p["name"])}</span><span class="ae-reset">Reset</span></div>{rows}</div>{cap}</figure>')
        if name == 'FeatureMatrix':
            def cell(c):
                if c is None:
                    return '<span class="fm-na" title="Not stated">&ndash;</span>'
                if c is True or c is False:
                    return f'<span class="fm-{"y" if c else "n"}">{"&#10003;" if c else "&#10005;"}</span>'
                k = 'yes' if 'yes' in c else 'no'
                return f'<span class="fm-{k[0]}">{"&#10003;" if k == "yes" else "&#10005;"}</span> <span class="fm-note">{html.escape(c[k])}</span>'
            head = ''.join(f'<th class="{"us" if i == 0 else ""}">{html.escape(c)}</th>' for i, c in enumerate(p['columns']))
            body = ''.join(f'<tr><th scope="row">{html.escape(r["feature"])}</th>{"".join(f"<td>{cell(c)}</td>" for c in r["cells"])}</tr>' for r in p['rows'])
            return f'<figure class="fm"><div class="fm-scroll"><table><thead><tr><th><span class="sr">Feature</span></th>{head}</tr></thead><tbody>{body}</tbody></table></div></figure>'
        if name == 'Faq':
            return '<div class="faq">' + ''.join(f'<details><summary>{inline(i["q"])}<i>+</i></summary><p>{inline(i["a"])}</p></details>' for i in p['items']) + '</div>'
        return f'<div class="todo-media"><b>Unrendered component</b><span>{html.escape(name)}</span></div>'

    def body(self, mdx):
        mdx = re.sub(r'\{/\*.*?\*/\}', '', mdx, flags=re.S)
        out, lines, i, para, lst = [], mdx.split('\n'), 0, [], None
        def flush():
            nonlocal para, lst
            if para:
                out.append(f'<p>{inline(" ".join(para))}</p>')
            if lst:
                tag, items = lst
                out.append(f'<{tag}>' + ''.join(f'<li>{inline(x)}</li>' for x in items) + f'</{tag}>')
            para, lst = [], None
        while i < len(lines):
            line = lines[i].strip()
            m = re.match(r'<([A-Z]\w*)\b', line)
            if m:
                flush()
                buf = line
                while not re.search(r'/>\s*$', buf):
                    i += 1
                    buf += '\n' + lines[i]
                inner = re.sub(r'^<\w+|/>\s*$', '', buf.strip())
                out.append(self.component(m.group(1), props(inner)))
            elif line.startswith('<div className="not-prose') and 'grid' in line:
                flush(); out.append('<div class="grid2">')
            elif line == '<div>':
                flush(); out.append('<div class="cell">')
            elif line == '</div>':
                flush(); out.append('</div>')
            elif line.startswith('<h3'):
                flush(); out.append('<h3 class="cell-h">' + inline(re.sub(r'<[^>]+>', '', line)) + '</h3>')
            elif line.startswith('|'):
                flush()
                rows = []
                while i < len(lines) and lines[i].strip().startswith('|'):
                    cells = [c.strip() for c in lines[i].strip().strip('|').split('|')]
                    if not all(re.fullmatch(r':?-+:?', c) for c in cells):
                        rows.append(cells)
                    i += 1
                i -= 1
                h = ''.join(f'<th>{inline(c)}</th>' for c in rows[0])
                b = ''.join('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in r) + '</tr>' for r in rows[1:])
                out.append(f'<div class="md-table"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>')
            elif line.startswith('#'):
                flush()
                lvl = len(line) - len(line.lstrip('#'))
                text = line[lvl:].strip()
                slug = re.sub(r'[^a-z0-9]+', '-', text.lower()).strip('-')
                out.append(f'<h{lvl} id="{slug}">{inline(text)}</h{lvl}>')
            elif re.match(r'(- |\d+\. )', line) or (lst and lines[i].startswith('  ') and line):
                if para:
                    flush()
                ordered = bool(re.match(r'\d+\. ', line))
                tag = 'ol' if ordered else 'ul'
                if re.match(r'(- |\d+\. )', line):
                    if lines[i].startswith('  ') and lst:
                        lst[1][-1] += ' ' + re.sub(r'^(- |\d+\. )', '', line)
                    else:
                        if not lst or lst[0] != tag:
                            flush(); lst = (tag, [])
                        lst[1].append(re.sub(r'^(- |\d+\. )', '', line))
                else:
                    lst[1][-1] += ' ' + line
            elif not line:
                flush()
            else:
                if lst:
                    flush()
                para.append(line)
            i += 1
        flush()
        return '\n'.join(out)

def split(mdx):
    m = re.match(r'---\n(.*?)\n---\n', mdx, re.S)
    fm = dict(re.findall(r'^(\w+):\s*(.*)$', m.group(1), re.M))
    return fm, mdx[m.end():]

def marketing(r, mdx, slug):
    fm, body = split(mdx)
    pro = fm.get('plan') == 'pro'
    offer = ('<b>Free trial.</b> Every feature works, with a watermark on renders until you go Pro.' if pro else '<b>Free download.</b>')
    video = fm.get('video', '')
    hero = ''
    if video and r.media(f'/plugins/{slug}/{video}'):
        webm = r.media(f'/plugins/{slug}/' + video.replace('.mp4', '.webm'))
        poster = r.media(f'/plugins/{slug}/{fm.get("poster", "")}')
        pattr = f' poster="{poster}"' if poster else ''
        hero = (f'<video class="hero" autoplay muted loop playsinline preload="metadata"{pattr}>'
                + (f'<source src="{webm}" type="video/webm">' if webm else '') + f'<source src="media/{video}" type="video/mp4"></video>')
    facts = [('Type', 'After Effects plug-in'), ('Platform', 'macOS'), ('Installs with', 'Altar'), ('Made by', 'Sidequest Plugins')]
    if fm.get('visibility', 'private-preview') != 'public':
        facts.append(('Status', 'Private preview'))
    aside = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in facts)
    meta = (f'<div class="meta"><span><b>&lt;title&gt;</b> {html.escape(fm.get("metaTitle", ""))} &middot; Altar <em>{len(fm.get("metaTitle", ""))}/52</em></span>'
            f'<span><b>meta description</b> {html.escape(fm.get("description", ""))} <em>{len(fm.get("description", ""))}/160</em></span></div>')
    return f'''{meta}<div class="site"><header class="wrap head">
<nav class="crumb"><a>Plug-ins</a><span>/</span><span>{html.escape(fm["name"])}</span></nav>
<h1>{html.escape(fm["name"])}</h1><p class="sub">{html.escape(fm["title"])}</p>
<p class="dek">{html.escape(fm["description"])}</p>
<div class="cta"><span class="btn">Download Altar</span></div>
<p class="offer">{offer}<br>macOS 12+ and After Effects 2022+. Windows coming soon.</p>{hero}</header>
<div class="wrap cols"><div class="prose">{r.body(body)}</div>
<aside class="facts"><dl>{aside}</dl><a class="docs-link" href="#docs">{html.escape(fm["name"])} in the docs</a></aside></div></div>'''

def docs(r, mdx):
    fm, body = split(mdx)
    toc = ''.join(f'<a href="#{re.sub(r"[^a-z0-9]+", "-", h.lower()).strip("-")}">{inline(h)}</a>' for h in re.findall(r'^## (.+)$', body, re.M))
    return f'''<div class="site"><div class="wrap docs"><nav class="toc"><p>On this page</p>{toc}</nav>
<article class="prose doc"><p class="eyebrow">Docs / Plug-ins</p><h1>{html.escape(fm["title"])}</h1><p class="dek">{html.escape(fm["description"])}</p>{r.body(body)}</article></div></div>'''

def main():
    a = argparse.ArgumentParser()
    for k in ('slug', 'marketing', 'docs', 'sheet', 'demos', 'out'):
        a.add_argument('--' + k, required=True)
    a.add_argument('--shipped'); a.add_argument('--label', default='Launch kit preview')
    a.add_argument('--media-dir')
    o = a.parse_args()
    r = Renderer(o.slug, o.media_dir or os.path.dirname(os.path.abspath(o.out)))
    read = lambda p: open(p).read()
    name = split(read(o.marketing))[0]['name']
    tabs = [('page', 'Marketing page', marketing(r, read(o.marketing), o.slug))]
    if o.shipped:
        tabs.append(('shipped', 'Shipped page', marketing(r, read(o.shipped), o.slug)))
    tabs += [('docs', 'Docs', docs(r, read(o.docs))), ('copy', 'Copy sheet', read(o.sheet)), ('demos', 'Demos and examples', read(o.demos))]
    nav = ''.join(f'<a href="#{k}" data-tab="{k}">{t}</a>' for k, t, _ in tabs)
    panes = ''.join(f'<section class="pane" id="pane-{k}" data-pane="{k}">{b}</section>' for k, _, b in tabs)
    css = read(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'preview.css'))
    page = f'''<title>{html.escape(name)} Launch Kit</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600;9..40,700&family=JetBrains+Mono:wght@400;500&family=Space+Grotesk:wght@400;500;600;700&display=swap">
<style>{css}</style>
<div class="kit"><div class="kit-in"><span class="kit-name">{html.escape(name)} <em>launch kit</em></span><span class="kit-label">{html.escape(o.label)}</span></div>
<nav class="tabs" aria-label="Preview sections">{nav}</nav></div>
<main>{panes}</main>
<script>
const tabs=[...document.querySelectorAll('[data-tab]')],panes=[...document.querySelectorAll('[data-pane]')];
function show(){{const h=location.hash.slice(1);const k=panes.some(p=>p.dataset.pane===h)?h:panes[0].dataset.pane;panes.forEach(p=>p.hidden=p.dataset.pane!==k);tabs.forEach(t=>t.setAttribute('aria-current',t.dataset.tab===k?'page':'false'));}}
addEventListener('hashchange',()=>{{show();scrollTo(0,0)}});show();
document.querySelectorAll('.wipe input').forEach(i=>i.addEventListener('input',()=>i.parentElement.style.setProperty('--wipe',i.value+'%')));
document.querySelectorAll('.toc a').forEach(a=>a.addEventListener('click',e=>{{e.preventDefault();document.getElementById(a.getAttribute('href').slice(1))?.scrollIntoView({{behavior:'smooth'}})}}));
</script>'''
    open(o.out, 'w').write(page)

if __name__ == '__main__':
    main()
