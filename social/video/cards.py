import asyncio, sys
sys.path.insert(0,'/home/claude/brand')
import build as b
S='file:///home/claude/site/'; SP='file:///home/claude/social/'; FD='file:///home/claude/brand/film/'
D=[(f'{SP}SORA-social-post-{i:02d}.png',c) for i,c in enumerate(['No two alike','Sous-Bois, 40 hours','Every ceramic is shaped and glazed by hand.','Every glaze creates a finish that’s one of a kind.','Candles lit, the only light in the room.','Minuit, 80 hours','Aurore, Brume, Crépuscule, Braise, Sous-Bois, Minuit.','A piece entirely its own, and entirely yours.','Crépuscule'],1)]
NM={'sand':'Aurore','lichen':'Brume','terracotta':'Crépuscule','umber':'Braise','moss':'Sous-Bois','peat':'Minuit'}
P=[(f'{S}p-{k}-{f}.jpg',f'{NM[k]}, {"40" if f=="hour" else "80"} hours') for k,f in [('sand','hour'),('sand','watch'),('lichen','hour'),('lichen','watch'),('terracotta','hour'),('terracotta','watch'),('umber','hour'),('umber','watch'),('moss','watch'),('peat','hour')]]
F=[('film',f'{FD}film-{n}.png',c) for n,c in [(48,'Every piece starts with a little uncertainty.'),(49,'Each one takes on a shape of its own.'),(50,'No two curves are ever the same.'),(52,'Every candle is carefully hand-poured.'),(53,'Uniquely made. Yours to enjoy.')]]
items=[('img',)+d for d in D]+[('img',)+p for p in P]+F
TH={'minuit':dict(card='#2F2822',line='#433B33',txt='#EDE9E1',sub='#8A8278',ic='#EDE9E1'),'cream':dict(card='#F5F2EC',line='#CFC8BC',txt='#0D0B09',sub='#6B635A',ic='#0D0B09')}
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
