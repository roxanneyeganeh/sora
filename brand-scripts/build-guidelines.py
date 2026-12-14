import asyncio, sys
from playwright.async_api import async_playwright
F = 'file:///tmp/fonts/node_modules/'
S = 'file:///home/claude/site/'
B = 'file:///home/claude/brand/'
P = 'file:///home/claude/pack/'
GR = 'file:///home/claude/stills/'
INK, CREAM, STONE = '#0D0B09', '#EDE9E1', '#8A8278'
GLAZES = [  # name, meaning, file key, swatch
    ('Aurore', 'Dawn', 'sand', '#D6C6A8'),
    ('Brume', 'Mist', 'lichen', '#A9A68A'),
    ('Crépuscule', 'Dusk', 'terracotta', '#BF6D47'),
    ('Braise', 'Embers', 'umber', '#6A4A32'),
    ('Sous-Bois', 'Forest floor', 'moss', '#3F4A33'),
    ('Minuit', 'Midnight', 'peat', '#2A211B'),
]

def logo(col, h, glaze=None, gid='g'):
    """SORA mark. viewBox -4 -4 232 278."""
    w = h * 232 / 278
    body = ('<path d="M77 20 C70 8 57 5 43 5 C24 5 9 15 9 32 C9 49 24 55 43 59 C64 63 77 71 77 89 C77 106 62 115 42 115 C26 115 12 108 6 94" fill="none" stroke-width="10"/>'
            '<circle cx="162" cy="60" r="56" fill="none" stroke-width="10"/>'
            '<g transform="translate(0,150)"><rect x="0" y="0" width="10" height="120" stroke="none"/>'
            '<path d="M5 5 H42 A27.5 27.5 0 0 1 42 60 H5" fill="none" stroke-width="10"/>'
            '<polygon points="30,60 42,60 79,120 67,120" stroke="none"/>'
            '<g transform="translate(-254,0)"><polygon points="366,120 411,0 421,0 466,120 455,120 416,13 377,120" stroke="none"/>'
            '<rect x="380" y="76" width="72" height="10" stroke="none"/></g></g>')
    if glaze:
        a, b, c = glaze
        return (f'<svg width="{w:.1f}" height="{h:.1f}" viewBox="-4 -4 232 278"><defs>'
                f'<radialGradient id="{gid}" cx="{a}" cy="{b}" r="75%"><stop offset="0" stop-color="{c[0]}"/><stop offset=".5" stop-color="{c[1]}"/><stop offset="1" stop-color="{c[2]}"/></radialGradient>'
                f'<mask id="{gid}m"><g stroke="#fff" fill="#fff">{body}</g></mask></defs>'
                f'<rect x="-4" y="-4" width="232" height="278" fill="url(#{gid})" mask="url(#{gid}m)"/></svg>')
    return f'<svg width="{w:.1f}" height="{h:.1f}" viewBox="-4 -4 232 278"><g stroke="{col}" fill="{col}">{body}</g></svg>'

CSS = f"""
@font-face{{font-family:'Inter Tight';font-weight:100 900;src:url({F}@fontsource-variable/inter-tight/files/inter-tight-latin-wght-normal.woff2)}}
@font-face{{font-family:'Work Sans';font-weight:400;src:url({F}@fontsource/work-sans/files/work-sans-latin-400-normal.woff2)}}
@font-face{{font-family:'Work Sans';font-weight:500;src:url({F}@fontsource/work-sans/files/work-sans-latin-500-normal.woff2)}}
@font-face{{font-family:'Plex';font-weight:400;src:url({F}@fontsource/ibm-plex-mono/files/ibm-plex-mono-latin-400-normal.woff2)}}
@font-face{{font-family:'Plex';font-weight:500;src:url({F}@fontsource/ibm-plex-mono/files/ibm-plex-mono-latin-500-normal.woff2)}}
@page{{size:1600px 1000px;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:'Work Sans';color:{INK};-webkit-font-smoothing:antialiased}}
.pg{{width:1600px;height:1000px;position:relative;overflow:hidden;background:{CREAM};page-break-after:always;padding:56px 64px}}
.pg.ink{{background:{INK};color:{CREAM}}}
.hd{{position:absolute;left:64px;right:64px;top:40px;display:flex;justify-content:space-between;font:400 11px/1 'Plex';letter-spacing:.14em;text-transform:uppercase;color:{STONE}}}
.ft{{position:absolute;left:64px;right:64px;bottom:36px;display:flex;justify-content:space-between;font:400 11px/1 'Plex';letter-spacing:.14em;text-transform:uppercase;color:{STONE}}}
.lab{{font:400 11px/1.4 'Plex';letter-spacing:.14em;text-transform:uppercase;color:{STONE}}}
h1{{font:250 112px/.95 'Inter Tight';letter-spacing:-.045em}}
h2{{font:300 56px/1 'Inter Tight';letter-spacing:-.035em}}
h3{{font:400 24px/1.15 'Inter Tight';letter-spacing:-.02em}}
p{{font:400 16px/1.6 'Work Sans';max-width:520px}}
p+p{{margin-top:14px}}
.mute{{color:#6B635A}} .ink .mute{{color:{STONE}}}
.rule{{border-top:1px solid #CFC8BC}} .ink .rule{{border-color:#2E2823}}
table{{border-collapse:collapse;width:100%;font:400 14px/1.4 'Work Sans'}}
td,th{{text-align:left;padding:12px 16px 12px 0;border-top:1px solid #CFC8BC;vertical-align:top}}
th{{font:400 11px/1.4 'Plex';letter-spacing:.14em;text-transform:uppercase;color:{STONE};font-weight:400}}
.ink td,.ink th{{border-color:#2E2823}}
.mono{{font-family:'Plex'}}
.abs{{position:absolute}}
.img{{background-size:cover;background-position:center}}
.frame{{border:1.5px solid #4A433C;border-radius:10px;overflow:hidden}}
.mframe{{border:1.5px solid #BDB5A8;border-radius:22px;overflow:hidden}}
.mult{{mix-blend-mode:multiply}}
"""

pages = []
FOOT = 'Brand guidelines · 2026'
N = [0]
def page(inner, cls='', sec='', title='', foot=True):
    N[0] += 1
    hd = f'<div class="hd"><span>{sec}</span><span>{title}</span></div>' if sec else ''
    ft = f'<div class="ft"><span>{FOOT}</span><span>{N[0]:02d}</span></div>' if foot else ''
    pages.append(f'<section class="pg {cls}">{hd}{inner}{ft}</section>')

