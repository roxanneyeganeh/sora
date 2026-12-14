import asyncio, sys
sys.path.insert(0,'/home/claude/brand')
import build as b
from build import logo, GL, pos
S='file:///home/claude/site/'; FD='file:///home/claude/brand/film/'; P='file:///home/claude/pack/'
INK,CR='#0D0B09','#EDE9E1'
W,H=1080,1350
def post(bg,inner,col=INK): return f'<section class="post" style="background:{bg};color:{col}">{inner}</section>'
def T(txt,size=96,top=None,bottom=None,left=80,w=920,weight=250,col=None,ls=-.04):
    p=f'top:{top}px;' if top is not None else f'bottom:{bottom}px;'
    c=f'color:{col};' if col else ''
    return f'<div class="abs" style="left:{left}px;{p}width:{w}px;font:{weight} {size}px/1.02 \'Inter Tight\';letter-spacing:{ls}em;{c}">{txt}</div>'
def small(txt,top=None,bottom=None,left=80,col=None,size=26,mono=False):
    p=f'top:{top}px;' if top is not None else f'bottom:{bottom}px;'
    c=f'color:{col};' if col else ''
    f=f"400 {size-6}px/1.5 'Plex';letter-spacing:.14em;text-transform:uppercase" if mono else f"400 {size}px/1.45 'Work Sans'"
    return f'<div class="abs" style="left:{left}px;{p}width:900px;font:{f};{c}">{txt}</div>'
def img(src,x,y,w,extra=''): return f'<img src="{src}" class="abs" style="left:{x}px;top:{y}px;width:{w}px;height:auto;{extra}">'
def full(src): return post('#F2EFEA',f'<img src="{src}" style="width:1080px;height:1350px;display:block">')
def field(bg,k,f,name,meaning,txt):
    return post(bg, f'<img src="{S}k-{k}-{f}.webp" class="abs" style="left:50%;bottom:150px;transform:translateX(-50%);height:{760 if f=="watch" else 600}px;width:auto">'
                + T(name,96,top=90,col=txt) + small(meaning,top=200,col=txt,mono=True) + small('40 hours' if f=='hour' else '80 hours',bottom=70,col=txt,mono=True))
def story(a,b_,cap):
    return post(CR, img(f'{FD}film-{a}.png',0,0,1080)+img(f'{FD}film-{b_}.png',0,540,1080)+T(cap,46,top=1140,weight=300,ls=-.02))
