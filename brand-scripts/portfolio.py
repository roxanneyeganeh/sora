import asyncio, os
import build as b
from build import logo, INK, CREAM, STONE, S, P, GR, GLAZES, GL, pos
b.pages.clear(); b.N[0] = 0
b.FOOT = 'SORA · Creative direction · 2026'
page = b.page
G = 'file:///home/claude/grid/'

# 01 cover
page(f'<div class="abs" style="left:64px;top:64px">{logo(CREAM,120)}</div>'
     f'<div class="abs" style="left:64px;bottom:96px"><h1 style="font-size:128px">Creative direction</h1>'
     f'<p class="mute" style="margin-top:24px;font-size:18px;max-width:640px">Hand-glazed ceramics holding hand-poured candles. Identity, packaging, product, photography, film and website.</p></div>'
     f'<div class="abs lab" style="right:64px;bottom:100px;text-align:right">Case study<br>2026</div>', 'ink', foot=False)

# 02 overview
rows = [('Brief', 'Launch a luxury candle brand where the ceramic, not the candle, is the product, and every piece is different.'),
        ('Role', 'Creative director. Set the idea and led identity, packaging, product drawings, art direction, film and the website.'),
        ('Scope', 'Wordmark and glaze logo · colour and type · six glaze names · two product forms · rigid boxes and dielines · photography · 34 s film · e-commerce site · brand guidelines'),
        ('Outcome', 'One system built on a single idea, carried from the first sketch to checkout.')]
tb = ''.join(f'<tr><th style="width:160px;padding-top:18px">{a}</th><td style="font-size:18px;line-height:1.5;padding:16px 0">{c}</td></tr>' for a, c in rows)
page(f'<div class="abs" style="left:64px;top:120px"><h2 style="margin-top:0;max-width:600px">A brand where no two products match.</h2></div>'
     f'<div class="abs" style="left:800px;right:64px;top:128px"><table>{tb}</table></div>', '', 'Overview', '')

# 03 hero image
page(f'<div class="abs img" style="inset:0;background-image:url({S}mk/gold-1.jpg)"></div>', '', foot=False)

# 04 idea
page(f'<div class="abs" style="left:64px;top:120px"><span class="lab">The idea</span></div>'
     f'<div class="abs" style="left:64px;top:300px"><h1 style="font-size:150px">No two alike</h1></div>'
     f'<div class="abs" style="left:64px;bottom:120px;width:620px"><p style="font-size:18px;max-width:none">Every ceramic is shaped and glazed by hand, allowing colour, texture and form to take on a life of their own. Each one holds a hand-poured candle, but its beauty lasts well beyond the flame. A piece entirely its own, and entirely yours.</p></div>'
     f'<div class="abs" style="left:880px;bottom:120px;width:620px"><p class="mute" style="max-width:none">The kiln decides the final colour, so variation became the brand rather than a flaw to hide. Every decision after this answers to it: a near-neutral palette so the glaze is the only colour, photography that shows the real surface, and space around each piece.</p></div>',
     '', 'Idea', '')

# 05 identity
page(f'<div class="abs" style="left:0;top:0;width:800px;height:1000px;background:{INK};display:flex;align-items:center;justify-content:center">{logo(CREAM,380)}</div>'
     f'<div class="abs img" style="left:864px;top:80px;width:672px;height:840px;background-image:url({G}SORA-logo-construction-F2EFEA-4x5-4K.png)"></div>', '', 'Identity', 'Wordmark', foot=False)

# 06 identity text
page(f'<div class="abs" style="left:64px;top:120px"><h2 style="margin-top:0;max-width:620px">Drawn, not typeset.</h2></div>'
     f'<div class="abs" style="left:64px;top:340px;width:560px"><p>A custom wordmark stacked two over two into a square, so it sits on every face of a cube box and in a small avatar.</p><p>One stroke weight throughout, like a single line drawn in clay. The O is a true circle, the one perfect form, echoing the thrown ceramic. Proportions come from the cap height: stroke a twelfth, row gap a quarter.</p></div>'
     f'<div class="abs" style="left:800px;right:64px;top:150px;height:700px;display:grid;grid-template-columns:1fr 1fr;gap:24px">'
     f'<div style="background:{INK};display:flex;align-items:center;justify-content:center">{logo(CREAM,200)}</div>'
     f'<div style="border:1px solid #CFC8BC;display:flex;align-items:center;justify-content:center">{logo(INK,200)}</div>'
     f'<div class="img" style="background-image:url({S}mk/night-1-nolight.jpg);display:flex;align-items:center;justify-content:center">{logo(CREAM,200)}</div>'
     f'<div style="background:#F2EFEA;display:flex;align-items:center;justify-content:center">{logo(INK,90)}</div></div>', '', 'Identity', 'Rationale')

