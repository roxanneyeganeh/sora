import asyncio, sys
sys.path.insert(0,'/home/claude/brand')
import build as b
from build import logo, GL, pos
F='file://'; S=F+'/home/claude/site/'; R=F+'/home/claude/sora/'; FD=F+'/home/claude/brand/film/'
INK,CR,PB,ST='#0D0B09','#EDE9E1','#F2EFEA','#8A8278'
G=[('sand','Aurore','Dawn','#D6C6A8'),('lichen','Brume','Mist','#A9A68A'),('terracotta','Crépuscule','Dusk','#BF6D47'),('umber','Braise','Embers','#6A4A32'),('moss','Sous-Bois','Forest floor','#3F4A33'),('peat','Minuit','Midnight','#2A211B')]
L='border:1px solid #CFC8BC'; LD='border:1px solid #433B33'
def A(css,inner=''): return f'<div class="abs" style="{css}">{inner}</div>'
def ttl(x,col=INK,css='left:72px;top:64px'): return A(f"{css};font:300 40px/1.1 'Inter Tight';letter-spacing:-.03em;color:{col}",x)
def sm(x,col=INK,css=''): return A(f"{css};font:400 20px/1.45 'Work Sans';color:{col}",x)
def im(src,css): return f'<img src="{src}" class="abs" style="{css}">'
def cover(src,w,h,css='',pos='50% 50%',size='cover'): return A(f"{css};width:{w}px;height:{h}px;background:url('{src}') {pos}/{size} no-repeat")
def zoom(src,sw,sh,cx,cy,sc,w=1080,h=1350,css=''):
    return A(f"{css};width:{w}px;height:{h}px;background:url('{src}') {w/2-cx*sc:.0f}px {h/2-cy*sc:.0f}px/{sw*sc:.0f}px {sh*sc:.0f}px no-repeat")