def divider(num, name, line, cls='ink'):
    page(f'<div class="abs" style="left:64px;top:120px" class="lab"><span class="lab">{num}</span></div>'
         f'<div class="abs" style="left:64px;bottom:120px"><h1>{name}</h1><p class="mute" style="margin-top:28px;font-size:18px;max-width:560px">{line}</p></div>', cls, num, name)

# ---------- 01 cover
page(f'<div class="abs" style="left:50%;top:50%;transform:translate(-50%,-56%)">{logo(CREAM,300)}</div>'
     f'<div class="abs lab" style="left:64px;bottom:56px">Brand guidelines</div><div class="abs lab" style="right:64px;bottom:56px">Edition 1 · December 2026</div>', 'ink', foot=False)

# ---------- 02 contents
toc = [('00', 'Introduction', 3), ('01', 'Idea', 4), ('02', 'Logo', 6), ('03', 'Colour', 14), ('04', 'Glazes', 17),
       ('05', 'Typography', 20), ('06', 'Layout', 23), ('07', 'Products', 25), ('08', 'Packaging', 27),
       ('09', 'Photography', 30), ('10', 'Film', 33), ('11', 'Website', 34), ('12', 'Voice', 37)]
rows = ''.join(f'<div style="display:grid;grid-template-columns:120px 1fr 60px;padding:14px 0;border-top:1px solid #CFC8BC;font:300 30px/1 \'Inter Tight\';letter-spacing:-.02em"><span class="mono" style="font-size:13px;color:{STONE};padding-top:8px">{a}</span><span>{b}</span><span class="mono" style="font-size:13px;color:{STONE};text-align:right;padding-top:8px">{c:02d}</span></div>' for a, b, c in toc)
page(f'<div class="abs" style="left:64px;top:120px"><h2>Contents</h2></div><div class="abs" style="left:800px;right:64px;top:120px">{rows}</div>', '', 'Contents', '')

# ---------- 03 intro
page(f'<div class="abs" style="left:64px;top:120px"><span class="lab">00 — Introduction</span><h2 style="margin-top:24px;max-width:640px">A system built around the glaze.</h2></div>'
     f'<div class="abs" style="left:800px;top:128px;width:600px">'
     '<p>These guidelines set out how the brand looks, sounds and behaves, and why each decision was made. They cover the mark, colour, type, layout, product naming, packaging, photography, film, website and voice.</p>'
     '<p>Every rule serves one idea: the glaze is the only colour that matters. Everything else steps back so the ceramic can be seen as it is.</p>'
     '<p>Where a rule has a reason, the reason is given. When something new comes up that these pages do not cover, work from the reasoning rather than the letter.</p></div>'
     f'<div class="abs" style="left:800px;bottom:110px;width:700px"><table><tr><th>Use for</th><th>Owner</th><th>Status</th></tr><tr><td>Brand, packaging, web, film, print</td><td>Creative direction</td><td>Edition 1, approved</td></tr></table></div>',
     '', '00 Introduction', 'Purpose')

# ---------- 04 idea
page(f'<div class="abs img" style="left:0;top:0;width:800px;height:1000px;background-image:url({S}mk/night-1-nolight.jpg)"></div>'
     f'<div class="abs" style="left:880px;top:120px;width:620px"><span class="lab">01 — Idea</span><h1 style="margin-top:32px;font-size:96px">No two alike</h1>'
     '<p style="margin-top:40px;font-size:18px;max-width:560px">Every ceramic is shaped and glazed by hand, allowing colour, texture and form to take on a life of their own. Each one holds a hand-poured candle, but its beauty lasts well beyond the flame. A piece entirely its own, and entirely yours.</p></div>'
     f'<div class="abs" style="left:880px;bottom:110px;width:620px"><div class="rule" style="padding-top:16px"><p class="mute" style="font-size:14px">The kiln decides the final colour. No two firings give the same result, so the brand treats variation as the product, not a flaw. This is the idea every other decision answers to.</p></div></div>',
     '', '01 Idea', 'No two alike')

# ---------- 05 principles
pr = [('01', 'The glaze carries the colour', 'The brand palette is near-neutral so that the six glazes are the only saturated colour anywhere. Nothing competes with the ceramic.'),
      ('02', 'Shown as it is', 'Photography is lit, not retouched. Runs, pinholes and raw foot rings stay in. Showing the real surface is what makes the claim believable.'),
      ('03', 'Space around each piece', 'One object per frame, with generous margins. Space tells the viewer each piece is individual and worth looking at slowly.')]
cols = ''.join(f'<div style="border-top:1px solid #CFC8BC;padding-top:20px"><span class="lab">{a}</span><h3 style="margin:56px 0 20px;font-size:34px;font-weight:300;max-width:380px">{b}</h3><p style="max-width:400px">{c}</p></div>' for a, b, c in pr)
page(f'<div class="abs" style="left:64px;top:120px"><span class="lab">01 — Idea</span><h2 style="margin-top:24px">Three principles</h2></div>'
     f'<div class="abs" style="left:64px;right:64px;top:420px;display:grid;grid-template-columns:repeat(3,1fr);gap:48px">{cols}</div>', '', '01 Idea', 'Principles')

# ---------- 06 logo divider
page(f'<div class="abs" style="left:64px;top:120px"><span class="lab">02</span></div><div class="abs" style="left:50%;top:50%;transform:translate(-50%,-50%)">{logo(INK,420)}</div>'
     f'<div class="abs" style="left:64px;bottom:110px"><h1>Logo</h1></div>', '', '02 Logo', 'Wordmark')

# ---------- 07 wordmark rationale
page(f'<div class="abs" style="left:64px;top:120px"><span class="lab">02 — Logo</span><h2 style="margin-top:24px;max-width:600px">A drawn wordmark, not a typeface.</h2></div>'
     f'<div class="abs" style="left:64px;top:340px;width:560px"><p>The mark is drawn from scratch. It is not set in a font. Four letters are stacked two over two to make a square block that sits comfortably on every face of the box and in a small avatar.</p>'
     '<p>Every stroke is the same weight, like a single line drawn in clay. The O is a true circle, the one perfect form in the set, which echoes the thrown ceramic. The S, R and A are built from straight lines and arcs so they feel made rather than typeset.</p>'
     '<p>The open counters stay generous at small sizes and survive blind embossing, where there is no ink to help legibility.</p></div>'
     f'<div class="abs" style="left:880px;top:150px;width:640px;height:700px;display:flex;align-items:center;justify-content:center;border:1px solid #CFC8BC">{logo(INK,460)}</div>',
     '', '02 Logo', 'Rationale')

