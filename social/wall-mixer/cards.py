import asyncio, sys
sys.path.insert(0,'/home/claude/brand')
import build as b
S='file:///home/claude/site/'; SP='file:///home/claude/social/'; FD='file:///home/claude/brand/film/'
items=[('img', 'file:///home/claude/ideas6/final/post-01.png', 'Candles lit, the only light in the room.'), ('img', 'file:///home/claude/ideas6/final/post-13.png', 'Aurore, Brume, Crépuscule, Braise, Sous-Bois, Minuit.'), ('img', 'file:///home/claude/ideas6/final/post-11.png', 'Low sun from the side, long soft shadows.'), ('img', 'file:///home/claude/ideas6/final/post-12.png', 'Crépuscule, 80 hours'), ('img', 'file:///home/claude/ideas6/final/post-27.png', 'No two alike'), ('img', 'file:///home/claude/ideas6/final/post-21.png', 'No two curves are ever the same.'), ('img', 'file:///home/claude/ideas6/final/post-10.png', 'Sous-Bois, 40 hours'), ('img', 'file:///home/claude/ideas6/final/post-28.png', 'Every glaze is one of a kind.'), ('img', 'file:///home/claude/ideas6/final/post-26.png', 'Blue-green and moss over clay, the shade under trees.'), ('img', 'file:///home/claude/ideas6/final/post-05.png', 'Braise, 80 hours'), ('img', 'file:///home/claude/ideas6/final/post-29.png', 'Every ceramic is shaped and glazed by hand.'), ('img', 'file:///home/claude/ideas6/final/post-22.png', 'A piece entirely its own, and entirely yours.'), ('img', 'file:///home/claude/ideas6/final/post-25.png', 'Sous-Bois, 80 hours'), ('img', 'file:///home/claude/ideas6/final/post-36.png', 'Soft grey-green, like morning mist over fields.'), ('img', 'file:///home/claude/ideas6/final/post-20.png', 'Every piece starts with a little uncertainty.'), ('img', 'file:///home/claude/ideas6/final/post-30.png', 'Warm pink and terracotta, the colour of a low sun.'), ('img', 'file:///home/claude/ideas6/final/post-23.png', 'Every ceramic is shaped and glazed by hand.'), ('img', 'file:///home/claude/ideas6/final/post-31.png', 'Aurore, Brume, Crépuscule, Braise, Sous-Bois, Minuit.'), ('img', 'file:///home/claude/ideas6/final/post-34.png', 'Crépuscule, 80 hours'), ('img', 'file:///home/claude/ideas6/final/post-09.png', 'Deep brown banded with amber, a fire burning down.'), ('img', 'file:///home/claude/ideas6/final/post-32.png', 'Two sizes, named by burn time.'), ('img', 'file:///home/claude/ideas6/final/post-39.png', 'Candle studies, 40 hours and 80 hours.'), ('img', 'file:///home/claude/ideas6/final/post-33.png', 'No two alike'), ('img', 'file:///home/claude/ideas6/final/post-19.png', 'Every candle is carefully hand-poured.')]
TH={'minuit':dict(card='#FFFFFF',line='#433B33',txt='#0D0B09',sub='#6B635A',ic='#0D0B09'),'cream':dict(card='#FFFFFF',line='#CFC8BC',txt='#0D0B09',sub='#6B635A',ic='#0D0B09')}
def icons(c):
    s=f'fill="none" stroke="{c}" stroke-width="1.6"'
    return (f'<svg width="38" height="38" viewBox="0 0 24 24" {s}><path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/></svg>'
            f'<svg width="38" height="38" viewBox="0 0 24 24" {s}><path d="M4 12a8 8 0 1 1 3.2 6.4L4 20l1.2-3.6A8 8 0 0 1 4 12z"/></svg>'
            f'<svg width="38" height="38" viewBox="0 0 24 24" {s}><path d="M21 3L3 10l7 3 3 7z"/></svg><span style="flex:1"></span>'
            f'<svg width="38" height="38" viewBox="0 0 24 24" {s}><path d="M6 3h12v18l-6-4-6 4z"/></svg>')
def card(it,t):
    if it[0]=='film':
        media=f'<div style="width:775px;height:969px;background:#EDE9E1;display:flex;align-items:center"><img src="{it[1]}" style="width:775px;height:auto;display:block"></div>'; cap=it[2]
    else:
        media=f'<img src="{it[1]}" style="width:775px;height:969px;display:block">'; cap=it[2]
    return (f'<section class="card" style="background:{t["card"]};border:2px solid {t["line"]};color:{t["txt"]}">'
            f'<div class="hd"><div class="av">{b.logo("#EDE9E1",26)}</div><div><div class="nm">sora</div><div class="sb" style="color:{t["sub"]}">SORA</div></div><span style="flex:1"></span><span style="color:{t["sub"]};font-size:30px;letter-spacing:2px">···</span></div>'
            f'{media}<div class="ac">{icons(t["ic"])}</div><p class="cp"><b>sora</b> {cap}</p></section>')
css=b.CSS.split('@page')[0]+'''*{box-sizing:border-box;margin:0;padding:0}body{background:transparent}
.card{width:779px;border-radius:22px;overflow:hidden;margin:0 0 40px;font-family:'Work Sans'}
.hd{height:96px;display:flex;align-items:center;gap:18px;padding:0 26px}.av{width:54px;height:54px;border-radius:50%;background:#0D0B09;display:flex;align-items:center;justify-content:center}
.nm{font:500 26px/1.1 'Work Sans'}.sb{font:400 20px/1.2 'Work Sans'}
.ac{display:flex;gap:26px;padding:22px 26px 10px;align-items:center}.cp{padding:0 26px 30px;font:400 23px/1.4 'Work Sans'}.cp b{font-weight:500}'''
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files'])
        pg=await br.new_page(viewport={'width':900,'height':1400})
        for k,t in TH.items():
            html=f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css}</style></head><body>{"".join(card(it,t) for it in items)}</body></html>'
            open(f'cards-{k}.html','w').write(html)
            await pg.goto(f'file:///home/claude/wall/cards-{k}.html',wait_until='networkidle'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(500)
            for i,s in enumerate(await pg.query_selector_all('.card')):
                await s.screenshot(path=f'cards/{k}-{i:02d}.png',omit_background=True)
        await br.close()
asyncio.run(main())
print(len(items))
