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
# close-ups
add('Night, the tall piece',INK,zoom(NIGHT,1600,1002,767,400,2.2),True)
add('Golden hour, the tall vase',INK,zoom(GOLD,1600,1002,943,245,3.0),True)
add('Golden hour, two small pieces',INK,zoom(GOLD,1600,1002,417,535,3.0),True)
add('Clay, close up',INK,zoom(F(48),1200,600,600,260,3.2),True)
add('Shaping, close up',INK,zoom(F(50),1200,600,600,280,3.2),True)
add('Finished glaze, close up',INK,zoom(F(53),1200,600,600,230,3.4),True)
add('The foot, close up',PB,zoom(ph('terracotta','watch'),1280,1600,640,1130,2.4))
add('Banding, close up',INK,zoom(ph('umber','watch'),1280,1600,640,800,3.0),True)
# still life
add('Soft shadow, Crépuscule','#E9C9B8',im(cut('terracotta','hour'),'left:262px;top:355px;height:640px;filter:brightness(0) opacity(.12) blur(10px);transform:skewX(42deg) scaleY(.5);transform-origin:50% 100%')+im(cut('terracotta','hour'),'left:322px;top:355px;height:640px'))
add('Spotlight, Sous-Bois',INK,spot('#2E3A2A')+A('left:290px;top:1080px;width:500px;height:70px;border-radius:50%;background:radial-gradient(#000a,transparent 70%)')+im(cut('moss','watch'),'left:50%;top:300px;transform:translateX(-50%);height:800px')+t('Sous-Bois',60,'left:50%;top:110px;transform:translateX(-50%);color:#B9C2AE;white-space:nowrap'),True)
add('Spotlight, two sizes',INK,spot('#3A2C22')+A('left:220px;top:1080px;width:640px;height:70px;border-radius:50%;background:radial-gradient(#000a,transparent 70%)')+im(cut('peat'),'left:250px;top:690px;height:420px')+im(cut('peat','watch'),'left:560px;top:330px;height:780px')+t('Minuit',60,'left:50%;top:110px;transform:translateX(-50%);color:#C9B9A6'),True)
# sketch overlays
add('Drawn first, Sous-Bois',G['moss'][1],A(f"left:0;top:0;width:1080px;height:1350px;background:url('{PK}SORA-sketches-candles.png') 62% 40%/auto 170%;filter:invert(1) grayscale(1) brightness(1.6);mix-blend-mode:screen;opacity:.55")+im(cut('moss','hour'),f'left:160px;top:640px;height:560px;{SH}'),True)
add('Drawn first, on black',INK,A(f"left:0;top:0;width:1080px;height:1350px;background:url('{PK}SORA-sketches-candles.png') 30% 45%/auto 175%;filter:invert(1) grayscale(1);mix-blend-mode:screen;opacity:.6")+im(cut('sand','watch'),'left:600px;top:420px;height:780px'),True)
# silhouettes
add('Shape and glaze',CR,A(f"left:0;top:0;width:540px;height:1350px;background:{G['umber'][1]}")+sil('umber','watch',100,300,760,'#EDE9E1')+im(cut('umber','watch'),f'left:640px;top:300px;height:760px;{SH}'))
add('Silhouette pattern',G['sand'][1],''.join(sil(O[(r*4+c)%6],'watch' if (r+c)%2 else 'hour',40+c*262,60+r*320,280 if (r+c)%2 else 230,G[O[(r*4+c)%6]][1] if (r*4+c)%6!=0 else '#EDE9E1') for r in range(4) for c in range(4)))
add('One shape, six glazes',INK,''.join(sil(k,'watch',30+i*150,405,540) for i,k in enumerate(O)),True)
# shoppable
def tagc(cx,y,name,price): return A(f'left:{cx}px;top:{y}px;transform:translateX(-50%);background:#fff;border-radius:10px;padding:16px 22px;box-shadow:0 6px 20px #0002;font:500 24px/1.35 Work Sans;white-space:nowrap;text-align:center',f'{name}<br><span style="font-weight:400;color:#6F6F6F">{price}</span>')+A(f'left:{cx-14}px;top:{y-14}px;width:0;height:0;border-left:14px solid transparent;border-right:14px solid transparent;border-bottom:14px solid #fff')
add('Shoppable, Crépuscule',PB,zoom(ph('terracotta','watch'),1280,1600,649,741,.95)+tagbox(560,760,'Crépuscule candle, 80 hours','£98'))
add('Shoppable, two pieces',PB,cover(ph('sand','hour'),538,1350,'left:0;top:0')+cover(ph('lichen','watch'),538,1350,'left:542px;top:0')+tagbox(120,820,'Aurore, 40 hours','£68')+tagbox(640,560,'Brume, 80 hours','£98')+BAG)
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
        await pg.goto('file:///home/claude/ideas6/posts.html',wait_until='networkidle'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(1500)
        for i,el in enumerate(await pg.query_selector_all('.post')): await el.screenshot(path=f'new-{i+1:02d}.png')
        await br.close()
asyncio.run(main()); print(len(p))
