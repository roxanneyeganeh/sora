import asyncio, sys
sys.path.insert(0,'/home/claude/brand')
import build as b
from build import logo
S='file:///home/claude/site/'; FD='file:///home/claude/brand/film/'; PK='file:///home/claude/pack/'
INK,CR,PB='#0D0B09','#EDE9E1','#F2EFEA'
G={'sand':('Aurore','#D6C6A8'),'lichen':('Brume','#A9A68A'),'terracotta':('Crépuscule','#BF6D47'),'umber':('Braise','#6A4A32'),'moss':('Sous-Bois','#3F4A33'),'peat':('Minuit','#2A211B')}
O=['sand','lichen','terracotta','umber','moss','peat']
def A(css,inner=''): return f'<div class="abs" style="{css}">{inner}</div>'
def t(x,size,css='',w=300,ls='-.045em',lh=.92): return A(f"{css};font:{w} {size}px/{lh} 'Inter Tight';letter-spacing:{ls};white-space:nowrap",x)
def s(x,size=26,css=''): return A(f"{css};font:400 {size}px/1.4 'Work Sans'",x)
def hand(x,size=64,css=''): return A(f"{css};font:400 {size}px/1 'Pen';white-space:nowrap",x)
def im(src,css): return f'<img src="{src}" class="abs" style="{css}">'
cut=lambda k,f='hour': f'{S}k-{k}-{f}.webp'; ph=lambda k,f: f'{S}p-{k}-{f}.jpg'
NIGHT,GOLD=f'{S}mk/night-1-nolight.jpg',f'{S}mk/gold-1.jpg'
F=lambda n: f'{FD}film-{n}.png'
def bg(src,w,h,css='',pos='50% 50%',size='cover',extra=''): return A(f"{css};width:{w}px;height:{h}px;background:url('{src}') {pos}/{size} no-repeat;{extra}")
def film(n,x=50,w=1080,h=1350,css='',extra=''):
    sc=max(h/540,w/1200*600/540*1.0001); sc=max(sc,w/1200); return bg(F(n),w,h,css,f'{x}% 0',f'{1200*sc:.0f}px {600*sc:.0f}px',extra)