# ---------- 08 construction
page(f'<div class="abs" style="left:64px;top:120px"><span class="lab">02 — Logo</span><h2 style="margin-top:24px">Construction</h2></div>'
     f'<div class="abs" style="left:64px;top:300px;width:520px"><table>'
     '<tr><th>Element</th><th>Value</th><th>Reason</th></tr>'
     '<tr><td>Cap height</td><td class="mono">120</td><td>The base unit everything is measured from.</td></tr>'
     '<tr><td>Stroke</td><td class="mono">10</td><td>One twelfth of cap height. Light enough to feel drawn, heavy enough to emboss.</td></tr>'
     '<tr><td>Row gap</td><td class="mono">30</td><td>A quarter of cap height. Keeps the two rows reading as one block.</td></tr>'
     '<tr><td>O</td><td class="mono">r 56</td><td>A true circle, full cap height.</td></tr>'
     '<tr><td>A crossbar</td><td class="mono">81</td><td>Placed low so the A sits heavy, like a pot on its foot.</td></tr>'
     '</table></div>'
     f'<div class="abs img" style="left:760px;top:80px;width:672px;height:840px;background-image:url(file:///home/claude/grid/SORA-logo-construction-F2EFEA-4x5-4K.png);border:1px solid #CFC8BC"></div>',
     '', '02 Logo', 'Construction')

# ---------- 09 clear space
cs = 300
page(f'<div class="abs" style="left:64px;top:120px"><span class="lab">02 — Logo</span><h2 style="margin-top:24px">Clear space and size</h2></div>'
     f'<div class="abs" style="left:64px;top:320px;width:540px"><p>Clear space on every side equals the width of the O, marked x. Nothing enters that zone: no type, no image edge, no other mark.</p><p>The O is used because it is the widest letter and scales with the mark, so the rule works at any size without a ruler.</p>'
     '<table style="margin-top:40px"><tr><th>Minimum size</th><th>Height</th></tr><tr><td>Screen</td><td class="mono">40 px</td></tr><tr><td>Print</td><td class="mono">10 mm</td></tr><tr><td>Blind emboss</td><td class="mono">22 mm</td></tr></table></div>'
     f'<div class="abs" style="left:800px;top:150px;width:700px;height:700px;display:flex;align-items:center;justify-content:center">'
     f'<div style="position:relative;padding:{cs*232/278*112/232:.0f}px;outline:1px dashed #B5603A">{logo(INK,cs)}'
     f'<span class="mono abs" style="top:6px;left:50%;font-size:12px;color:#B5603A">x</span><span class="mono abs" style="left:6px;top:50%;font-size:12px;color:#B5603A">x</span>'
     f'<span class="mono abs" style="right:6px;top:50%;font-size:12px;color:#B5603A">x</span><span class="mono abs" style="bottom:6px;left:50%;font-size:12px;color:#B5603A">x</span></div></div>',
     '', '02 Logo', 'Clear space')

# ---------- 10 logo colour
tiles = [(INK, CREAM, 'Primary', 'Cream on Ink'), (CREAM, INK, 'Secondary', 'Ink on Cream'), (None, CREAM, 'On photography', 'Cream on dark images only')]
tl = ''
for bg, fg, a, b in tiles:
    bgs = f'background:{bg}' if bg else f'background-image:url({S}mk/night-1-nolight.jpg);background-size:cover;background-position:center'
    tl += f'<div><div style="height:520px;{bgs};display:flex;align-items:center;justify-content:center;border:1px solid #CFC8BC">{logo(fg,200)}</div><div style="margin-top:16px" class="lab">{a}</div><h3 style="margin-top:8px">{b}</h3></div>'
page(f'<div class="abs" style="left:64px;top:120px"><span class="lab">02 — Logo</span><h2 style="margin-top:24px">Colour</h2></div>'
     f'<div class="abs" style="left:64px;right:64px;top:260px;display:grid;grid-template-columns:repeat(3,1fr);gap:32px">{tl}</div>'
     f'<div class="abs" style="left:64px;bottom:76px"><p class="mute" style="max-width:900px;font-size:14px">Only Ink and Cream. The mark is never set in a glaze colour, because the glaze belongs to the ceramic. The single exception is the glaze logo on screen (pages 12–13).</p></div>',
     '', '02 Logo', 'Colour')

# ---------- 11 misuse
mis = [('transform:scaleX(1.4)', 'Do not stretch', 'Distortion breaks the true circle of the O.'),
       ('transform:rotate(-12deg)', 'Do not rotate', 'The block is built on a level baseline.'),
       ('filter:drop-shadow(8px 8px 6px rgba(0,0,0,.45))', 'No effects', 'Shadows and bevels fake depth the emboss gives for real.'),
       ('', 'No other colours', 'Colour belongs to the glaze.'),
       ('', 'Do not re-set in a font', 'The letters are drawn; a typeface loses the single stroke.'),
       ('', 'Do not crowd', 'Keep the clear space of one O on every side.')]
mt = ''
for i, (st, a, b) in enumerate(mis):
    if i == 3: mk = logo('#BF6D47', 150)
    elif i == 4: mk = '<div style="font:700 70px/1 Georgia,serif;text-align:center">SO<br>RA</div>'
    elif i == 5: mk = f'<div style="position:relative">{logo(INK,150)}<div class="abs" style="left:96px;top:30px;font:300 34px/1 \'Inter Tight\'">Candles</div></div>'
    else: mk = f'<div style="{st}">{logo(INK,150)}</div>'
    mt += (f'<div><div style="height:260px;border:1px solid #CFC8BC;display:flex;align-items:center;justify-content:center;position:relative;overflow:hidden">{mk}'
           f'<svg class="abs" style="left:0;top:0" width="100%" height="100%" preserveAspectRatio="none" viewBox="0 0 100 100"><line x1="0" y1="100" x2="100" y2="0" stroke="#B5603A" stroke-width=".4" vector-effect="non-scaling-stroke"/></svg></div>'
           f'<h3 style="margin-top:14px;font-size:20px">{a}</h3><p class="mute" style="font-size:14px;margin-top:4px">{b}</p></div>')
