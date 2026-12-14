import asyncio, sys, numpy as np
from PIL import Image
sys.path.insert(0,'/home/claude/brand')
import build as b
from build import logo
SD='/home/claude/site/'; S='file://'+SD; FD='file:///home/claude/brand/film/'; PK='file:///home/claude/pack/'
INK,CR,PB='#0D0B09','#EDE9E1','#F2EFEA'
G={'sand':('Aurore','#D6C6A8','Dawn'),'lichen':('Brume','#A9A68A','Mist'),'terracotta':('Crépuscule','#BF6D47','Dusk'),'umber':('Braise','#6A4A32','Embers'),'moss':('Sous-Bois','#3F4A33','Forest floor'),'peat':('Minuit','#2A211B','Midnight')}
O=['sand','lichen','terracotta','umber','moss','peat']
def A(css,inner=''): return f'<div class="abs" style="{css}">{inner}</div>'
def t(x,size,css='',w=250,lh=.95,ls='-.045em'): return A(f"{css};font:{w} {size}px/{lh} 'Inter Tight';letter-spacing:{ls}",x)
def s(x,size=26,css=''): return A(f"{css};font:400 {size}px/1.45 'Work Sans'",x)
def hand(x,size=64,css=''): return A(f"{css};font:400 {size}px/1 'Pen';white-space:nowrap",x)
def im(src,css): return f'<img src="{src}" class="abs" style="{css}">'
cut=lambda k,f='hour': f'{S}k-{k}-{f}.webp'; ph=lambda k,f: f'{S}p-{k}-{f}.jpg'
NIGHT,GOLD=f'{S}mk/night-1-nolight.jpg',f'{S}mk/gold-1.jpg'
F=lambda n: f'{FD}film-{n}.png'
def zoom(src,sw,sh,cx,cy,sc,w=1080,h=1350,css='',extra=''):
    W,H=sw*sc,sh*sc; return A(f"{css};width:{w}px;height:{h}px;background:url('{src}') {w/2-cx*sc:.0f}px {h/2-cy*sc:.0f}px/{W:.0f}px {H:.0f}px no-repeat;{extra}")
def cover(src,w=1080,h=1350,css='',pos='50% 50%',extra=''): return A(f"{css};width:{w}px;height:{h}px;background:url('{src}') {pos}/cover no-repeat;{extra}")
def film(n,x=50,w=1080,h=1350,css='',extra=''):
    sc=max(h/540,w/1200); return A(f"{css};width:{w}px;height:{h}px;background:url('{F(n)}') {x}% 0/{1200*sc:.0f}px {600*sc:.0f}px no-repeat;{extra}")
SH='filter:drop-shadow(0 30px 30px rgba(0,0,0,.25))'
p=[]
def add(n,bgc,inner,dark=False): p.append((n,bgc,inner,dark))
SIZ={'hour':(534,638),'watch':(380,764)}
def sil(k,f,x,y,h,c=None):
    w=h*SIZ[f][0]/SIZ[f][1]; u=cut(k,f); return A(f"left:{x}px;top:{y}px;width:{w:.0f}px;height:{h}px;background:{c or G[k][1]};-webkit-mask:url('{u}') 0 0/100% 100%")