# 07 glaze logo
gt = ''.join(f'<div style="height:400px;background:#161310;display:flex;align-items:center;justify-content:center">{logo(None,230,(pos[i][0],pos[i][1],c),f"pg{i}")}</div>' for i, (n, c) in enumerate(GL))
page(f'<div class="abs" style="left:64px;right:64px;top:96px;display:grid;grid-template-columns:repeat(3,1fr);gap:16px">{gt}</div>'
     f'<div class="abs" style="left:64px;bottom:72px;display:flex;justify-content:space-between;right:64px"><h3 style="font-size:28px;font-weight:300">Glaze logo</h3><p class="mute" style="max-width:720px;font-size:14px">On screen a pool of glaze follows the cursor inside the letters. Each new hover brings the next glaze, Aurore to Minuit, so visitors see the range one piece at a time.</p></div>',
     'ink', 'Identity', 'Glaze logo')

# 07b logo process
def mark(sw=10, col=INK, layout='stack', h=200, gid=None, glaze=None, reveal=None):
    S_ = 'M77 20 C70 8 57 5 43 5 C24 5 9 15 9 32 C9 49 24 55 43 59 C64 63 77 71 77 89 C77 106 62 115 42 115 C26 115 12 108 6 94'
    O_ = '<circle cx="{cx}" cy="60" r="56"/>'
    R_ = '<path d="M5 5 V120"/><path d="M5 5 H42 A27.5 27.5 0 0 1 42 60 H5"/><path d="M36 60 L73 120"/>'
    A_ = '<path d="M117 120 L162 6 L207 120"/><path d="M128 81 H196"/>'
    if layout == 'stack':
        body = f'<path d="{S_}"/>' + O_.format(cx=162) + f'<g transform="translate(0,150)">{R_}{A_}</g>'; vb = '-8 -8 240 286'
    elif layout == 'line':
        body = f'<path d="{S_}"/>' + O_.format(cx=162) + f'<g transform="translate(246,0)">{R_}</g><g transform="translate(236,0)">{A_}</g>'; vb = '-8 -8 460 136'
    else:
        body = f'<path d="{S_}"/>' + f'<g transform="translate(-118,150)">{O_.format(cx=162)}</g><g transform="translate(0,300)">{R_}</g><g transform="translate(-118,450)">{A_}</g>'; vb = '-16 -8 122 586'
    x0, y0, vw, vh = map(float, vb.split()); w = h * vw / vh
    g = f'<g fill="none" stroke="{{c}}" stroke-width="{sw}" stroke-linecap="butt">{body}</g>'
    if glaze:
        cx, cy, cols = glaze
        rr = f'<circle cx="{reveal[0]}" cy="{reveal[1]}" r="{reveal[2]}" fill="#fff"/>' if reveal else f'<rect x="-20" y="-20" width="300" height="320" fill="#fff"/>'
        return (f'<svg width="{w:.0f}" height="{h}" viewBox="{vb}"><defs><radialGradient id="{gid}" cx="{cx}" cy="{cy}" r="75%"><stop offset="0" stop-color="{cols[0]}"/><stop offset=".5" stop-color="{cols[1]}"/><stop offset="1" stop-color="{cols[2]}"/></radialGradient>'
                f'<mask id="{gid}m">{g.format(c="#fff")}</mask><mask id="{gid}r">{rr}</mask></defs>{g.format(c=col)}'
                f'<g mask="url(#{gid}r)"><rect x="-20" y="-20" width="300" height="320" fill="url(#{gid})" mask="url(#{gid}m)"/></g></svg>')
    return f'<svg width="{w:.0f}" height="{h}" viewBox="{vb}">{g.format(c=col)}</svg>'

def opts(items):
    return ''.join(f'<div><div style="height:440px;border:1px solid #CFC8BC;display:flex;align-items:center;justify-content:center;background:{bg}">{m}</div>'
                   f'<h3 style="margin-top:16px;font-size:22px">{t}</h3><p class="mute" style="font-size:14px;margin-top:6px;max-width:400px">{c}</p></div>' for m, t, c, bg in items)