page(f'<div class="abs" style="left:64px;top:120px"><span class="lab">02 — Logo</span><h2 style="margin-top:24px">Misuse</h2></div>'
     f'<div class="abs" style="left:64px;right:64px;top:230px;display:grid;grid-template-columns:repeat(3,1fr);gap:28px 32px">{mt}</div>', '', '02 Logo', 'Misuse')

# ---------- 12 glaze logo
GL = [('Aurore', ('#F3E9D6', '#D6C6A8', '#B79B78')), ('Brume', ('#DCDCC8', '#A9A68A', '#7E7C62')), ('Crépuscule', ('#E8A27E', '#BF6D47', '#8E4A2C')),
      ('Braise', ('#A57B5A', '#6A4A32', '#3E2A1C')), ('Sous-Bois', ('#7E8F62', '#3F4A33', '#232A1C')), ('Minuit', ('#5A4A3E', '#2A211B', '#120E0B'))]
pos = [('30%', '25%'), ('70%', '35%'), ('45%', '70%'), ('25%', '60%'), ('65%', '75%'), ('55%', '30%')]
gt = ''.join(f'<div><div style="height:300px;background:{INK};display:flex;align-items:center;justify-content:center">{logo(None,190,(pos[i][0],pos[i][1],c),f"gl{i}")}</div><div class="lab" style="margin-top:12px;color:#8A8278">{i+1:02d} · {n}</div></div>' for i, (n, c) in enumerate(GL))
page(f'<div class="abs" style="left:64px;top:120px"><span class="lab">02 — Logo</span><h2 style="margin-top:24px">Glaze logo</h2></div>'
     f'<div class="abs" style="left:64px;top:300px;width:400px"><p>On screen the mark can carry the glazes. A soft pool of colour follows the cursor inside the letters, as if glaze were running through them.</p><p>Each time the pointer enters, the next glaze in the sequence appears, so a visitor sees the range one piece at a time. At rest the mark is plain Cream or Ink.</p></div>'
     f'<div class="abs" style="left:540px;right:64px;top:150px;display:grid;grid-template-columns:repeat(3,1fr);gap:24px">{gt}</div>', 'ink', '02 Logo', 'Glaze logo')

# ---------- 13 glaze logo behaviour
page(f'<div class="abs" style="left:64px;top:120px"><span class="lab">02 — Logo</span><h2 style="margin-top:24px">Glaze logo: behaviour</h2></div>'
     f'<div class="abs" style="left:64px;right:64px;top:300px"><table>'
     '<tr><th style="width:220px">State</th><th style="width:520px">Behaviour</th><th>Reason</th></tr>'
     '<tr><td>At rest</td><td>Solid Cream on Ink, or Ink on Cream. Glaze layer hidden.</td><td>The mark must always be readable, before any interaction.</td></tr>'
     '<tr><td>Pointer enters</td><td>Next glaze in the sequence. Aurore → Brume → Crépuscule → Braise → Sous-Bois → Minuit, then repeats.</td><td>A fixed order shows the full range over a few visits.</td></tr>'
     '<tr><td>Pointer moves</td><td>A radial pool of glaze follows the cursor, clipped to the letters.</td><td>Feels like glaze moving on clay, not a colour swap.</td></tr>'
     '<tr><td>Pointer leaves</td><td>Glaze fades out; the mark returns to its solid colour.</td><td>Ends cleanly with no lingering state.</td></tr>'
     '<tr><td>Touch screens</td><td>Plain mark, no glaze.</td><td>There is no hover; a tap must navigate, not animate.</td></tr>'
     '<tr><td>Build</td><td>Gradient drawn inside the logo SVG, masked by the letters. Never a separate canvas.</td><td>Keeps the mark pixel-aligned with no jitter.</td></tr>'
     '</table></div>', '', '02 Logo', 'Behaviour')

# ---------- 14 colour divider
divider('03', 'Colour', 'Three neutrals. The glazes supply all other colour.')

# ---------- 15 core palette
pal = [(INK, 'Ink', '13 11 9', 'Backgrounds, type on cream, the mark.', CREAM), (CREAM, 'Cream', '237 233 225', 'Backgrounds, type on ink, the mark.', INK), (STONE, 'Stone', '138 130 120', 'Labels, captions and rules on Ink only.', INK)]
pc = ''.join(f'<div style="background:{c};color:{t};height:640px;padding:32px;position:relative;border:1px solid #CFC8BC"><h2>{n}</h2><div class="abs mono" style="left:32px;bottom:32px;font-size:14px;line-height:1.8">HEX {c}<br>RGB {r}</div><p class="abs" style="left:32px;bottom:120px;font-size:14px;color:{t};max-width:300px">{u}</p></div>' for c, n, r, u, t in pal)
page(f'<div class="abs" style="left:64px;top:120px"><span class="lab">03 — Colour</span><h2 style="margin-top:24px">Core palette</h2></div>'
     f'<div class="abs" style="left:64px;right:64px;top:250px;display:grid;grid-template-columns:2fr 2fr 1fr;gap:0">{pc}</div>', '', '03 Colour', 'Palette')