def spot(c1): return A(f'left:0;top:0;width:1080px;height:1350px;background:radial-gradient(ellipse 520px 700px at 50% 52%,{c1},#0D0B09 70%)')
def tagbox(x,y,name,price): return A(f'left:{x}px;top:{y}px;background:#fff;border-radius:10px;padding:16px 22px;box-shadow:0 6px 20px #0002;font:500 24px/1.35 Work Sans;white-space:nowrap',f'{name}<br><span style="font-weight:400;color:#6F6F6F">{price}</span>')+A(f'left:{x+46}px;top:{y-14}px;width:0;height:0;border-left:14px solid transparent;border-right:14px solid transparent;border-bottom:14px solid #fff')
BAG=A('left:40px;bottom:40px;width:64px;height:64px;border-radius:50%;background:rgba(0,0,0,.55);display:flex;align-items:center;justify-content:center','<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.8"><path d="M5 8h14l-1 13H6z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/></svg>')
add('Drawn first, Aurore','#D6C6A8',A(f"left:0;top:0;width:1080px;height:1350px;background:url('{PK}SORA-sketches-candles.png') 70% 25%/auto 180%;filter:grayscale(1) contrast(1.4);mix-blend-mode:multiply;opacity:0.6")+im(cut('sand','watch'),f'left:140px;top:400px;height:820px;{SH}'),False)
add('Drawn first, Brume','#A9A68A',A(f"left:0;top:0;width:1080px;height:1350px;background:url('{PK}SORA-sketches-candles.png') 25% 38%/auto 170%;filter:grayscale(1) contrast(1.4);mix-blend-mode:multiply;opacity:0.75")+im(cut('lichen','hour'),f'left:560px;top:620px;height:560px;{SH}'),False)
add('Drawn first, Braise','#6A4A32',A(f"left:0;top:0;width:1080px;height:1350px;background:url('{PK}SORA-sketches-candles.png') 55% 35%/auto 200%;filter:invert(1) grayscale(1) brightness(1.6);mix-blend-mode:screen;opacity:0.6")+im(cut('umber','watch'),f'left:600px;top:420px;height:780px;{SH}'),True)
add('Drawn first, Minuit','#2A211B',A(f"left:0;top:0;width:1080px;height:1350px;background:url('{PK}SORA-sketches-candles.png') 40% 60%/auto 160%;filter:invert(1) grayscale(1) brightness(1.6);mix-blend-mode:screen;opacity:0.6")+im(cut('peat','hour'),f'left:140px;top:660px;height:540px;{SH}'),True)
add('Drawn first, both sizes','#BF6D47',im(cut('terracotta','watch'),f'left:560px;top:420px;height:780px;{SH}')+A(f"left:0;top:0;width:1080px;height:1350px;background:url('{PK}SORA-sketches-candles.png') 50% 30%/auto 120%;filter:invert(1) grayscale(1) brightness(1.6);mix-blend-mode:screen;opacity:0.6")+im(cut('terracotta','hour'),f'left:120px;top:760px;height:420px;{SH}'),True)
add('Drawn first, the box','#6A4A32',A(f"left:0;top:0;width:1080px;height:1350px;background:url('{PK}SORA-sketches-boxes.png') 40% 45%/auto 160%;filter:invert(1) grayscale(1) brightness(1.6);mix-blend-mode:screen;opacity:0.6")+im(cut('umber','hour'),f'left:600px;top:700px;height:480px;{SH}'),True)
def wrap(n,bgc,inner,dark):
    m=A('left:50%;bottom:48px;transform:translateX(-50%);z-index:50',logo(CR if dark else INK,52))
    if n in ('Shoppable post','Shoppable, Crépuscule'): m=''
    return f'<section class="post" style="background:{bgc}">{inner}{m}</section>'
css=b.CSS+"@font-face{font-family:'Pen';src:url('file:///tmp/fonts/node_modules/@fontsource/nanum-pen-script/files/nanum-pen-script-latin-400-normal.woff2')}.post{width:1080px;height:1350px;position:relative;overflow:hidden;padding:0}"
open('posts.html','w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css}</style></head><body style="margin:0">{"".join(wrap(*x) for x in p)}</body></html>')
open('names.txt','w').write('\n'.join(x[0] for x in p))
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as pw:
        br=await pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files'])
        pg=await br.new_page(viewport={'width':1080,'height':1350})
        await pg.goto('file:///home/claude/ideas7/posts.html',wait_until='networkidle'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(1500)
        for i,el in enumerate(await pg.query_selector_all('.post')): await el.screenshot(path=f'new-{i+1:02d}.png')
        await br.close()
asyncio.run(main()); print(len(p))