page(f'<div class="abs" style="left:64px;top:96px"><h2 style="margin-top:0">Structure</h2></div>'
     f'<div class="abs" style="left:64px;right:64px;top:250px;display:grid;grid-template-columns:repeat(3,1fr);gap:32px">'
     + opts([(mark(layout='line', h=110), 'One line', 'Four times wider than tall. Too small on a 96 mm lid and in an avatar.', CREAM),
             (mark(layout='stack', h=260), 'Stacked, chosen', 'An almost square block that fits every face of the box, the lid and a website corner.', CREAM),
             (mark(layout='column', h=380), 'One column', 'Too tall. Reads as four letters, not a name.', CREAM)]) + '</div>', '', 'Logo process', 'Structure')
page(f'<div class="abs" style="left:64px;top:96px"><h2 style="margin-top:0">Stroke weight</h2></div>'
     f'<div class="abs" style="left:64px;right:64px;top:250px;display:grid;grid-template-columns:repeat(3,1fr);gap:32px">'
     + opts([(mark(sw=5, h=260), 'Stroke 5', 'Too fine. Breaks up in blind embossing and below 40 px on screen.', CREAM),
             (mark(sw=10, h=260), 'Stroke 10, chosen', 'One twelfth of cap height. Light enough to feel drawn, firm enough to emboss.', CREAM),
             (mark(sw=18, h=260), 'Stroke 18', 'Counters close up. Reads heavy beside the ceramic.', CREAM)]) + '</div>', '', 'Logo process', 'Weight')
cr = GL[2][1]
states = [('Rest', None), ('Entering', (60, 230, 70)), ('Filled', 'full'), ('Clearing', (200, 60, 90))]
st = ''
for i, (t, rv) in enumerate(states):
    if rv is None: m = mark(col=CREAM, h=240)
    elif rv == 'full': m = mark(col=CREAM, h=240, gid=f'ps{i}', glaze=('45%', '60%', cr))
    else: m = mark(col=CREAM, h=240, gid=f'ps{i}', glaze=(f'{rv[0]/2.4:.0f}%', f'{rv[1]/2.86:.0f}%', cr), reveal=rv)
    st += f'<div><div style="height:440px;background:#161310;display:flex;align-items:center;justify-content:center">{m}</div><h3 style="margin-top:16px;font-size:22px">{t}</h3></div>'
page(f'<div class="abs" style="left:64px;top:96px"><h2 style="margin-top:0">Glaze hover</h2></div>'
     f'<div class="abs" style="left:64px;right:64px;top:250px;display:grid;grid-template-columns:repeat(4,1fr);gap:24px">{st}</div>'
     f'<div class="abs" style="left:64px;top:790px;width:900px"><p class="mute" style="max-width:none">Glaze fills the letters from the point the cursor enters and clears from the point it leaves. Each visit shows the next glaze. Shown here in Crépuscule.</p></div>', 'ink', 'Logo process', 'Glaze hover')

# 08 range
row1 = ''.join(f'<div style="text-align:center"><img src="{S}k-{k}-watch.webp" style="height:330px;max-width:100%;object-fit:contain"></div>' for n, m, k, s in GLAZES)
row2 = ''.join(f'<div style="text-align:center"><img src="{S}k-{k}-hour.webp" style="height:200px;max-width:100%;object-fit:contain"><h3 style="margin-top:18px;font-size:20px">{n}</h3><div class="lab" style="margin-top:6px">{m}</div></div>' for n, m, k, s in GLAZES)
page(f'<div class="abs" style="left:64px;top:96px"><h2 style="margin-top:0">Six glazes, two forms</h2></div>'
     f'<div class="abs" style="left:64px;right:64px;top:250px;display:grid;grid-template-columns:repeat(6,1fr);gap:16px;align-items:end">{row1}</div>'
     f'<div class="abs" style="left:64px;right:64px;top:600px;display:grid;grid-template-columns:repeat(6,1fr);gap:16px;align-items:end">{row2}</div>', '', 'Product', 'Range')

