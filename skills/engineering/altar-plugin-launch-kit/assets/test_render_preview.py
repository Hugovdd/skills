#!/usr/bin/env python3
"""Self-check for render_preview.py: python3 assets/test_render_preview.py"""
import os, subprocess, sys, tempfile
here = os.path.dirname(os.path.abspath(__file__))
mdx = '''---
name: Altar Test
plan: pro
title: It looks great
metaTitle: Test Plug-in for After Effects
description: A test page.
order: 1
video: test.mp4
---

{/* hidden comment */}

Hook line with **bold** and a [link](/x/).

## Feature

<Loop src="/plugins/test/missing.mp4" alt="Planned loop" width={960} height={540} />

<EffectControls
  name="Altar Test"
  controls={[
    { name: "Amount", value: "25.0%" },
    { group: "More", controls: [ { name: "On", value: { checkbox: true } }, ] },
  ]}
/>

<FeatureMatrix columns={["Altar Test", "Other"]} rows={[{ feature: "Thing", icon: "ai", cells: [true, null] }]} />

- one
- two
'''
with tempfile.TemporaryDirectory() as d:
    for n, t in (('m.mdx', mdx), ('d.mdx', mdx.replace('name: Altar Test\n', '').replace('order: 1', 'title2: x').replace('title: It looks great', 'title: Altar Test')), ('s.html', '<p>sheet</p>'), ('x.html', '<p>demos</p>')):
        open(os.path.join(d, n), 'w').write(t)
    out = os.path.join(d, 'index.html')
    subprocess.run([sys.executable, os.path.join(here, 'render_preview.py'), '--slug', 'test', '--marketing', f'{d}/m.mdx',
                    '--docs', f'{d}/d.mdx', '--sheet', f'{d}/s.html', '--demos', f'{d}/x.html', '--out', out], check=True)
    page = open(out).read()
    for want in ('<h1>Altar Test</h1>', 'Free trial.', '<strong>bold</strong>', 'To build', 'Planned loop', 'ae-num">25.0</span>%',
                 'ae-check on', 'fm-y', 'fm-na', '<li>two</li>', 'Status</dt>', '<title>Altar Test Launch Kit</title>'):
        assert want in page, want
    assert 'hidden comment' not in page and 'Unrendered' not in page
print('ok')