# ---------- 16 why + contrast
page(f'<div class="abs" style="left:64px;top:120px"><span class="lab">03 — Colour</span><h2 style="margin-top:24px;max-width:560px">Why not black and white</h2></div>'
     f'<div class="abs" style="left:64px;top:320px;width:540px"><p>Pure black and white are harsh against handmade ceramic and make glazes look flat. Ink is a warm near-black taken from the darkest glaze shadows; Cream is the colour of unglazed clay.</p><p>Both stay warm so the glazes, which are all earth tones, sit in a family rather than against a backdrop.</p></div>'
     f'<div class="abs" style="left:760px;right:64px;top:150px"><span class="lab">Contrast, WCAG 2.2</span><table style="margin-top:16px">'
     '<tr><th>Text</th><th>Background</th><th>Ratio</th><th>Result</th></tr>'
     f'<tr><td>Cream</td><td>Ink</td><td class="mono">16.23</td><td>AAA</td></tr>'
     f'<tr><td>Stone</td><td>Ink</td><td class="mono">5.19</td><td>AA</td></tr>'
     f'<tr><td>Stone</td><td>Cream</td><td class="mono">3.13</td><td>Fails body text. Not used</td></tr>'
     f'<tr><td>#7C7368 (old intro)</td><td>Cream</td><td class="mono">3.85</td><td>Fails. Replaced</td></tr>'
     f'<tr><td>#6B635A (new intro)</td><td>Cream</td><td class="mono">4.88</td><td>AA</td></tr>'
     f'<tr><td>#777777 (old shop)</td><td>#F5F5F3</td><td class="mono">4.10</td><td>Fails. Replaced</td></tr>'
     f'<tr><td>#6F6F6F (new shop)</td><td>#F5F5F3</td><td class="mono">4.60</td><td>AA</td></tr>'
     '</table><p class="mute" style="margin-top:24px;font-size:14px;max-width:none">Every text colour on the site meets AA, 4.5:1. Two greys failed during review and were darkened by the smallest step that passes, so the look did not change.</p></div>',
     '', '03 Colour', 'Contrast')

# ---------- 17 glazes divider (photo grid)
gp = ''.join(f'<div style="text-align:center"><img src="{S}k-{k}-hour.webp" style="height:250px;max-width:100%;object-fit:contain"><h3 style="margin-top:20px">{n}</h3><div class="lab" style="margin-top:6px">{m}</div></div>' for n, m, k, s in GLAZES)
page(f'<div class="abs" style="left:64px;top:120px"><span class="lab">04 — Glazes</span><h2 style="margin-top:24px">Six glazes</h2></div>'
     f'<div class="abs" style="left:64px;right:64px;top:360px;display:grid;grid-template-columns:repeat(6,1fr);gap:16px">{gp}</div>', '', '04 Glazes', 'Range')

# ---------- 18 swatches & meanings
sw = ''.join(f'<tr><td><span style="display:inline-block;width:44px;height:44px;background:{s};vertical-align:middle;margin-right:16px"></span>{n}</td><td>{m}</td><td class="mono">{s}</td></tr>' for n, m, k, s in GLAZES)
page(f'<div class="abs" style="left:64px;top:120px"><span class="lab">04 — Glazes</span><h2 style="margin-top:24px">Names and swatches</h2></div>'
     f'<div class="abs" style="left:64px;top:320px;width:520px"><p>Each glaze is named in French for a time of day or a place in nature. The names describe a mood, not a colour, because no two pieces of the same glaze match exactly.</p><p>Swatches are averaged from product photography. They are for screen selectors and packaging wraps only, never for type.</p></div>'
     f'<div class="abs" style="left:760px;right:64px;top:150px"><table><tr><th>Glaze</th><th>Meaning</th><th>Swatch</th></tr>{sw}</table></div>', '', '04 Glazes', 'Swatches')

# ---------- 19 selector
th = ''.join(f'<div style="text-align:center"><img class="mult" src="{S}t-{k}.webp" style="height:150px"><div class="lab" style="margin-top:10px">{n}</div></div>' for n, m, k, s in GLAZES)
page(f'<div class="abs" style="left:64px;top:120px"><span class="lab">04 — Glazes</span><h2 style="margin-top:24px">Glaze selector</h2></div>'
     f'<div class="abs" style="left:64px;top:320px;width:520px"><p>On the product page, glazes are chosen by picture, not by a flat colour dot. A dot would promise a single colour; the photograph shows the runs and bands the customer will actually receive.</p><p>Order is fixed and goes from lightest to darkest, so the row reads as a gradient from dawn to midnight.</p></div>'
     f'<div class="abs" style="left:760px;right:64px;top:330px;display:grid;grid-template-columns:repeat(6,1fr);gap:8px">{th}</div>', '', '04 Glazes', 'Selector')

# ---------- 20-22 typography
page(f'<div class="abs" style="left:64px;top:120px"><span class="lab">05 — Typography</span></div>'
     f'<div class="abs" style="left:64px;top:220px"><div style="font:200 260px/.85 \'Inter Tight\';letter-spacing:-.06em">Aa</div></div>'
     f'<div class="abs" style="left:760px;top:150px;width:700px"><h2>Inter Tight</h2><div class="lab" style="margin-top:12px">Display · weights 200–400</div>'
     '<p style="margin-top:32px">Used for headlines and large numbers. Its narrow proportions and tight default spacing let big type sit quietly. Light weights match the single stroke of the mark.</p>'
     '<p>Set with negative tracking (−0.03 to −0.06 em) at display sizes. Never bold: weight would shout over the product.</p>'
     f'<div style="margin-top:48px;font:300 48px/1.1 \'Inter Tight\';letter-spacing:-.03em">ABCDEFGHIJKLMNOPQRSTUVWXYZ<br>abcdefghijklmnopqrstuvwxyz<br>0123456789 £ — &amp;</div></div>',
     '', '05 Typography', 'Display')
page(f'<div class="abs" style="left:64px;top:120px"><span class="lab">05 — Typography</span></div>'
     f'<div class="abs" style="left:64px;top:220px;width:640px"><h2>Work Sans</h2><div class="lab" style="margin-top:12px">Body · 400, 500</div>'
     '<p style="margin-top:28px">Used for paragraphs, product details and interface text. Open shapes read well at 13–18 px on screen.</p>'
     f'<div style="margin-top:40px;font:400 22px/1.5 \'Work Sans\'">Every ceramic is shaped and glazed by hand, allowing colour, texture and form to take on a life of their own.</div></div>'
     f'<div class="abs" style="left:840px;top:220px;width:640px"><h2>IBM Plex Mono</h2><div class="lab" style="margin-top:12px">Labels · 400, 500</div>'
     '<p style="margin-top:28px">Used in capitals for labels, measurements, prices in tables and navigation. A monospace makes figures line up and gives the technical drawings a workshop voice.</p>'
     f'<div style="margin-top:40px;font:400 14px/2 \'Plex\';letter-spacing:.14em;text-transform:uppercase">Burn time — about 40 hours<br>Diameter — Ø 80 mm<br>Wax — c. 180 g</div></div>',
     '', '05 Typography', 'Body and labels')