def glazelogo(i): return post('#161310',f'<div class="abs" style="left:50%;top:50%;transform:translate(-50%,-50%)">{logo(None,420,(pos[i][0],pos[i][1],GL[i][1]),f"gl{i}")}</div>')
posts=[
 ('logo', post(INK,f'<div class="abs" style="left:50%;top:50%;transform:translate(-50%,-50%)">{logo(CR,380)}</div>'), 'No two alike'),
 ('p', full(f'{S}p-moss-hour.jpg'), 'Sous-Bois, 40 hours'),
 ('night', post(INK, T('No two<br>alike',150,top=90,col=CR)+img(f'{S}mk/night-1-nolight.jpg',0,674,1080),CR), 'Every ceramic is shaped and glazed by hand.'),
 ('field', field('#3F4A33','moss','watch','Sous-Bois','Forest floor',CR), 'Sous-Bois, 80 hours'),
 ('story', story(48,49,'Every piece starts with a little uncertainty.'), 'Every piece starts with a little uncertainty.'),
 ('sizes', post(CR, T('40',300,top=70,left=90,w=420,weight=200,ls=-.06)+T('80',300,top=70,left=570,w=420,weight=200,ls=-.06)+small('hours',top=390,left=100)+small('hours',top=390,left=580)
     + f'<img src="{S}k-sand-hour.webp" class="abs" style="left:140px;bottom:110px;height:430px">'+f'<img src="{S}k-sand-watch.webp" class="abs" style="left:610px;bottom:110px;height:740px">'), 'Two sizes, named by burn time.'),
 ('gold', post(CR, img(f'{S}mk/gold-1.jpg',0,0,1080)+T('Golden hour',96,top=760)+small('Low sun from the side, long soft shadows.',top=880)), 'Low sun from the side, long soft shadows.'),
 ('field', field('#BF6D47','terracotta','watch','Crépuscule','Dusk',CR), 'Crépuscule, 80 hours'),
 ('draw', post(INK, T('Two forms.',110,top=90,col=CR)+img(f'{P}SORA-technical-drawing-80-hours.png',80,470,920)+small('Ø 80 mm · 151–168 mm · c. 370 g',bottom=80,col='#8A8278',mono=True),CR), 'Ø 80 mm. About 80 hours of burn.'),
 ('p', full(f'{S}p-sand-watch.jpg'), 'Aurore, 80 hours'),
 ('glaze', glazelogo(2), 'Crépuscule'),
 ('story', story(50,51,'No two curves are ever the same.'), 'No two curves are ever the same.'),
 ('range', post(CR,'<div class="abs" style="left:80px;right:80px;top:150px;display:grid;grid-template-columns:repeat(3,1fr);gap:56px 24px">'+''.join(f'<div style="text-align:center"><img src="{S}k-{k}-hour.webp" style="height:300px;max-width:100%;object-fit:contain"><div style="margin-top:20px;font:300 28px/1 \'Inter Tight\'">{n}</div></div>' for n,m,k,s in b.GLAZES)+'</div>'), 'Aurore, Brume, Crépuscule, Braise, Sous-Bois, Minuit.'),
 ('field', field('#A9A68A','lichen','hour','Brume','Mist',INK), 'Brume, 40 hours'),
 ('night2', post(INK, img(f'{S}mk/night-1-nolight.jpg',0,300,1080)+T('Candles lit, the only<br>light in the room.',56,bottom=110,weight=300,col=CR,ls=-.02),CR), 'Candles lit, the only light in the room.'),
 ('p', full(f'{S}p-umber-watch.jpg'), 'Braise, 80 hours'),
 ('quote', post(CR, T('A piece entirely its own, and entirely yours.',104,top=110)+f'<img src="{S}k-peat-hour.webp" class="abs" style="right:90px;bottom:90px;height:420px">'), 'A piece entirely its own, and entirely yours.'),
 ('field', field('#2A211B','peat','watch','Minuit','Midnight',CR), 'Minuit, 80 hours'),
 ('story', story(52,53,'Every candle is carefully hand-poured.'), 'Every candle is carefully hand-poured.'),
 ('sketch', post('#F3EFE6', img(f'{P}SORA-sketches-candles.png',0,330,1080)+T('Drawn by hand first.',84,top=90)), 'Candle studies, 40 hours and 80 hours.'),
 ('field', field('#D6C6A8','sand','hour','Aurore','Dawn',INK), 'Aurore, 40 hours'),
 ('p', full(f'{S}p-terracotta-hour.jpg'), 'Crépuscule, 40 hours'),
 ('box', post(CR, T('On every<br>side.',110,top=90)+img(f'{P}SORA-dieline-80-hours-box.png',80,520,920,'border:1px solid #CFC8BC')+small('Blind-embossed. No foil, no ink.',bottom=80)), 'Blind-embossed. No foil, no ink.'),
 ('field', field('#6A4A32','umber','hour','Braise','Embers',CR), 'Braise, 40 hours'),
]
css=b.CSS+f'.post{{width:{W}px;height:{H}px;position:relative;overflow:hidden;page-break-after:always;padding:0}}'
html=f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css}</style></head><body style="margin:0">{"".join(p[1] for p in posts)}</body></html>'
open('posts.html','w').write(html)
open('captions.txt','w').write('\n'.join(p[2] for p in posts))
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files'])
        pg=await br.new_page(viewport={'width':W,'height':H})
        await pg.goto('file:///home/claude/social2/posts.html',wait_until='networkidle'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(1000)
        for i,s in enumerate(await pg.query_selector_all('.post')): await s.screenshot(path=f'/home/claude/social2/SORA-post-{i+1:02d}.png')
        await br.close()
asyncio.run(main())
print(len(posts))
