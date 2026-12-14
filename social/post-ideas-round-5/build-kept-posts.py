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
# 1 flame macro
add('Flame, close up',INK,zoom(NIGHT,1600,1002,1250,560,2.4,extra='filter:saturate(1.15)'),True)
# 2 glaze texture macro
add('Glaze texture, close up',INK,zoom(ph('moss','hour'),1280,1600,640,860,3.2),True)
# 3 rim and wick
add('Rim and wick',PB,zoom(ph('sand','watch'),1280,1600,640,530,2.6)+t('Aurore',72,'left:56px;top:70px'))
# 4 hard shadow still life
add('Hard shadow',G['lichen'][1],im(cut('peat','watch'),'left:416px;top:265px;height:820px;filter:brightness(0) opacity(.12) blur(10px);transform:skewX(-48deg) scaleY(.55);transform-origin:50% 100%')+im(cut('peat','watch'),'left:336px;top:265px;height:820px'))
# 5 spotlight
add('Spotlight',INK,A('left:0;top:0;width:1080px;height:1350px;background:radial-gradient(ellipse 520px 700px at 50% 52%,#4A3424,#0D0B09 70%)')+A('left:290px;top:1080px;width:500px;height:70px;border-radius:50%;background:radial-gradient(#000a,transparent 70%)')+im(cut('umber','watch'),'left:50%;top:300px;transform:translateX(-50%);height:800px')+t('Braise',60,'left:50%;top:110px;transform:translateX(-50%);color:#C9B9A6',250),True)
# 6 black and white documentary
add('Black and white, grain',INK,film(49,45,extra='filter:grayscale(1) contrast(1.15) brightness(.95)')+A("left:0;top:0;width:1080px;height:1350px;opacity:.18;mix-blend-mode:overlay;background:url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='300'%3E%3Cfilter id='n'%3E%3CfeTurbulence baseFrequency='.9' numOctaves='2'/%3E%3C/filter%3E%3Crect width='300' height='300' filter='url(%23n)'/%3E%3C/svg%3E\")"),True)
# 7 contact sheet
frames=[(48,20),(48,70),(49,30),(49,75),(50,50),(50,20),(51,60),(51,30),(52,50),(52,80),(53,50),(53,25)]
cs=''.join(film(n,x,300,225,f'left:{60+(i%3)*330}px;top:{110+(i//3)*290}px')+A(f"left:{60+(i%3)*330}px;top:{340+(i//3)*290}px;font:400 15px Plex;color:#E08A3C",f'{i+14}A') for i,(n,x) in enumerate(frames))
add('Contact sheet',INK,cs+A('left:375px;top:375px;width:320px;height:260px;border:5px solid #D2452F;border-radius:50%;transform:rotate(-6deg)')+hand('this one',72,'left:720px;top:320px;color:#D2452F;transform:rotate(-8deg)'),True)
# 8 mood board
def tape(x,y,r): return A(f'left:{x}px;top:{y}px;width:150px;height:44px;background:rgba(230,220,200,.75);transform:rotate({r}deg)')
mb=A('left:70px;top:90px;width:460px;height:560px;background:#fff;padding:14px;transform:rotate(-3deg);box-shadow:0 10px 30px #0003',f"<div style=\"width:460px;height:560px;background:url('{ph('terracotta','hour')}') center/cover\"></div>")
mb+=A(f"left:580px;top:130px;width:400px;height:300px;transform:rotate(4deg);box-shadow:0 10px 30px #0003;background:url('{F(51)}') 50% 0/auto 120%")
mb+=A(f"left:600px;top:500px;width:180px;height:180px;background:{G['terracotta'][1]};transform:rotate(-5deg)")+A(f"left:800px;top:520px;width:180px;height:180px;background:{G['umber'][1]};transform:rotate(3deg)")
mb+=A(f"left:110px;top:720px;width:520px;height:460px;background:#fff url('{PK}SORA-sketches-candles.png') 20% 40%/auto 140%;transform:rotate(2deg);box-shadow:0 10px 30px #0003")
mb+=im(cut('terracotta','watch'),f'left:700px;top:740px;height:520px;{SH}')+tape(220,70,-8)+tape(700,110,6)+tape(300,700,4)+tape(650,480,-10)
add('Mood board','#D9D1C4',mb)
# 9 duotone
DUO='<svg width="0" height="0" style="position:absolute"><filter id="duo"><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncR type="table" tableValues="0.165 0.92"/><feFuncG type="table" tableValues="0.13 0.62"/><feFuncB type="table" tableValues="0.106 0.45"/></feComponentTransfer></filter></svg>'
add('Duotone',INK,DUO+cover(ph('terracotta','watch'),extra='filter:url(#duo)')+t('Crépuscule',84,'left:56px;top:70px;color:#2A211B'),True)
# 10 negative space
add('Small piece, big colour',G['moss'][1],im(cut('moss'),'left:720px;top:900px;height:230px;filter:drop-shadow(0 16px 14px rgba(0,0,0,.35))')+t('Sous-Bois',60,'left:56px;top:70px;color:#EDE9E1'),True)
# 11 levitating
add('Floating',G['sand'][1],A('left:330px;top:1130px;width:420px;height:60px;border-radius:50%;background:radial-gradient(rgba(60,40,20,.35),transparent 70%)')+im(cut('terracotta','watch'),'left:50%;top:170px;transform:translateX(-50%) rotate(-14deg);height:820px'))
# 12 receding row
rr=''.join(im(cut(k),f'left:{80+i*190}px;top:{620-i*70}px;height:{520-i*80}px;z-index:{10-i};{SH}') for i,k in enumerate(['peat','umber','terracotta','lichen','sand']))
add('Receding line',PB,rr+t('Six glazes',72,'left:56px;bottom:150px'))
# 13 pairing duo
add('Pairing',CR,A(f"left:0;top:0;width:540px;height:1350px;background:{G['terracotta'][1]}")+A(f"left:540px;top:0;width:540px;height:1350px;background:{G['umber'][1]}")+im(cut('terracotta','watch'),f'left:250px;top:300px;height:760px;{SH}')+im(cut('umber'),f'left:540px;top:560px;height:500px;{SH}')+t('Crépuscule<br>&amp; Braise',88,'left:56px;top:70px;color:#EDE9E1',250,1),True)
# 14 dawn to midnight arc
sky='linear-gradient(90deg,#EFE2CB,#C9C9B2 22%,#E39C74 45%,#7A5136 66%,#2F3727 84%,#110D0A)'
arc=''.join(im(cut(k),f'left:{40+i*170}px;top:{760-int(300*np.sin(np.pi*(i+.5)/6))}px;height:220px;{SH}')+s(f'{G[k][0]}<br><span style="opacity:.75">{G[k][2]}</span>',24,f"left:{48+i*170}px;top:{1000-int(300*np.sin(np.pi*(i+.5)/6))}px;color:{'#0D0B09' if i<3 else '#EDE9E1'};line-height:1.25") for i,k in enumerate(O))
add('Dawn to midnight',INK,A(f'left:0;top:0;width:1080px;height:1350px;background:{sky}')+arc,True)
# 15 texture circles
tc=''.join(zoom(ph(k,'hour'),1280,1600,640,900,3.6,300,300,f'left:{75+(i%3)*330}px;top:{170+(i//3)*480}px;border-radius:50%')+s(G[k][0],24,f'left:{75+(i%3)*330}px;top:{490+(i//3)*480}px;width:300px;text-align:center') for i,k in enumerate(O))
add('Glaze up close, six',CR,tc)
# 16 editorial long caption
add('Editorial',CR,cover(ph('umber','watch'),1080,760,'left:0;top:0')+s('Every ceramic is shaped and glazed by hand, allowing colour, texture and form to take on a life of their own. Each one holds a hand-poured candle, but its beauty lasts well beyond the flame.',30,'left:56px;top:820px;width:900px')+t('No two alike',56,'left:56px;top:1130px'))
# 17 shoppable tag
tag=A('left:430px;top:600px;background:#fff;border-radius:10px;padding:16px 22px;box-shadow:0 6px 20px #0002;font:500 24px/1.35 Work Sans','Sous-Bois candle, 40 hours<br><span style="font-weight:400;color:#6F6F6F">£68</span>')+A('left:476px;top:586px;width:0;height:0;border-left:14px solid transparent;border-right:14px solid transparent;border-bottom:14px solid #fff')
bag=A('left:40px;bottom:40px;width:64px;height:64px;border-radius:50%;background:rgba(0,0,0,.55);display:flex;align-items:center;justify-content:center','<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.8"><path d="M5 8h14l-1 13H6z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/></svg>')
def tagc(cx,y,name,price): return A(f'left:{cx}px;top:{y}px;transform:translateX(-50%);background:#fff;border-radius:10px;padding:16px 22px;box-shadow:0 6px 20px #0002;font:500 24px/1.35 Work Sans;white-space:nowrap;text-align:center',f'{name}<br><span style="font-weight:400;color:#6F6F6F">{price}</span>')+A(f'left:{cx-14}px;top:{y-14}px;width:0;height:0;border-left:14px solid transparent;border-right:14px solid transparent;border-bottom:14px solid #fff')
add('Shoppable post',PB,zoom(ph('moss','hour'),1280,1600,627,760,.95)+tagc(540,800,'Sous-Bois candle, 40 hours','£68'))
# 18 window light
add('Window light',INK,zoom(GOLD,1600,1002,535,520,1.9,extra='filter:saturate(1.1)'),True)
# 19 sketch line art in white on colour
add('Drawn first',G['terracotta'][1],A(f"left:0;top:0;width:1080px;height:1350px;background:url('{PK}SORA-sketches-candles.png') 18% 45%/auto 190%;filter:invert(1) grayscale(1) brightness(1.6);mix-blend-mode:screen;opacity:.7")+im(cut('terracotta','watch'),f'left:600px;top:420px;height:780px;{SH}'),True)
# 20 triptych strips
add('Three details',INK,''.join(zoom(ph('lichen','watch'),1280,1600,640,y,z,356,1350,f'left:{i*362}px;top:0') for i,(y,z) in enumerate([(420,2.4),(800,2.0),(1150,2.4)])),True)
# 21 two sizes, same glaze
add('Two sizes, side by side',PB,cover(ph('peat','hour'),538,1350,'left:0;top:0')+cover(ph('peat','watch'),538,1350,'left:542px;top:0')+s('40 hours',26,'left:40px;top:60px')+s('80 hours',26,'left:582px;top:60px'))
# 22 silhouettes
SIZ={'hour':(534,638),'watch':(380,764)}
def sil(k,f,x,y,h):
    w=h*SIZ[f][0]/SIZ[f][1]; u=cut(k,f); return A(f"left:{x}px;top:{y}px;width:{w:.0f}px;height:{h}px;background:{G[k][1]};-webkit-mask:url('{u}') 0 0/100% 100%;mask:url('{u}') 0 0/100% 100%")