page(f'<div class="abs" style="left:64px;top:120px"><span class="lab">05 — Typography</span><h2 style="margin-top:24px">Type scale</h2></div>'
     f'<div class="abs" style="left:64px;right:64px;top:280px"><table>'
     '<tr><th>Role</th><th>Font</th><th>Size</th><th>Tracking</th><th>Example</th></tr>'
     f'<tr><td>Hero</td><td>Inter Tight 200</td><td class="mono">52–140 px</td><td class="mono">−0.05 em</td><td style="font:200 44px/1 \'Inter Tight\';letter-spacing:-.05em">No two alike</td></tr>'
     f'<tr><td>Section</td><td>Inter Tight 200</td><td class="mono">40–96 px</td><td class="mono">−0.04 em</td><td style="font:200 36px/1 \'Inter Tight\';letter-spacing:-.04em">Two forms.</td></tr>'
     f'<tr><td>Subhead</td><td>Inter Tight 300</td><td class="mono">22–30 px</td><td class="mono">−0.02 em</td><td style="font:300 26px/1 \'Inter Tight\';letter-spacing:-.02em">Letters from the studio.</td></tr>'
     f'<tr><td>Body</td><td>Work Sans 400</td><td class="mono">16–18 px / 1.6</td><td class="mono">0</td><td style="font:400 16px/1.6 \'Work Sans\'">A piece entirely its own.</td></tr>'
     f'<tr><td>Small</td><td>Work Sans 400</td><td class="mono">13–14 px</td><td class="mono">0</td><td style="font:400 13px \'Work Sans\'">Shipping and taxes are worked out at checkout.</td></tr>'
     f'<tr><td>Label</td><td>Plex Mono 400</td><td class="mono">11 px caps</td><td class="mono">+0.14 em</td><td style="font:400 11px \'Plex\';letter-spacing:.14em">SHOP · BAG (0)</td></tr>'
     '</table><p class="mute" style="margin-top:24px;font-size:14px;max-width:none">Display sizes scale fluidly with the viewport (CSS clamp), so headlines keep the same proportion to the page on phone and desktop.</p></div>',
     '', '05 Typography', 'Scale')

# ---------- 23-24 layout
cols12 = ''.join('<div style="background:rgba(181,96,58,.10);border-left:1px solid rgba(181,96,58,.35);border-right:1px solid rgba(181,96,58,.35)"></div>' for _ in range(12))
page(f'<div class="abs" style="left:64px;top:120px"><span class="lab">06 — Layout</span><h2 style="margin-top:24px">Grid</h2></div>'
     f'<div class="abs" style="left:64px;top:320px;width:440px"><p>Twelve columns. The outer margin always equals the gutter: 16 px on phone rising to 48 px on wide screens.</p><p>Equal margin and gutter mean an image can bleed to the edge or sit in the grid with the same rhythm, and nothing ever looks inset by accident.</p></div>'
     f'<div class="abs" style="left:620px;right:64px;top:150px;height:700px;border:1px solid #CFC8BC;padding:0 32px;display:grid;grid-template-columns:repeat(12,1fr);gap:32px">{cols12}</div>'
     f'<div class="abs mono" style="left:620px;top:862px;font-size:12px;color:#B5603A">margin = gutter = clamp(16px, 3.2vw, 48px)</div>', '', '06 Layout', 'Grid')
sp = [4, 8, 16, 24, 32, 48, 64, 96, 128]
spr = ''.join(f'<div style="display:flex;align-items:center;gap:24px;margin-bottom:14px"><span class="mono" style="width:60px;font-size:13px">{s}</span><div style="height:20px;width:{s*3}px;background:{INK}"></div></div>' for s in sp)
page(f'<div class="abs" style="left:64px;top:120px"><span class="lab">06 — Layout</span><h2 style="margin-top:24px">Spacing</h2></div>'
     f'<div class="abs" style="left:64px;top:320px;width:440px"><p>All spacing comes from a base of 8, with 4 for fine adjustments. Large steps roughly double, so space between sections reads as a clear pause rather than a small gap.</p><p>Products get the most space on any page. When in doubt, add space, not elements.</p></div>'
     f'<div class="abs" style="left:760px;top:250px">{spr}</div>', '', '06 Layout', 'Spacing')

# ---------- 25 products
page(f'<div class="abs" style="left:64px;top:120px"><span class="lab">07 — Products</span><h2 style="margin-top:24px">Two sizes, named by burn time</h2></div>'
     f'<div class="abs" style="left:64px;top:320px;width:430px"><p>The range has two forms. They are named by how long they burn, 40 hours and 80 hours, because that is what the customer is choosing between. Size, weight and price follow from it.</p>'
     '<table style="margin-top:32px"><tr><th></th><th>40 hours</th><th>80 hours</th></tr><tr><td>Height</td><td class="mono">84–93 mm</td><td class="mono">151–168 mm</td></tr><tr><td>Diameter</td><td class="mono">Ø 80 mm</td><td class="mono">Ø 80 mm</td></tr><tr><td>Wax</td><td class="mono">c. 180 g</td><td class="mono">c. 370 g</td></tr><tr><td>Price</td><td class="mono">£68</td><td class="mono">£98</td></tr></table></div>'
     f'<div class="abs img" style="left:560px;top:150px;width:470px;height:720px;background-image:url({P}SORA-technical-drawing-40-hours.png);background-size:contain;background-repeat:no-repeat"></div>'
     f'<div class="abs img" style="left:1050px;top:150px;width:470px;height:720px;background-image:url({P}SORA-technical-drawing-80-hours.png);background-size:contain;background-repeat:no-repeat"></div>',
     '', '07 Products', 'Range')
page(f'<div class="abs" style="left:64px;top:120px"><span class="lab">07 — Products</span><h2 style="margin-top:24px">Naming</h2></div>'
     f'<div class="abs" style="left:64px;top:300px;width:620px"><div style="font:200 80px/1 \'Inter Tight\';letter-spacing:-.04em">Sous-Bois,<br>40 hours</div>'
     '<p style="margin-top:40px">Glaze first, then burn time, separated by a comma. The glaze is what makes the piece individual, so it leads.</p></div>'
     f'<div class="abs" style="left:880px;right:64px;top:300px"><table><tr><th>Write</th><th>Not</th></tr>'
     '<tr><td>Sous-Bois, 40 hours</td><td>Sous-Bois Hour</td></tr><tr><td>Minuit, 80 hours</td><td>Minuit Watch</td></tr><tr><td>Crépuscule</td><td>Crepuscule (keep the accent)</td></tr><tr><td>ceramic</td><td>vessel, pot, jar</td></tr><tr><td>40 hours</td><td>40hrs, 40-hour, small</td></tr></table></div>',
     '', '07 Products', 'Naming')