SH='filter:drop-shadow(0 40px 40px rgba(0,0,0,.22))'
p=[]
def add(n,bgc,inner,dark=False,mark=True): p.append((n,bgc,inner,dark,mark))
# 1 huge name behind, piece in front, bleeding colour
k='terracotta'
add('Name behind the piece',G[k][1],t('Crépuscule',205,'left:28px;top:150px;color:#E6A07E',200,'-.06em',.82)+im(cut(k,'watch'),f'left:50%;bottom:60px;transform:translateX(-50%);height:1000px;{SH}'),True)
# 2 split colour seam, piece across the seam
add('Two colours, one piece',G['moss'][1],A(f"left:0;top:0;width:1080px;height:760px;background:{G['sand'][1]}")+im(cut('moss','watch'),f'left:50%;top:230px;transform:translateX(-50%);height:960px;{SH}')+t('Sous-Bois',64,'left:56px;top:66px;color:#0D0B09',300),True)
# 3 scale: giant 80 behind
add('80 hours, oversized number',PB,t('80',760,'left:-30px;top:40px;color:#E4DDD1',200,'-.08em',.8)+im(cut('umber','watch'),f'left:520px;bottom:110px;height:1000px;{SH}')+im(cut('umber'),f'left:170px;bottom:110px;height:470px;{SH}')+s('Braise, 40 hours and 80 hours',26,'left:56px;top:70px'))
# 4 handwritten note on photo
add('Handwritten note',INK,bg(NIGHT,1080,1350,'left:0;top:0','62% 50%')+hand('no two alike',96,'left:70px;top:110px;color:#EDE9E1;transform:rotate(-5deg)'),True)
# 5 arch window
add('Arch window',G['umber'][1],bg(GOLD,860,1080,'left:110px;top:120px;border-radius:430px 430px 0 0','58% 50%'),True)
# 6 circle on colour
add('Circle crop on colour',G['lichen'][1],bg(ph('lichen','watch'),860,860,'left:110px;top:150px;border-radius:50%','50% 45%')+t('Brume',120,'left:56px;bottom:120px;color:#0D0B09',250))
# 7 six in a row overlapping arc
add('Six glazes, one line-up',INK,''.join(im(cut(k),f'left:{-20+i*175}px;top:{520+abs(i-2.5)*40:.0f}px;height:380px;z-index:{10-abs(int(i-2.5))};{SH}') for i,k in enumerate(O))+t('Six glazes',96,'left:56px;top:90px;color:#EDE9E1',250),True)
# 8 colour steps pedestals
add('Glaze pedestals',PB,''.join(A(f"left:{60+i*325}px;bottom:0;width:310px;height:{260+i*170}px;background:{G[k][1]}")+im(cut(k),f'left:{80+i*325}px;bottom:{250+i*170}px;height:330px;{SH}') for i,k in enumerate(['sand','terracotta','moss']))+t('Dawn to dusk',80,'left:56px;top:80px',250))
# 9 polaroid prints collage
def pr(src,x,y,r,w=520,h=620,pos='50% 50%'): return A(f'left:{x}px;top:{y}px;width:{w}px;padding:22px 22px 90px;background:#fff;transform:rotate({r}deg);box-shadow:0 20px 50px rgba(0,0,0,.25)',f'<div style="width:{w}px;height:{h}px;background:url(\'{src}\') {pos}/cover"></div>')
add('Prints on the table',G['umber'][1],pr(ph('sand','watch'),60,120,-6)+pr(F(51),440,300,5,520,620,'40% 0')+pr(ph('terracotta','hour'),150,650,3,460,520),True)
# 10 before / after diagonal
add('Clay to candle',INK,film(48,30,1080,1350,'left:0;top:0')+A("left:0;top:0;width:1080px;height:1350px;background:#F2EFEA;clip-path:polygon(100% 30%,100% 100%,0 100%)")+im(cut('moss','watch'),f'left:600px;bottom:90px;height:820px;{SH}')+hand('clay',90,'left:70px;top:90px;color:#EDE9E1')+hand('candle',90,'left:120px;bottom:120px;color:#0D0B09'),True)
# 11 long shadow on colour
add('Long shadow',G['sand'][1],im(cut('peat','watch'),'left:470px;top:160px;height:900px;filter:brightness(0) opacity(.18) blur(6px);transform:skewX(-40deg) translateX(-150px);transform-origin:bottom')+im(cut('peat','watch'),'left:430px;top:160px;height:900px')+t('Minuit',120,'left:56px;top:80px',250))
# 12 reflection on dark
add('Reflection',INK,im(cut('sand','watch'),'left:50%;top:150px;transform:translateX(-50%);height:760px')+im(cut('sand','watch'),'left:50%;top:910px;transform:translateX(-50%) scaleY(-1);height:760px;opacity:.25;-webkit-mask-image:linear-gradient(to top,transparent 55%,#000)')+t('Aurore',96,'left:56px;top:70px;color:#EDE9E1',250),True)
# 13 type sandwich: text behind and in front
add('Type around the piece',G['terracotta'][1],t('No two',230,'left:40px;top:120px;color:#EDE9E1',250)+im(cut('terracotta','hour'),f'left:50%;top:300px;transform:translateX(-50%);height:720px;{SH}')+t('alike',230,'right:40px;bottom:120px;color:#EDE9E1',250),True)
# 14 film still with handwritten scribble
add('Film still, scribbled',INK,film(51,50,1080,1350,'left:0;top:0')+hand('every glaze is one of a kind',62,'left:60px;top:90px;color:#fff;transform:rotate(-3deg)'),True)
# 15 sketch meets product
add('Sketch and product',PB,bg(f'{PK}SORA-sketches-candles.png',1080,1350,'left:0;top:0;opacity:.95','50% 40%','contain')+im(cut('lichen','hour'),f'left:540px;bottom:110px;height:560px;{SH}'))
# 16 swatch chips
add('Glaze chips',CR,im(cut('umber','watch'),f'left:90px;top:130px;height:980px;{SH}')+''.join(A(f"left:640px;top:{130+i*160}px;width:360px;height:140px;background:{G[k][1]};border-radius:6px")+s(G[k][0],28,f"left:660px;top:{150+i*160}px;color:{'#0D0B09' if i<2 else '#EDE9E1'}") for i,k in enumerate(O)))
# 17 gradient between glazes
add('Glaze to glaze',INK,A(f"left:0;top:0;width:1080px;height:1350px;background:linear-gradient(160deg,{G['sand'][1]},{G['terracotta'][1]} 55%,{G['umber'][1]})")+''.join(im(cut(k),f'left:{80+i*330}px;bottom:{140+i*60}px;height:{380+i*40}px;{SH}') for i,k in enumerate(['sand','terracotta','umber']))+t('Dawn to dusk',96,'left:56px;top:80px;color:#0D0B09',250),True)
# 18 magazine cover
add('Magazine cover',INK,bg(ph('peat','watch'),1080,1350,'left:0;top:0')+t('Minuit',230,'left:40px;top:40px;color:#0D0B09',200)+s('80 hours',28,'left:56px;bottom:70px'))
# 19 film strip of three, vertical band on colour
add('Process strip',G['moss'][1],''.join(film(n,50,560,400,f'left:260px;top:{60+i*420}px;border-radius:4px') for i,n in enumerate([48,51,52]))+hand('by hand',80,'left:60px;top:600px;color:#EDE9E1;transform:rotate(-90deg);transform-origin:left top'),True)
# 20 giant crop of the cutout edge
add('Close to the glaze',G['lichen'][1],im(cut('lichen','watch'),'left:200px;top:-100px;height:1700px')+t('Brume',100,'left:56px;bottom:80px;color:#0D0B09',250))
# 21 four colour quadrants with pieces
add('Four colour quadrants',INK,''.join(A(f"left:{(i%2)*540}px;top:{(i//2)*675}px;width:540px;height:675px;background:{G[k][1]}")+im(cut(k),f'left:{(i%2)*540+110}px;top:{(i//2)*675+130}px;height:420px;{SH}') for i,k in enumerate(['sand','moss','terracotta','peat'])),True)
# 22 photo with colour block cut out
add('Photo and colour block',INK,bg(GOLD,1080,1350,'left:0;top:0','62% 50%')+A(f"left:0;bottom:0;width:560px;height:520px;background:{G['terracotta'][1]}")+t('Golden<br>hour',110,'left:56px;bottom:200px;color:#EDE9E1',250),True)
# 23 hand-poured with pouring still and circle sticker
add('Sticker',CR,film(52,50,1080,1350,'left:0;top:0')+A(f"left:700px;top:110px;width:280px;height:280px;border-radius:50%;background:{G['sand'][1]};display:flex;align-items:center;justify-content:center;transform:rotate(-12deg)","<span style=\"font:400 58px/1 'Pen';text-align:center\">hand-<br>poured</span>"),True)
# 24 grid with one odd out
add('One odd out',PB,''.join(im(cut('sand' if i!=7 else 'terracotta'),f'left:{70+(i%3)*320}px;top:{120+(i//3)*370}px;height:300px') for i in range(9))+s('No two alike',28,'left:70px;bottom:70px'))
# 25 night photo with colour wash
add('Night, colour wash',INK,bg(NIGHT,1080,1350,'left:0;top:0','80% 50%',extra='filter:sepia(.4) saturate(1.4)')+t('Light it<br>at night',120,'left:56px;bottom:90px;color:#EDE9E1',250),True)
# 26 box from photo + piece
add('Gift',G['terracotta'][1],bg(GOLD,700,900,'left:330px;top:250px;border-radius:8px','92% 70%','auto 160%')+im(cut('umber','watch'),f'left:90px;bottom:90px;height:820px;{SH}')+t('Gift it',120,'left:56px;top:70px;color:#EDE9E1',250),True)
# 27 big hand-drawn circle around piece
add('Circled',PB,im(ph('terracotta','watch'),'left:0;top:0;width:1080px;height:1350px')+A('left:225px;top:190px;width:510px;height:900px;border:5px solid #BF6D47;border-radius:50%;transform:rotate(-8deg)')+hand('this one',90,'left:600px;top:130px;color:#BF6D47;transform:rotate(-6deg)'))
# 28 carousel cover with peek of next
add('Carousel cover',G['moss'][1],im(cut('moss','watch'),f'left:240px;top:380px;height:880px;{SH}')+im(cut('sand','watch'),f'left:940px;top:300px;height:900px;{SH}')+t('Meet the<br>glazes',120,'left:56px;top:70px;color:#EDE9E1',250)+s('Swipe',26,'left:56px;bottom:70px;color:#EDE9E1'),True)
# 29 product photo with handwritten labels
add('Annotated',PB,im(ph('umber','watch'),'left:0;top:0;width:1080px;height:1350px')+hand('amber banding',64,'left:90px;top:520px;color:#6A4A32;transform:rotate(-4deg)')+hand('hand-thrown rim',64,'left:620px;top:260px;color:#6A4A32;transform:rotate(3deg)')+hand('80 hours',64,'left:640px;top:1100px;color:#6A4A32'))
# 30 photo + oversized logo bleeding
add('Oversized logo',INK,bg(ph('moss','hour'),1080,1350,'left:0;top:0')+A('left:-40px;bottom:-60px;opacity:.9',logo('#0D0B09',760)),False,False)
def wrap(n,bgc,inner,dark,mark):
    m=A('right:56px;bottom:56px;z-index:50',logo(CR if dark else INK,56)) if mark else ''
    return f'<section class="post" style="background:{bgc}">{inner}{m}</section>'
css=b.CSS+"@font-face{font-family:'Pen';src:url('file:///tmp/fonts/node_modules/@fontsource/nanum-pen-script/files/nanum-pen-script-latin-400-normal.woff2')}.post{width:1080px;height:1350px;position:relative;overflow:hidden;padding:0}"
open('posts.html','w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css}</style></head><body style="margin:0">{"".join(wrap(*x) for x in p)}</body></html>')
open('names.txt','w').write('\n'.join(x[0] for x in p))
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as pw:
        br=await pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files'])
        pg=await br.new_page(viewport={'width':1080,'height':1350})
        await pg.goto('file:///home/claude/ideas3/posts.html',wait_until='networkidle'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(1500)
        for i,el in enumerate(await pg.query_selector_all('.post')): await el.screenshot(path=f'idea-{i+1:02d}.png')
        await br.close()
asyncio.run(main()); print(len(p))
