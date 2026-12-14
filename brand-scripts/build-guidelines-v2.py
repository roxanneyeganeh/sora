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
.hd{{position:absolute;left:64px;right:64px;top:40px;display:flex;justify-content:space-between;font:400 13px/1 'Work Sans';color:{STONE}}}
.ft{{position:absolute;left:64px;right:64px;bottom:36px;display:flex;justify-content:space-between;font:400 13px/1 'Work Sans';color:{STONE}}}
.lab{{font:400 13px/1.4 'Work Sans';color:{STONE}}}
h1{{font:250 112px/.95 'Inter Tight';letter-spacing:-.045em}}
h2{{font:300 56px/1 'Inter Tight';letter-spacing:-.035em}}
h3{{font:400 24px/1.15 'Inter Tight';letter-spacing:-.02em}}
p{{font:400 16px/1.6 'Work Sans';max-width:520px}}
p+p{{margin-top:14px}}
.mute{{color:#6B635A}} .ink .mute{{color:{STONE}}}
.rule{{}}
table{{border-collapse:collapse;width:100%;font:400 14px/1.4 'Work Sans'}}
td,th{{text-align:left;padding:9px 24px 9px 0;vertical-align:top}}
th{{font:400 13px/1.4 'Work Sans';color:{STONE}}}
.ink td,.ink th{{border-color:#2E2823}}
.mono{{font-family:'Plex'}}
.abs{{position:absolute}}
.img{{background-size:cover;background-position:center}}
.frame{{border:1.5px solid #4A433C;border-radius:10px;overflow:hidden}}
.mframe{{border:1.5px solid #BDB5A8;border-radius:22px;overflow:hidden}}
.mult{{mix-blend-mode:multiply}}
.tx>p:first-child,.tx>h3:first-child,.tx>span:first-child,.tx>.lab:first-child,.tx>div>span.lab:first-child,.tx>div>h3:first-child{{text-box:trim-start cap alphabetic}}
.tx>table:first-child tr:first-child>*{{padding-top:0;text-box:trim-start cap alphabetic}}
"""

pages = []
START = {}
FOOT = 'Brand guidelines · 2026'
N = [0]
def page(inner, cls='', sec='', title='', foot=True):
    N[0] += 1
    hd = f'<div class="hd"><span>{sec}</span></div>' if sec else ''
    if sec[:2].isdigit() and sec[:2] not in START: START[sec[:2]] = N[0]
    ft = f'<div class="ft"><span></span><span>{N[0]:02d}</span></div>' if foot else ''
    pages.append(f'<section class="pg {cls}">{hd}{inner}{ft}</section>')

def divider(num, name, line, cls='ink'):
    page(f'<div class="abs" style="left:64px;top:120px" class="lab"><span class="lab">{num}</span></div>'
         f'<div class="abs" style="left:64px;bottom:120px"><h1>{name}</h1><p class="mute" style="margin-top:28px;font-size:18px;max-width:560px">{line}</p></div>', cls, num, name)

# ---------- 01 cover
page(f'<div class="abs" style="left:50%;top:50%;transform:translate(-50%,-56%)">{logo(CREAM,300)}</div>'
     f'<div class="abs lab" style="left:64px;bottom:56px">Brand guidelines</div><div class="abs lab" style="right:64px;bottom:56px">Edition 1 · December 2026</div>', 'ink', foot=False)

# ===== layout system =====
L = 'border:1px solid #CFC8BC'
TT = 96            # title top
T = 232            # content top line
H = 672            # content height (232 to 904)
RX = 566           # right column x (12-col grid, col 5)
RW = 970           # right column width
LW = 440           # left column width
HX = 816           # half split x (col 7)
def title(t, cls=''):
    return f'<div class="abs" style="left:64px;top:{TT}px"><h2>{t}</h2></div>'
def left(html, w=LW, top=None):
    return f'<div class="abs tx" style="left:64px;top:{T if top is None else top}px;width:{w}px">{html}</div>'
def at(x, html, w=None, top=None, extra=''):
    ww = f'width:{w}px;' if w else 'right:64px;'
    return f'<div class="abs tx" style="left:{x}px;top:{T if top is None else top}px;{ww}{extra}">{html}</div>'
def img(src, x, w, top=None, line=True):
    return f'<img class="abs" src="{src}" style="left:{x}px;top:{T if top is None else top}px;width:{w}px;height:auto;{L if line else ""}">'

# ---------- 02 contents
toc = [('00', 'Introduction'), ('01', 'Idea'), ('02', 'Logo'), ('03', 'Colour'), ('04', 'Glazes'), ('05', 'Typography'), ('06', 'Layout'), ('07', 'Products'), ('08', 'Packaging'), ('09', 'Photography'), ('10', 'Film'), ('11', 'Website'), ('12', 'Voice')]
page(title('Contents') + at(HX, '@@TOC@@'), '', 'Contents')

# ---------- 03 intro
page(title('How to use this document')
     + at(64, '<p style="font-size:20px;line-height:1.55;max-width:640px">These guidelines set out how the brand looks, sounds and behaves, and why each decision was made. They cover the mark, colour, type, layout, product naming, packaging, photography, film, website and voice.</p>'
              '<p style="font-size:20px;line-height:1.55;max-width:640px;margin-top:20px">Where a rule has a reason, the reason is given. For anything not covered, follow the reasoning.</p>'),
     '', '00 Introduction')

# ---------- 04 idea
page(title('No two alike')
     + left('<p style="font-size:18px">Every ceramic is shaped and glazed by hand, allowing colour, texture and form to take on a life of their own. Each one holds a hand-poured candle, but its beauty lasts well beyond the flame. A piece entirely its own, and entirely yours.</p>')
     + img(f'{S}mk/night-1-nolight.jpg', RX, RW), '', '01 Idea')

# ---------- 05 principles
pr = [('01', 'The glaze carries the colour', 'The brand palette is near-neutral so that the six glazes are the only saturated colour anywhere. Nothing competes with the ceramic.'),
      ('02', 'Shown as it is', 'Photography is lit, not retouched. Runs, pinholes and raw foot rings stay in.'),
      ('03', 'Space around each piece', 'One object per frame, with generous margins. Each piece is seen on its own.')]
cols = ''.join(f'<div><span class="lab">{a}</span><h3 style="margin:20px 0 16px;font-size:34px;font-weight:300;max-width:380px">{b}</h3><p style="max-width:400px">{c}</p></div>' for a, b, c in pr)
page(title('Three principles') + at(64, cols, extra='display:grid;grid-template-columns:repeat(3,1fr);gap:32px'), '', '01 Idea')

# ---------- 06 wordmark
page(title('Wordmark')
     + left('<p>Four letters are stacked two over two to make a square block that sits on every face of the box and in a small avatar.</p>'
            '<p>Every stroke is the same weight. The O is a true circle. The S, R and A are built from straight lines and arcs so they feel made rather than typeset.</p>'
            '<p>The open counters stay generous at small sizes and survive blind embossing, where there is no ink to help legibility.</p>')
     + at(RX, logo(INK, 440), w=RW, extra=f'height:{H}px;display:flex;align-items:center;justify-content:center;{L}'), '', '02 Logo')

# ---------- 07 construction
page(title('Construction')
     + left('<table><tr><th>Element</th><th>Value</th><th>Reason</th></tr>'
            '<tr><td>Cap height</td><td class="mono">120</td><td>The base unit everything is measured from.</td></tr>'
            '<tr><td>Stroke</td><td class="mono">10</td><td>One twelfth of cap height. Holds up when blind-embossed.</td></tr>'
            '<tr><td>Row gap</td><td class="mono">30</td><td>A quarter of cap height. Keeps the two rows reading as one block.</td></tr>'
            '<tr><td>O</td><td class="mono">r 56</td><td>A true circle, full cap height.</td></tr>'
            '<tr><td>A crossbar</td><td class="mono">81</td><td>Placed low, giving the A a wide base.</td></tr></table>')
     + at(RX, f'<img src="file:///home/claude/grid/SORA-logo-construction-F2EFEA-4x5-4K.png" style="height:{H-2}px;width:auto;display:block">', w=RW, extra=f'height:{H}px;background:#F2EFEA;{L};display:flex;justify-content:center'), '', '02 Logo')

# ---------- 08 clear space
cs = 300
pad = round(cs*232/278*112/232)
xm = 'class="mono abs" style="font-size:12px;color:#B5603A;'
page(title('Clear space and size')
     + left('<p>Clear space on every side equals the width of the O, marked x. Nothing enters that zone: no type, no image edge, no other mark.</p><p>The O scales with the mark, so the rule holds at any size.</p>'
            '<table style="margin-top:32px"><tr><th>Minimum size</th><th>Height</th></tr><tr><td>Screen</td><td class="mono">40 px</td></tr><tr><td>Print</td><td class="mono">10 mm</td></tr><tr><td>Blind emboss</td><td class="mono">22 mm</td></tr></table>')
     + at(RX, f'<div style="position:relative;display:inline-block;padding:{pad}px;outline:1px solid #B5603A55">{logo(INK,cs)}'
              f'<span {xm}top:8px;left:50%">x</span><span {xm}left:8px;top:50%">x</span><span {xm}right:8px;top:50%">x</span><span {xm}bottom:8px;left:50%">x</span></div>', w=RW, extra=f'height:{H}px;{L};display:flex;align-items:center;justify-content:center'),
     '', '02 Logo')

# ---------- 09 logo colour
tiles = [(INK, CREAM, 'Primary', 'Cream on Ink'), (CREAM, INK, 'Secondary', 'Ink on Cream'), (None, CREAM, 'On photography', 'Cream on dark images only')]
tl = ''
for bg, fg, a, b in tiles:
    bgs = f'background:{bg}' if bg else f'background-image:url({S}mk/night-1-nolight.jpg);background-size:cover;background-position:center'
    pos = 'align-items:center;justify-content:center' if bg else 'align-items:flex-start;justify-content:flex-start;padding:22px'
    tl += f'<div><div style="aspect-ratio:1600/1002;{bgs};display:flex;{pos};{L}">{logo(fg,160 if bg else 64)}</div><div style="margin-top:16px" class="lab">{a}</div><h3 style="margin-top:6px">{b}</h3></div>'
page(title('Colour')
     + at(64, tl, extra='display:grid;grid-template-columns:repeat(3,1fr);gap:32px')
     + at(64, '<p class="mute" style="font-size:14px;max-width:none">Ink and Cream only. Glaze colour appears in the mark only on screen, as the glaze logo.</p>', top=T+400),
     '', '02 Logo')

# ---------- 10 misuse
mis = [('transform:scaleX(1.4)', 'Do not stretch', 'Distortion breaks the true circle of the O.'),
       ('transform:rotate(-12deg)', 'Do not rotate', 'The block is built on a level baseline.'),
       ('filter:drop-shadow(8px 8px 6px rgba(0,0,0,.45))', 'No effects', 'No shadows, bevels or gradients.'),
       ('', 'No other colours', 'Colour belongs to the glaze.'),
       ('', 'Do not re-set in a font', 'The letters are drawn; a typeface loses the single stroke.'),
       ('', 'Do not crowd', 'Keep the clear space of one O on every side.')]
mt = ''
for i, (st, a, b) in enumerate(mis):
    if i == 3: mk = logo('#BF6D47', 140)
    elif i == 4: mk = '<div style="font:700 64px/1 Georgia,serif;text-align:center">SO<br>RA</div>'
    elif i == 5: mk = f'<div style="position:relative">{logo(INK,140)}<div class="abs" style="left:90px;top:28px;font:300 32px/1 \'Inter Tight\'">Candles</div></div>'
    else: mk = f'<div style="{st}">{logo(INK,140)}</div>'
    mt += (f'<div><div style="height:228px;{L};display:flex;align-items:center;justify-content:center;position:relative;overflow:hidden">{mk}'
           f'<svg class="abs" style="left:0;top:0" width="100%" height="100%" preserveAspectRatio="none" viewBox="0 0 100 100"><line x1="0" y1="100" x2="100" y2="0" stroke="#B5603A" stroke-width=".4" vector-effect="non-scaling-stroke"/></svg></div>'
           f'<h3 style="margin-top:14px;font-size:20px">{a}</h3><p class="mute" style="font-size:14px;margin-top:4px">{b}</p></div>')
page(title('Misuse') + at(64, mt, extra='display:grid;grid-template-columns:repeat(3,1fr);gap:32px 32px'), '', '02 Logo')

# ---------- 11 glaze logo
GL = [('Aurore', ('#F3E9D6', '#D6C6A8', '#B79B78')), ('Brume', ('#DCDCC8', '#A9A68A', '#7E7C62')), ('Crépuscule', ('#E8A27E', '#BF6D47', '#8E4A2C')),
      ('Braise', ('#A57B5A', '#6A4A32', '#3E2A1C')), ('Sous-Bois', ('#7E8F62', '#3F4A33', '#232A1C')), ('Minuit', ('#5A4A3E', '#2A211B', '#120E0B'))]
gpos = [('30%', '25%'), ('70%', '35%'), ('45%', '70%'), ('25%', '60%'), ('65%', '75%'), ('55%', '30%')]
gt = ''.join(f'<div><div style="height:282px;background:#161310;display:flex;align-items:center;justify-content:center">{logo(None,180,(gpos[i][0],gpos[i][1],c),f"gl{i}")}</div><div class="lab" style="margin-top:10px">{i+1:02d} · {n}</div></div>' for i, (n, c) in enumerate(GL))
page(title('Glaze logo')
     + left('<p>On screen, glaze pools inside the letters under the cursor. Each hover shows the next glaze in this order.</p>')
     + at(RX, gt, w=RW, extra='display:grid;grid-template-columns:repeat(3,1fr);gap:24px'), 'ink', '02 Logo')

# ---------- 12 behaviour
page(title('Glaze logo: behaviour')
     + at(64, '<table><tr><th style="width:220px">State</th><th style="width:560px">Behaviour</th><th>Reason</th></tr>'
     '<tr><td>At rest</td><td>Solid Cream on Ink, or Ink on Cream. Glaze layer hidden.</td><td>The mark is always readable.</td></tr>'
     '<tr><td>Pointer enters</td><td>Next glaze in the sequence. Aurore → Brume → Crépuscule → Braise → Sous-Bois → Minuit, then repeats.</td><td>A fixed order shows the full range over a few visits.</td></tr>'
     '<tr><td>Pointer moves</td><td>A radial pool of glaze follows the cursor, clipped to the letters.</td><td>Matches how glaze flows.</td></tr>'
     '<tr><td>Pointer leaves</td><td>Glaze fades out; the mark returns to its solid colour.</td><td>Returns to the plain mark.</td></tr>'
     '<tr><td>Touch screens</td><td>Plain mark, no glaze.</td><td>A tap navigates.</td></tr>'
     '<tr><td>Build</td><td>Gradient drawn inside the logo SVG, masked by the letters. Never a separate canvas.</td><td>Keeps the gradient aligned to the letters.</td></tr></table>'),
     '', '02 Logo')

# ---------- 13 core palette
pal = [(INK, 'Ink', '13 11 9', 'Backgrounds, type on cream, the mark.', CREAM), (CREAM, 'Cream', '237 233 225', 'Backgrounds, type on ink, the mark.', INK), (STONE, 'Stone', '138 130 120', 'Labels, captions and rules on Ink only.', INK)]
pc = ''.join(f'<div style="background:{c};color:{t};height:{H}px;padding:32px;position:relative;{L}"><h2>{n}</h2><p class="abs" style="left:32px;bottom:120px;font-size:14px;color:{t};max-width:300px">{u}</p><div class="abs mono" style="left:32px;bottom:32px;font-size:14px;line-height:1.8">HEX {c}<br>RGB {r}</div></div>' for c, n, r, u, t in pal)
page(title('Core palette') + at(64, pc, extra='display:grid;grid-template-columns:2fr 2fr 1fr'), '', '03 Colour')

# ---------- 14 ink and cream + contrast
page(title('Ink and Cream')
     + left('<p>Pure black and white are harsh against handmade ceramic and make glazes look flat. Ink is a warm near-black taken from the darkest glaze shadows; Cream is the colour of unglazed clay.</p>')
     + at(RX, '<table><tr><th>Text</th><th>Background</th><th>Ratio</th><th>WCAG 2.2</th></tr>'
     '<tr><td>Cream</td><td>Ink</td><td class="mono">16.23</td><td>AAA</td></tr>'
     '<tr><td>Stone</td><td>Ink</td><td class="mono">5.19</td><td>AA</td></tr>'
     '<tr><td>Stone</td><td>Cream</td><td class="mono">3.13</td><td>Not for text on Cream</td></tr>'
     '<tr><td>#6B635A, body on Cream</td><td>Cream</td><td class="mono">4.88</td><td>AA</td></tr>'
     '<tr><td>#6F6F6F, shop text</td><td>#F5F5F3</td><td class="mono">4.60</td><td>AA</td></tr></table>'
     '<p class="mute" style="margin-top:20px;font-size:14px;max-width:none">Every text colour on the site meets AA, 4.5:1.</p>', w=RW),
     '', '03 Colour')

# ---------- 15 six glazes
gp = ''.join(f'<div><div style="{L};height:300px;display:flex;align-items:center;justify-content:center"><img src="{S}k-{k}-hour.webp" style="height:220px;max-width:88%;object-fit:contain"></div><h3 style="margin-top:16px">{n}</h3></div>' for n, m, k, s in GLAZES)
page(title('Six glazes') + at(64, gp, extra='display:grid;grid-template-columns:repeat(6,1fr);gap:16px'), '', '04 Glazes')

# ---------- 16 names and swatches
sw = ''.join(f'<div><div style="aspect-ratio:1;background:{s};{L}"></div><h3 style="margin-top:14px;font-size:20px">{n}</h3><div class="lab" style="margin-top:4px">{m}</div><div class="mono" style="margin-top:8px;font-size:13px">{s}</div></div>' for n, m, k, s in GLAZES)
page(title('Names and swatches')
     + left('<p>Each glaze is named in French for a time of day or a place in nature. The names describe a mood, because no two pieces match exactly.</p><p>Swatches are for packaging wraps and production only, never for type.</p>')
     + at(RX, sw, w=RW, extra='display:grid;grid-template-columns:repeat(6,1fr);gap:16px'), '', '04 Glazes')

# ---------- 17 selector
th = ''.join(f'<div style="{L};height:150px;display:flex;align-items:center;justify-content:center"><img class="mult" src="{S}t-{k}.webp" style="height:116px;max-width:86%;object-fit:contain"></div>' for n, m, k, s in GLAZES)
page(title('Glaze selector')
     + left('<p>Glazes are chosen by photograph, never by a flat colour dot. Only a photograph shows the runs and bands.</p><p>Fixed order, Aurore to Minuit.</p>')
     + at(RX, th, w=RW, extra='display:grid;grid-template-columns:repeat(6,1fr);gap:16px'), '', '04 Glazes')

# ---------- 18 inter tight
page(title('Inter Tight')
     + left('<div class="lab">Display · weights 200–400</div><p style="margin-top:16px">Used for headlines and large numbers. Its narrow proportions and tight default spacing hold together at large sizes. Light weights match the single stroke of the mark.</p><p>Set with negative tracking (−0.03 to −0.06 em) at display sizes. No bold.</p>')
     + at(RX, '<div style="font:200 240px/.8 \'Inter Tight\';letter-spacing:-.06em">Aa</div>'
              '<div style="margin-top:56px;font:300 46px/1.12 \'Inter Tight\';letter-spacing:-.03em">ABCDEFGHIJKLMNOPQRSTUVWXYZ<br>abcdefghijklmnopqrstuvwxyz<br>0123456789 £ &amp;</div>', w=RW),
     '', '05 Typography')

# ---------- 19 work sans + plex
page(title('Text and labels')
     + at(64, '<h3 style="font-size:34px;font-weight:300">Work Sans</h3><div class="lab" style="margin-top:8px">Body · 400, 500</div>'
              '<p style="margin-top:20px">Used for paragraphs, product details and interface text. Open shapes read well at 13–18 px on screen.</p>'
              '<div style="margin-top:40px;font:400 22px/1.5 \'Work Sans\'">Every ceramic is shaped and glazed by hand, allowing colour, texture and form to take on a life of their own.</div>', w=640)
     + at(HX, '<h3 style="font-size:34px;font-weight:300">IBM Plex Mono</h3><div class="lab" style="margin-top:8px">Labels · 400, 500</div>'
              '<p style="margin-top:20px">Used in capitals for labels, measurements, prices in tables and navigation. Figures line up in columns.</p>'
              '<div style="margin-top:40px;font:400 14px/2 \'Plex\';letter-spacing:.14em;text-transform:uppercase">Burn time: about 40 hours<br>Diameter: Ø 80 mm<br>Wax: c. 180 g</div>', w=640),
     '', '05 Typography')

# ---------- 20 type scale
page(title('Type scale')
     + at(64, '<table><tr><th>Role</th><th>Font</th><th>Size</th><th>Tracking</th><th>Example</th></tr>'
     f'<tr><td>Hero</td><td>Inter Tight 200</td><td class="mono">52–140 px</td><td class="mono">−0.05 em</td><td style="font:200 44px/1 \'Inter Tight\';letter-spacing:-.05em">No two alike</td></tr>'
     f'<tr><td>Section</td><td>Inter Tight 200</td><td class="mono">40–96 px</td><td class="mono">−0.04 em</td><td style="font:200 36px/1 \'Inter Tight\';letter-spacing:-.04em">Two forms.</td></tr>'
     f'<tr><td>Subhead</td><td>Inter Tight 300</td><td class="mono">22–30 px</td><td class="mono">−0.02 em</td><td style="font:300 26px/1 \'Inter Tight\';letter-spacing:-.02em">Letters from the studio.</td></tr>'
     f'<tr><td>Body</td><td>Work Sans 400</td><td class="mono">16–18 px / 1.6</td><td class="mono">0</td><td style="font:400 16px/1.6 \'Work Sans\'">A piece entirely its own.</td></tr>'
     f'<tr><td>Small</td><td>Work Sans 400</td><td class="mono">13–14 px</td><td class="mono">0</td><td style="font:400 13px \'Work Sans\'">Shipping and taxes are worked out at checkout.</td></tr>'
     f'<tr><td>Label</td><td>Plex Mono 400</td><td class="mono">11 px caps</td><td class="mono">+0.14 em</td><td style="font:400 11px \'Plex\';letter-spacing:.14em">SHOP · BAG (0)</td></tr></table>'
     '<p class="mute" style="margin-top:20px;font-size:14px;max-width:none">Display sizes scale with the screen width, so headlines keep the same proportion on phone and desktop.</p>'),
     '', '05 Typography')

# ---------- 21 grid
cols12 = ''.join('<div style="background:rgba(181,96,58,.10);border-left:1px solid rgba(181,96,58,.35);border-right:1px solid rgba(181,96,58,.35)"></div>' for _ in range(12))
page(title('Grid')
     + left('<p>Twelve columns. The outer margin always equals the gutter: 16 px on phone rising to 48 px on wide screens.</p><p>Equal margin and gutter mean an image can bleed to the edge or sit in the grid with the same rhythm.</p>'
            '<p class="mono" style="margin-top:24px;font-size:12px;color:#B5603A">margin = gutter = clamp(16px, 3.2vw, 48px)</p>')
     + at(RX, cols12, w=RW, extra=f'height:{H}px;{L};padding:0 32px;display:grid;grid-template-columns:repeat(12,1fr);gap:32px'), '', '06 Layout')

# ---------- 22 spacing
sp = [4, 8, 16, 24, 32, 48, 64, 96, 128]
spr = ''.join(f'<div style="display:flex;align-items:center;gap:24px;margin-bottom:14px"><span class="mono" style="width:60px;font-size:13px">{v}</span><div style="height:20px;width:{v*3}px;background:{INK}"></div></div>' for v in sp)
page(title('Spacing')
     + left('<p>All spacing comes from a base of 8, with 4 for fine adjustments.</p><p>Products get the most space on any page.</p>')
     + at(RX, f'<div>{spr}</div>', w=RW, extra=f'height:{H}px;{L};display:flex;align-items:center;justify-content:center'), '', '06 Layout')

# ---------- 23 two sizes
dw = (RW - 16) // 2
page(title('Two sizes')
     + left('<p>The range has two forms. They are named by how long they burn, 40 hours and 80 hours, because that is what the customer is choosing between. Size, weight and price follow from it.</p>'
            '<table style="margin-top:28px"><tr><th></th><th>40 hours</th><th>80 hours</th></tr><tr><td>Height</td><td class="mono">84–93 mm</td><td class="mono">151–168 mm</td></tr><tr><td>Diameter</td><td class="mono">Ø 80 mm</td><td class="mono">Ø 80 mm</td></tr><tr><td>Wax</td><td class="mono">c. 180 g</td><td class="mono">c. 370 g</td></tr><tr><td>Price</td><td class="mono">£68</td><td class="mono">£98</td></tr></table>')
     + img(f'{P}SORA-technical-drawing-40-hours.png', RX, dw) + img(f'{P}SORA-technical-drawing-80-hours.png', RX + dw + 16, dw),
     '', '07 Products')

# ---------- 24 naming
page(title('Naming')
     + left('<div style="font:200 72px/1 \'Inter Tight\';letter-spacing:-.04em">Sous-Bois,<br>40 hours</div><p style="margin-top:32px">Glaze first, then burn time, separated by a comma. The glaze is what makes the piece individual, so it leads.</p>')
     + at(RX, '<table><tr><th>Write</th><th>Not</th></tr><tr><td>Sous-Bois, 40 hours</td><td>Sous-Bois Hour</td></tr><tr><td>Minuit, 80 hours</td><td>Minuit Watch</td></tr><tr><td>Crépuscule</td><td>Crepuscule (keep the accent)</td></tr><tr><td>40 hours</td><td>40hrs, 40-hour, small</td></tr></table>', w=RW),
     '', '07 Products')

# ---------- 25 boxes
page(title('Boxes')
     + left('<p>Rigid greyboard boxes with a lift-off lid. Both sizes share a 96 × 96 mm footprint, so one lid, one insert tool and one shelf position serve the whole range.</p>')
     + img(f'{P}SORA-packaging-general-arrangement.png', RX, RW), '', '08 Packaging')

# ---------- 26 dielines
hw = (1472 - 32) // 2
page(title('Dielines and emboss')
     + img(f'{P}SORA-dieline-40-hours-box.png', 64, hw) + img(f'{P}SORA-dieline-80-hours-box.png', 64 + hw + 32, hw)
     + at(64, '<p style="max-width:none">The mark is blind-embossed on all four walls and the lid, the same size and centred on every face, so the box has no front. No foil, no ink: the wrap is matched to the glaze and the mark is felt as much as seen.</p>', w=1000, top=T + round(hw/1.4545) + 28),
     '', '08 Packaging')

# ---------- 27 sketches
page(title('Sketches')
     + img(f'{P}SORA-sketches-boxes.png', 64, hw) + img(f'{P}SORA-sketches-candles.png', 64 + hw + 32, hw), '', '08 Packaging')

# ---------- 28 night
page(f'<div class="abs" style="left:0;top:0;width:1600px;height:1000px;background:{INK} url({S}mk/night-1-nolight.jpg) center/contain no-repeat"></div>'
     f'<div class="abs" style="left:64px;bottom:96px;color:{CREAM}"><h1>Night</h1></div>', 'ink', '09 Photography')

# ---------- 29 golden hour
page(title('Golden hour')
     + left('<table><tr><th style="width:84px">Light</th><td>One low, warm source. Night: candlelight only. Day: late sun raking across. Never flat studio light, which hides the glaze relief.</td></tr>'
     '<tr><th>Setting</th><td>Stone, plaster and travertine in clay tones. Props never carry colour of their own.</td></tr>'
     '<tr><th>Framing</th><td>Ceramics low in the frame with open space above. Groups of two or three at most.</td></tr>'
     '<tr><th>Edit</th><td>Colour corrected to match the real glaze. No retouching of runs or marks.</td></tr></table>')
     + img(f'{S}mk/gold-1.jpg', RX, RW), '', '09 Photography')

# ---------- 30 product shots
pp = ''.join(f'<img src="{S}p-{k}-{"hour" if i < 3 else "watch"}.jpg" style="width:100%;height:auto;display:block;{L}">' for i, (n, m, k, s_) in enumerate(GLAZES))
pw6 = (1472 - 5*16) / 6
page(title('Product shots')
     + at(64, pp, extra='display:grid;grid-template-columns:repeat(6,1fr);gap:16px')
     + left(f'<p>One piece, centred, on a warm off-white (#F2EFEA) with a soft natural shadow. Shot from slightly above so the rim and the inside glaze are visible.</p><p class="mono" style="margin-top:20px;font-size:12px;color:{STONE}">4:5 · 1280 × 1600 · #F2EFEA</p>', w=640, top=T + round(pw6*1.25) + 40),
     '', '09 Photography')

# ---------- 30b film: full width
page(f'<img class="abs" src="{S}film-poster.jpg" style="left:0;top:0;width:1600px;height:auto">'
     f'<div class="abs" style="left:64px;top:840px"><h3 style="margin-top:12px;font-size:30px;font-weight:300">Every piece starts with a little uncertainty.</h3></div>'
     f'<div class="abs" style="left:880px;top:840px;width:650px"><p style="font-size:14px;max-width:none">A 34-second film follows a ceramic from clay to flame. Shot in daylight, warm and close, so texture leads. It plays muted on loop on the homepage, with one line of subtitle per scene, and must make sense without sound.</p><p class="mono" style="font-size:12px;color:{STONE};letter-spacing:.1em;margin-top:10px">34 s · 1920 × 960 · 24 fps · muted loop</p></div>',
     'ink', '10 Film')

# ---------- 31 film: six scenes
FD = 'file:///home/claude/brand/film/'
scenes = [('1. Wedging', 'Every piece starts with a little uncertainty.', 48), ('2. Throwing', 'Each one takes on a shape of its own.', 49),
          ('3. Shaping', 'No two curves are ever the same.', 50), ('4. Glazing', 'Every glaze creates a finish that’s one of a kind.', 51),
          ('5. Pouring', 'Every candle is carefully hand-poured.', 52), ('6. The finished piece', 'Uniquely made. Yours to enjoy.', 53)]
sc = ''.join(f'<div><img src="{FD}film-{n}.png" style="width:100%;height:auto;display:block;{L}"><h3 style="margin-top:14px;font-size:20px">{a}</h3><p class="mute" style="font-size:14px;margin-top:4px">{b}</p></div>' for a, b, n in scenes)
page(title('Film') + at(64, sc, extra='display:grid;grid-template-columns:repeat(3,1fr);gap:28px 32px'), '', '10 Film')

# ---------- 32 desktop
dsk = ['01-home-hero', '02-home-night', '03-home-intro', '04-home-drawings', '08-shop', '09-product']
dg = ''.join(f'<div class="frame"><img src="{GR}desktop-{d}.png" style="width:100%;height:auto;display:block"></div>' for d in dsk)
page(title('Desktop') + at(64, dg, extra='display:grid;grid-template-columns:repeat(3,1fr);gap:24px'), 'ink', '11 Website')

# ---------- 33 mobile
mob = ['01-home-hero', '03-home-intro', '04-home-drawings', '08-shop', '09-product']
mg = ''.join(f'<div class="mframe"><img src="{GR}mobile-{d}.png" style="width:100%;height:auto;display:block"></div>' for d in mob)
page(title('Mobile') + at(64, mg, extra='display:grid;grid-template-columns:repeat(5,1fr);gap:28px'), '', '11 Website')

# ---------- 34 structure
page(title('Structure and interaction')
     + at(64, '<span class="lab">Homepage order</span><table style="margin-top:12px">'
     '<tr><td class="mono">1</td><td>Glaze film hero</td><td class="mute">Colour first, before any words.</td></tr>'
     '<tr><td class="mono">2</td><td>Night photograph</td><td class="mute">The product in use.</td></tr>'
     '<tr><td class="mono">3</td><td>No two alike</td><td class="mute">The idea, in one paragraph.</td></tr>'
     '<tr><td class="mono">4</td><td>Two forms</td><td class="mute">Both sizes, measurable.</td></tr>'
     '<tr><td class="mono">5</td><td>Golden hour</td><td class="mute">The product by day.</td></tr>'
     '<tr><td class="mono">6</td><td>Film</td><td class="mute">How it is made.</td></tr>'
     '<tr><td class="mono">7</td><td>Footer, letters</td><td class="mute">One ask: join the list.</td></tr></table>', w=660)
     + at(HX, '<span class="lab">Interactions</span><table style="margin-top:12px">'
     '<tr><td>Drawings</td><td class="mute">Move across a drawing to measure it; left half shows the section.</td></tr>'
     '<tr><td>Product image</td><td class="mute">Drag to turn the ceramic.</td></tr>'
     '<tr><td>Selector</td><td class="mute">Glaze by photograph, size by burn time.</td></tr>'
     '<tr><td>Scrolling</td><td class="mute">Smooth. Respects reduced-motion settings.</td></tr></table>'),
     '', '11 Website')

# ---------- 35 voice
rules = [('Short sentences', 'Most under 15 words.'), ('Say ceramic', 'Never vessel, pot or jar.'), ('Concrete facts', 'Name the colour, the size, the hours.'),
         ('No brand name in body text', 'The logo is already on the page.'), ('British spelling', 'Colour, centre, grey.'), ('No exclamation marks', 'The tone is calm.')]
rv = ''.join(f'<div style="margin-bottom:24px"><h3 style="font-size:20px">{a}</h3><p class="mute" style="font-size:14px;margin-top:4px">{b}</p></div>' for a, b in rules)
page(title('Voice')
     + at(64, rv, w=660)
     + at(HX, '<span class="lab">Approved lines</span>'
     '<div style="margin-top:14px;font:200 44px/1.15 \'Inter Tight\';letter-spacing:-.03em">No two alike</div>'
     '<div style="margin-top:22px;font:200 30px/1.2 \'Inter Tight\';letter-spacing:-.02em">Every piece starts with a little uncertainty.</div>'
     '<div style="margin-top:22px;font:200 30px/1.2 \'Inter Tight\';letter-spacing:-.02em">A piece entirely its own, and entirely yours.</div>'
     '<div style="margin-top:22px;font:200 30px/1.2 \'Inter Tight\';letter-spacing:-.02em">Letters from the studio.</div>'),
     '', '12 Voice')

# ---------- back
page(f'<div class="abs" style="left:50%;top:50%;transform:translate(-50%,-56%)">{logo(CREAM,140)}</div><div class="abs lab" style="left:0;right:0;bottom:56px;text-align:center">© 2026</div>', 'ink', foot=False)

def _toc():
    return ''.join(f'<div style="display:grid;grid-template-columns:80px 1fr 60px;padding:0 0 22px;font:300 30px/1 \'Inter Tight\';letter-spacing:-.02em"><span class="mono" style="font-size:13px;color:{STONE};padding-top:8px">{a}</span><span>{b}</span><span class="mono" style="font-size:13px;color:{STONE};text-align:right;padding-top:8px">{START[a]:02d}</span></div>' for a, b in toc)
pages[:] = [p.replace('@@TOC@@', _toc()) for p in pages]
if __name__ == '__main__':
  html = f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(pages)}</body></html>'
  open('/home/claude/brand/guidelines2.html', 'w').write(html)
  print('pages', N[0])

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files'])
        pg = await b.new_page(viewport={'width': 1600, 'height': 1000}, device_scale_factor=1.5)
        await pg.goto('file:///home/claude/brand/guidelines2.html', wait_until='networkidle')
        await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(1200)
        await pg.pdf(path='/home/claude/brand/SORA-brand-guidelines-v2.pdf', width='1600px', height='1000px', print_background=True, prefer_css_page_size=True)
        if '--png' in sys.argv:
            secs = await pg.query_selector_all('.pg')
            for i, s in enumerate(secs):
                await s.screenshot(path=f'/home/claude/brand/png2/p{i+1:02d}.png')
        await b.close()
if __name__ == '__main__':
    asyncio.run(main())