# ---------- 27-29 packaging
page(f'<div class="abs" style="left:64px;top:120px"><span class="lab">08 — Packaging</span><h2 style="margin-top:24px">Boxes</h2></div>'
     f'<div class="abs" style="left:64px;top:320px;width:430px"><p>Rigid greyboard boxes with a lift-off lid. Both sizes share a 96 × 96 mm footprint, so one lid, one insert tool and one shelf position serve the whole range.</p><p>A 20 mm collar rises above the base so the lid seats square every time.</p>'
     '<table style="margin-top:32px"><tr><th></th><th>40 hours</th><th>80 hours</th></tr><tr><td>Box</td><td class="mono">96×96×110</td><td class="mono">96×96×186</td></tr><tr><td>Lid</td><td class="mono" colspan="2">30 deep, shared</td></tr><tr><td>Board</td><td class="mono" colspan="2">1.8 mm greyboard</td></tr></table></div>'
     f'<div class="abs img" style="left:560px;top:120px;width:976px;height:760px;background-image:url({P}SORA-packaging-general-arrangement.png);background-size:contain;background-repeat:no-repeat;background-position:center"></div>',
     '', '08 Packaging', 'General arrangement')
page(f'<div class="abs" style="left:64px;top:120px"><span class="lab">08 — Packaging</span><h2 style="margin-top:24px">Dielines and emboss</h2></div>'
     f'<div class="abs img" style="left:64px;top:250px;width:720px;height:500px;background-image:url({P}SORA-dieline-40-hours-box.png);background-size:contain;background-repeat:no-repeat"></div>'
     f'<div class="abs img" style="left:816px;top:250px;width:720px;height:500px;background-image:url({P}SORA-dieline-80-hours-box.png);background-size:contain;background-repeat:no-repeat"></div>'
     f'<div class="abs" style="left:64px;top:790px;width:1000px"><p style="max-width:none">The mark is blind-embossed on all four walls and the lid, the same size and centred on every face, so the box has no front and looks right whichever way it is placed. No foil, no ink: the wrap is matched to the glaze and the mark is felt as much as seen.</p></div>',
     '', '08 Packaging', 'Dielines')
page(f'<div class="abs" style="left:64px;top:120px"><span class="lab">08 — Packaging</span><h2 style="margin-top:24px">Sketches</h2></div>'
     f'<div class="abs img" style="left:64px;top:250px;width:720px;height:495px;background-image:url({P}SORA-sketches-boxes.png);background-size:cover"></div>'
     f'<div class="abs img" style="left:816px;top:250px;width:720px;height:495px;background-image:url({P}SORA-sketches-candles.png);background-size:cover"></div>'
     f'<div class="abs" style="left:64px;top:790px;width:1000px"><p style="max-width:none">Early studies for the boxes and the two ceramic forms, worked out by hand before the technical drawings.</p></div>',
     '', '08 Packaging', 'Studies')

# ---------- 30-32 photography
page(f'<div class="abs img" style="left:0;top:0;width:1600px;height:1000px;background-image:url({S}mk/night-1-nolight.jpg)"></div>'
     f'<div class="abs" style="left:64px;bottom:96px;color:{CREAM}"><span class="lab" style="color:{CREAM}">09 — Photography</span><h1 style="margin-top:20px">Night</h1></div>', 'ink', '09 Photography', 'Night')
page(f'<div class="abs img" style="left:0;top:0;width:1000px;height:1000px;background-image:url({S}mk/gold-1.jpg)"></div>'
     f'<div class="abs" style="left:1064px;top:120px;width:470px"><span class="lab">09 — Photography</span><h2 style="margin-top:24px">Golden hour</h2>'
     '<table style="margin-top:48px"><tr><th style="width:110px">Light</th><td>One low, warm source. Night: candlelight only. Day: late sun raking across. Never flat studio light, which hides the glaze relief.</td></tr>'
     '<tr><th>Setting</th><td>Stone, plaster and travertine in clay tones. Props never carry colour of their own.</td></tr>'
     '<tr><th>Framing</th><td>Ceramics low in the frame with open space above. Groups of two or three at most.</td></tr>'
     '<tr><th>Edit</th><td>Colour corrected to match the real glaze. No retouching of runs or marks.</td></tr></table></div>',
     '', '09 Photography', 'Golden hour')
pp = ''.join(f'<div class="img" style="height:340px;background-image:url({S}p-{k}-hour.jpg)"></div>' for n, m, k, s in GLAZES[:3]) + \
     ''.join(f'<div class="img" style="height:340px;background-image:url({S}p-{k}-watch.jpg)"></div>' for n, m, k, s in GLAZES[3:])
page(f'<div class="abs" style="left:64px;top:96px"><span class="lab">09 — Photography</span><h2 style="margin-top:16px">Product shots</h2></div>'
     f'<div class="abs" style="left:64px;top:226px;display:grid;grid-template-columns:repeat(3,272px);gap:12px">{pp}</div>'
     f'<div class="abs" style="left:1000px;top:236px;width:460px"><p>One piece, centred, on a warm off-white (#F2EFEA) with a soft natural shadow. Shot from slightly above so the rim and the inside glaze are visible.</p><p>Every glaze and size is shot identically, so the only difference between images is the piece itself.</p><p class="mono" style="margin-top:24px;font-size:12px;color:{STONE};letter-spacing:.1em">4:5 · 1280 × 1600 · #F2EFEA</p></div>',
     '', '09 Photography', 'Product')

# ---------- 33 film
page(f'<div class="abs img" style="left:0;top:0;width:1600px;height:800px;background-image:url({S}film-poster.jpg)"></div>'
     f'<div class="abs" style="left:64px;top:840px"><span class="lab" style="color:{STONE}">10 — Film</span><h3 style="margin-top:12px;font-size:30px;font-weight:300">Every piece starts with a little uncertainty.</h3></div>'
     f'<div class="abs" style="left:880px;top:840px;width:650px"><p style="font-size:14px;max-width:none">A 34-second film follows a ceramic from clay to flame. Shot in daylight, warm and close, so texture leads. It plays muted on loop on the homepage, with one line of subtitle per scene, and must make sense without sound.</p><p class="mono" style="font-size:12px;color:{STONE};letter-spacing:.1em;margin-top:10px">34 s · 1920 × 960 · 24 fps · muted loop</p></div>',
     'ink', '10 Film', 'Film')