# 09 naming + palette
sw = ''.join(f'<div><div style="height:300px;background:{s}"></div><h3 style="margin-top:14px;font-size:20px">{n}</h3><div class="lab" style="margin-top:4px">{m}</div></div>' for n, m, k, s in GLAZES)
page(f'<div class="abs" style="left:64px;top:120px"><h2 style="margin-top:0;max-width:700px">The glaze is the only colour.</h2></div>'
     f'<div class="abs" style="left:64px;top:320px;width:620px"><p>Brand colours are three warm neutrals, Ink, Cream and Stone, so nothing competes with the ceramic. Glazes are named in French for a time of day or a place in nature; the names describe a mood because no two pieces match. Sizes are named by burn time, 40 hours and 80 hours, because that is the real choice.</p></div>'
     f'<div class="abs" style="left:64px;right:64px;top:520px;display:grid;grid-template-columns:repeat(6,1fr);gap:16px">{sw}</div>', '', 'Colour', 'Glazes')

# 10 sketches
page(f'<div class="abs" style="inset:0;background:#F3EFE6"></div>'
     f'<div class="abs img" style="left:32px;top:220px;width:760px;height:523px;background-image:url({P}SORA-sketches-boxes.png);background-size:contain;background-repeat:no-repeat"></div>'
     f'<div class="abs img" style="left:808px;top:220px;width:760px;height:523px;background-image:url({P}SORA-sketches-candles.png);background-size:contain;background-repeat:no-repeat"></div>'
     f'<div class="abs" style="left:64px;top:96px"><h2 style="margin-top:0">Sketches</h2></div>', '', 'Process', 'Sketches')

# 11 technical drawings
page(f'<div class="abs" style="left:64px;top:96px"><h2 style="margin-top:0">Technical drawings</h2></div>'
     f'<div class="abs img" style="left:64px;top:220px;width:720px;height:700px;background-image:url({P}SORA-technical-drawing-40-hours.png);background-size:contain;background-repeat:no-repeat;background-position:top"></div>'
     f'<div class="abs img" style="left:816px;top:220px;width:720px;height:700px;background-image:url({P}SORA-technical-drawing-80-hours.png);background-size:contain;background-repeat:no-repeat;background-position:top"></div>', '', 'Product', 'Drawings')

# 12 packaging
page(f'<div class="abs" style="left:64px;top:96px"><h2 style="margin-top:0;max-width:520px">One footprint, two heights</h2>'
     f'<p style="margin-top:24px;max-width:460px">Rigid boxes share a 96 mm square base and one lid. The mark is blind-embossed on all four walls and the lid, with no foil and no ink, so the box has no front.</p></div>'
     f'<div class="abs img" style="left:700px;top:60px;width:836px;height:560px;background-image:url({P}SORA-packaging-general-arrangement.png);background-size:contain;background-repeat:no-repeat;background-position:center"></div>'
     f'<div class="abs img" style="left:64px;top:650px;width:720px;height:290px;background-position:center;background-image:url({P}SORA-dieline-40-hours-box.png);background-size:contain;background-repeat:no-repeat"></div>'
     f'<div class="abs img" style="left:816px;top:650px;width:720px;height:290px;background-position:center;background-image:url({P}SORA-dieline-80-hours-box.png);background-size:contain;background-repeat:no-repeat"></div>', '', 'Packaging', 'Boxes')

# 13 night
page(f'<div class="abs img" style="inset:0;background-image:url({S}mk/night-1-nolight.jpg)"></div>', 'ink', foot=False)

# 14 photography principles + product shots
pp = ''.join(f'<div class="img" style="height:330px;background-image:url({S}p-{k}-{"hour" if i<3 else "watch"}.jpg)"></div>' for i, (n, m, k, s) in enumerate(GLAZES))
page(f'<div class="abs" style="left:64px;top:120px"><h2 style="margin-top:0;max-width:460px">Shown as it is.</h2>'
     f'<p style="margin-top:28px;max-width:440px">One low, warm light source: candlelight at night, raking sun by day. Stone and plaster props in clay tones. No retouching of runs or marks. Product shots are identical in every way except the piece itself.</p></div>'
     f'<div class="abs" style="left:640px;top:120px;display:grid;grid-template-columns:repeat(3,264px);gap:12px">{pp}</div>', '', 'Photography', '')