add('Glaze silhouettes',CR,''.join(sil(k,'watch' if i%2 else 'hour',70+(i%3)*330,170+(i//3)*540,460 if i%2 else 380) for i,k in enumerate(O)))
# 23 box detail
add('The box',INK,zoom(GOLD,1600,1002,1302,690,3.1),True)
# 24 wax pour macro
add('Wax pour, close up',INK,zoom(F(52),1200,600,560,240,3.0),True)
# 25 glaze drip macro
add('Glaze drip, close up',INK,zoom(F(51),1200,600,620,250,3.2),True)
# 26 bokeh blur abstract
add('Out of focus',INK,cover(NIGHT,pos='75% 50%',extra='filter:blur(26px) saturate(1.3);transform:scale(1.1)')+t('Minuit',150,'left:50%;top:50%;transform:translate(-50%,-50%);color:#EDE9E1',200),True)
# 27 type bleed
add('Type bleeding off',G['peat'][1],t('Minuit',560,'left:-40px;top:180px;color:#4E4036',200,.8,'-.07em')+im(cut('peat','watch'),f'left:50%;top:300px;transform:translateX(-50%);height:860px;filter:drop-shadow(0 30px 40px #000a)'),True)
# 28 breaking the frame
add('Out of the frame',CR,A(f"left:150px;top:470px;width:780px;height:740px;background:{G['sand'][1]}")+im(cut('sand','watch'),'left:50%;top:180px;transform:translateX(-50%);height:960px;'+SH))
# 29 torn paper
import random; random.seed(4); torn='polygon(0 58%,'+','.join(f'{x/2:.1f}% {58+random.uniform(-1.6,1.6)+2*np.sin(x/9):.2f}%' for x in range(2,200,3))+',100% 57%,100% 100%,0 100%)'
add('Torn paper',INK,film(50,50)+A(f"left:0;top:0;width:1080px;height:1350px;background:{CR};clip-path:{torn};filter:drop-shadow(0 -6px 8px #0004)")+hand('every piece starts<br>with a little uncertainty',70,'left:70px;top:900px;color:#0D0B09;line-height:1.05'),True)
# 30 four sizes grid? -> golden hour full with handwritten date-free note
add('Night, cropped tight',INK,zoom(NIGHT,1600,1002,420,470,2.0),True)
def wrap(n,bgc,inner,dark):
    m=A('left:50%;bottom:48px;transform:translateX(-50%);z-index:50',logo(CR if dark else INK,52))
    if n in ('Shoppable post','Spotlight'): m=''
    return f'<section class="post" style="background:{bgc}">{inner}{m}</section>'
css=b.CSS+"@font-face{font-family:'Pen';src:url('file:///tmp/fonts/node_modules/@fontsource/nanum-pen-script/files/nanum-pen-script-latin-400-normal.woff2')}.post{width:1080px;height:1350px;position:relative;overflow:hidden;padding:0}"
open('posts.html','w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css}</style></head><body style="margin:0">{"".join(wrap(*x) for x in p)}</body></html>')
open('names.txt','w').write('\n'.join(x[0] for x in p))
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as pw:
        br=await pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files'])
        pg=await br.new_page(viewport={'width':1080,'height':1350})
        await pg.goto('file:///home/claude/ideas5/posts.html',wait_until='networkidle'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(1500)
        for i,el in enumerate(await pg.query_selector_all('.post')): await el.screenshot(path=f'idea-{i+1:02d}.png')
        await br.close()
asyncio.run(main()); print(len(p))