# ---------- 34-36 website
dsk = ['01-home-hero', '02-home-night', '03-home-intro', '04-home-drawings', '08-shop', '09-product']
dg = ''.join(f'<div class="frame img" style="height:268px;background-image:url({GR}desktop-{d}.png)"></div>' for d in dsk)
page(f'<div class="abs" style="left:64px;top:96px"><span class="lab">11 — Website</span><h2 style="margin-top:16px">Desktop</h2></div>'
     f'<div class="abs" style="left:64px;right:64px;top:210px;display:grid;grid-template-columns:repeat(3,1fr);gap:24px">{dg}</div>', 'ink', '11 Website', 'Desktop')
mob = ['01-home-hero', '03-home-intro', '04-home-drawings', '08-shop', '09-product']
mg = ''.join(f'<div class="mframe img" style="height:600px;background-image:url({GR}mobile-{d}.png);background-position:top"></div>' for d in mob)
page(f'<div class="abs" style="left:64px;top:96px"><span class="lab">11 — Website</span><h2 style="margin-top:16px">Mobile</h2></div>'
     f'<div class="abs" style="left:64px;right:64px;top:230px;display:grid;grid-template-columns:repeat(5,1fr);gap:28px">{mg}</div>', '', '11 Website', 'Mobile')
page(f'<div class="abs" style="left:64px;top:120px"><span class="lab">11 — Website</span><h2 style="margin-top:24px">Structure and interaction</h2></div>'
     f'<div class="abs" style="left:64px;top:300px;width:660px"><span class="lab">Homepage order</span><table style="margin-top:12px">'
     '<tr><td class="mono">1</td><td>Glaze film hero</td><td class="mute">Colour first, before any words.</td></tr>'
     '<tr><td class="mono">2</td><td>Night photograph</td><td class="mute">The product in use.</td></tr>'
     '<tr><td class="mono">3</td><td>No two alike</td><td class="mute">The idea, in one paragraph.</td></tr>'
     '<tr><td class="mono">4</td><td>Two forms</td><td class="mute">Drawings answer “how big?”.</td></tr>'
     '<tr><td class="mono">5</td><td>Golden hour</td><td class="mute">The product by day.</td></tr>'
     '<tr><td class="mono">6</td><td>Film</td><td class="mute">How it is made.</td></tr>'
     '<tr><td class="mono">7</td><td>Footer, letters</td><td class="mute">One ask: join the list.</td></tr></table></div>'
     f'<div class="abs" style="left:820px;top:300px;right:64px"><span class="lab">Interactions</span><table style="margin-top:12px">'
     '<tr><td>Glaze logo</td><td class="mute">Next glaze on each hover (page 13).</td></tr>'
     '<tr><td>Drawings</td><td class="mute">Move across a drawing to measure it; left half shows the section.</td></tr>'
     '<tr><td>Product image</td><td class="mute">Drag to turn the ceramic.</td></tr>'
     '<tr><td>Selector</td><td class="mute">Glaze by photograph, size by burn time.</td></tr>'
     '<tr><td>Scrolling</td><td class="mute">Smoothed, never hijacked; motion respects reduced-motion settings.</td></tr></table></div>',
     '', '11 Website', 'Interaction')

# ---------- 37 voice
rules = [('Short sentences.', 'One idea each.'), ('Plain words.', '“Hand-poured”, not “artisanal”.'), ('Describe, don’t boast.', 'Say what the glaze does; let the reader decide it is beautiful.'),
         ('Ceramic, not vessel.', 'The everyday word.'), ('No brand name in copy.', 'The mark is already on the page.'), ('British spelling.', 'Colour, centred, glaze.')]
rv = ''.join(f'<div style="border-top:1px solid #CFC8BC;padding:14px 0"><h3 style="font-size:20px">{a}</h3><p class="mute" style="font-size:14px;margin-top:4px">{b}</p></div>' for a, b in rules)
page(f'<div class="abs" style="left:64px;top:120px"><span class="lab">12 — Voice</span><h2 style="margin-top:24px">Calm, exact, warm</h2></div>'
     f'<div class="abs" style="left:64px;top:300px;width:600px">{rv}</div>'
     f'<div class="abs" style="left:880px;top:300px;right:64px"><span class="lab">Approved lines</span>'
     f'<div style="margin-top:20px;font:200 44px/1.15 \'Inter Tight\';letter-spacing:-.03em">No two alike</div>'
     f'<div style="margin-top:22px;font:200 30px/1.2 \'Inter Tight\';letter-spacing:-.02em">Every piece starts with a little uncertainty.</div>'
     f'<div style="margin-top:22px;font:200 30px/1.2 \'Inter Tight\';letter-spacing:-.02em">A piece entirely its own, and entirely yours.</div>'
     f'<div style="margin-top:22px;font:200 30px/1.2 \'Inter Tight\';letter-spacing:-.02em">Letters from the studio.</div></div>',
     '', '12 Voice', 'Voice')

# ---------- 38 back
page(f'<div class="abs" style="left:50%;top:50%;transform:translate(-50%,-56%)">{logo(CREAM,140)}</div><div class="abs lab" style="left:0;right:0;bottom:56px;text-align:center">© 2026</div>', 'ink', foot=False)

if __name__ == '__main__':
  html = f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(pages)}</body></html>'
  open('/home/claude/brand/guidelines.html', 'w').write(html)
  print('pages', N[0])

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files'])
        pg = await b.new_page(viewport={'width': 1600, 'height': 1000}, device_scale_factor=1.5)
        await pg.goto('file:///home/claude/brand/guidelines.html', wait_until='networkidle')
        await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(1200)
        await pg.pdf(path='/home/claude/brand/SORA-brand-guidelines.pdf', width='1600px', height='1000px', print_background=True, prefer_css_page_size=True)
        if '--png' in sys.argv:
            secs = await pg.query_selector_all('.pg')
            for i, s in enumerate(secs):
                await s.screenshot(path=f'/home/claude/brand/png/p{i+1:02d}.png')
        await b.close()
if __name__ == '__main__':
    asyncio.run(main())