P=[]
def add(name,bg,inner): P.append((name,bg,inner))
add('Cover',INK,A('left:50%;top:50%;transform:translate(-50%,-50%)',logo(CR,300)))
add('Golden hour',INK,zoom(S+'mk/gold-1.jpg',1600,1002,900,560,1.40))
add('Wordmark',CR,A('left:50%;top:50%;transform:translate(-50%,-50%)',logo(INK,380)))
add('Construction',PB,im(R+'logo/SORA-logo-construction-F2EFEA-4x5-4K.png','left:0;top:0;width:1080px;height:1350px'))
add('Glaze logo','#100D0B',''.join(A(f"left:{(i%2)*540}px;top:{(i//2)*450}px;width:540px;height:450px;background:{['#16120F','#1C1713'][(i+(i//2))%2]};display:flex;align-items:center;justify-content:center",logo(None,170,(pos[i][0],pos[i][1],GL[i][1]),f'c{i}')) for i in range(6)))
add('Palette',INK,''.join(A(f"left:0;top:{i*225}px;width:1080px;height:225px;background:{c}")+A(f"left:72px;top:{i*225+84}px;font:300 44px/1 'Inter Tight';letter-spacing:-.03em;color:{INK if i<2 else CR}",n)+A(f"right:72px;top:{i*225+96}px;font:400 20px 'Work Sans';color:{INK if i<2 else CR};opacity:.8",f'{m} &nbsp; {c}') for i,(k,n,m,c) in enumerate(G)))
add('Typography',CR,A("left:72px;top:150px;font:300 420px/1 'Inter Tight';letter-spacing:-.05em",'Aa')+A("left:76px;top:700px;width:936px;font:300 64px/1.15 'Inter Tight';letter-spacing:-.03em",'No two alike')+A("left:76px;top:860px;width:900px;font:400 30px/1.5 'Work Sans'",'Every ceramic is shaped and glazed by hand, allowing colour, texture and form to take on a life of their own.')+A(f"left:76px;top:1120px;width:936px;font:400 24px/1.6 'Work Sans';color:{ST}",'ABCDEFGHIJKLMNOPQRSTUVWXYZ<br>abcdefghijklmnopqrstuvwxyz 0123456789'))
add('Six glazes',PB,''.join(im(f'{S}k-{k}-hour.webp',f'left:{(i%2)*540+120}px;top:{(i//2)*450+50}px;height:350px') for i,(k,n,m,c) in enumerate(G)))
add('Two sizes',PB,im(S+'k-umber-hour.webp','left:150px;bottom:200px;height:500px')+im(S+'k-umber-watch.webp','left:570px;bottom:200px;height:900px'))
add('Product',PB,im(S+'p-terracotta-watch.jpg','left:0;top:0;width:1080px;height:1350px'))
add('Night',INK,zoom(S+'mk/night-1-nolight.jpg',1600,1002,800,520,1.55))
add('Film',INK,''.join(A(f"left:0;top:{i*450}px;width:1080px;height:450px;background:url('{FD}film-{n}.png') 50% 0/1080px 540px no-repeat") for i,n in enumerate([48,51,53])))
add('Film still',INK,zoom(FD+'film-50.png',1200,600,600,270,2.6))
add('Sketches','#EDE9E0',im(R+'sketches-and-drawings/SORA-sketches-candles.png','left:0;top:304px;width:1080px;-webkit-mask-image:linear-gradient(to bottom,transparent,#000 9%,#000 91%,transparent),linear-gradient(to right,transparent,#000 5%,#000 95%,transparent);-webkit-mask-composite:source-in'))
add('Technical drawing','#F4F0E8',cover(R+'sketches-and-drawings/SORA-technical-drawing-80-hours.png',1080,1350,'left:0;top:0','50% 50%','100% auto'))
add('Packaging',CR,cover(R+'sketches-and-drawings/SORA-dieline-80-hours-box.png',1080,675,'left:0;top:0','20% 30%','auto 150%')+zoom(S+'mk/gold-1.jpg',1600,1002,1302,690,1.9,1080,675,'left:0;top:675px'))
add('Brand guidelines',CR,im(F+'/home/claude/carousel/gl/hi-1-01.png','left:0;top:0;width:1080px;height:675px')+im(F+'/home/claude/carousel/gl/hi-15-15.png','left:0;top:675px;width:1080px;height:675px'))
add('Website','#28221D',im(R+'website-stills/desktop-01-home-hero.png','left:0;top:0;width:1080px;height:675px')+im(R+'website-stills/desktop-08-shop.png','left:0;top:675px;width:1080px;height:675px'))
add('Mobile',CR,cover(R+'website-stills/mobile-01-home-hero.png',540,1350,'left:0;top:0','50% 0')+cover(R+'website-stills/mobile-09-product.png',540,1350,'left:540px;top:0','50% 0'))
pick=[1,13,11,12,27,21,10,28,26]
add('Social','#28221D',''.join(im(F+f'/home/claude/ideas6/final/post-{n:02d}.png',f'left:{(i%3)*360}px;top:{(i//3)*450}px;width:360px;height:450px') for i,n in enumerate(pick)))
css=b.CSS+'.post{width:1080px;height:1350px;position:relative;overflow:hidden;padding:0}'
open('posts.html','w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css}</style></head><body style="margin:0">'+''.join(f'<section class="post" style="background:{bg}">{inner}</section>' for n,bg,inner in P)+'</body></html>')
open('names.txt','w').write('\n'.join(n for n,bg,i in P))
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as pw:
        br=await pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files'])
        pg=await br.new_page(viewport={'width':1080,'height':1350},device_scale_factor=3)
        await pg.goto('file:///home/claude/carousel/posts.html',wait_until='networkidle'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(2000)
        for i,el in enumerate(await pg.query_selector_all('.post')): await el.screenshot(path=f'/home/claude/deliverables/SORA-instagram-carousel/SORA-carousel-{i+1:02d}.png')
        await br.close()
asyncio.run(main()); print(len(P))