# 15 film
page(f'<div class="abs img" style="left:0;top:0;width:1600px;height:800px;background-image:url({S}film-poster.jpg)"></div>'
     f'<div class="abs" style="left:64px;top:840px"><span class="lab">Film</span><h3 style="margin-top:12px;font-size:30px;font-weight:300">Every piece starts with a little uncertainty.</h3></div>'
     f'<div class="abs" style="left:880px;top:840px;width:650px"><p style="font-size:14px;max-width:none">34 seconds from clay to flame. Daylight, warm and close, so texture leads. Plays muted on the homepage, one line per scene.</p></div>', 'ink', 'Film', '')

# 16 website desktop
page(f'<div class="abs frame img" style="left:64px;top:96px;width:960px;height:600px;background-image:url({GR}desktop-01-home-hero.png)"></div>'
     f'<div class="abs frame img" style="left:1056px;top:96px;width:480px;height:288px;background-image:url({GR}desktop-04-home-drawings.png)"></div>'
     f'<div class="abs frame img" style="left:1056px;top:408px;width:480px;height:288px;background-image:url({GR}desktop-09-product.png)"></div>'
     f'<div class="abs frame img" style="left:64px;top:720px;width:470px;height:216px;background-image:url({GR}desktop-03-home-intro.png)"></div>'
     f'<div class="abs frame img" style="left:560px;top:720px;width:464px;height:216px;background-image:url({GR}desktop-08-shop.png)"></div>'
     f'<div class="abs" style="left:1056px;top:730px;width:480px"><h3 style="font-size:28px;font-weight:300">Website</h3><p class="mute" style="font-size:14px;margin-top:10px">Colour first, words second. Drawings you can measure with the cursor, a ceramic you can turn, and glaze chosen by photograph, not by a colour dot.</p></div>',
     'ink', 'Website', 'Desktop')

# 17 website mobile
mob = ['01-home-hero', '03-home-intro', '04-home-drawings', '08-shop', '09-product']
mg = ''.join(f'<div class="mframe img" style="height:640px;background-image:url({GR}mobile-{d}.png);background-position:top"></div>' for d in mob)
page(f'<div class="abs" style="left:64px;top:96px"><h2 style="margin-top:0">Mobile</h2></div>'
     f'<div class="abs" style="left:64px;right:64px;top:220px;display:grid;grid-template-columns:repeat(5,1fr);gap:28px">{mg}</div>', '', 'Website', 'Mobile')

# 18 deliverables
dl = ['Wordmark and construction', 'Glaze logo, interactive', 'Colour and type system', 'Six glaze names', 'Two product forms, technical drawings', 'Rigid boxes, dielines, emboss', 'Hand sketches', 'Photography direction', '34 s brand film', 'E-commerce website, desktop and mobile', 'Brand guidelines, 37 pages']
dr = ''.join(f'<div style="display:grid;grid-template-columns:60px 1fr;padding:13px 0;border-top:1px solid #2E2823;font:300 24px/1.1 \'Inter Tight\';letter-spacing:-.02em"><span class="mono" style="font-size:12px;color:{STONE};padding-top:6px">{i+1:02d}</span><span>{d}</span></div>' for i, d in enumerate(dl))
page(f'<div class="abs" style="left:64px;top:120px"><h2 style="margin-top:0">Delivered</h2></div>'
     f'<div class="abs" style="left:800px;right:64px;top:110px">{dr}</div>'
     f'<div class="abs" style="left:64px;bottom:96px">{logo(CREAM,110)}</div>', 'ink', 'Deliverables', '')

html = f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{b.CSS}</style></head><body>{"".join(b.pages)}</body></html>'
open('/home/claude/brand/portfolio.html', 'w').write(html)
print('pages', b.N[0])

from playwright.async_api import async_playwright
async def main():
    os.makedirs('/home/claude/brand/portfolio', exist_ok=True)
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files'])
        pg = await br.new_page(viewport={'width': 1600, 'height': 1000}, device_scale_factor=2.4)
        await pg.goto('file:///home/claude/brand/portfolio.html', wait_until='networkidle')
        await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(1500)
        await pg.pdf(path='/home/claude/brand/SORA-portfolio-creative-direction.pdf', width='1600px', height='1000px', print_background=True, prefer_css_page_size=True)
        for i, s in enumerate(await pg.query_selector_all('.pg')):
            await s.screenshot(path=f'/home/claude/brand/portfolio/SORA-portfolio-{i+1:02d}.png')
        await br.close()
asyncio.run(main())
