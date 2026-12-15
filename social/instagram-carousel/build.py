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
# 1 cover
add('Cover',INK,A('left:50%;top:46%;transform:translate(-50%,-50%)',logo(CR,300))+sm('Brand identity, packaging, film and website',ST,'left:72px;bottom:68px')+sm('2026',ST,'right:72px;bottom:68px'))
# 2 golden hour
add('Golden hour',INK,zoom(S+'mk/gold-1.jpg',1600,1002,900,560,1.40))
# 3 wordmark
add('Wordmark',CR,A('left:50%;top:50%;transform:translate(-50%,-50%)',logo(INK,380)))
# 4 construction
add('Construction',PB,im(R+'logo/SORA-logo-construction-F2EFEA-4x5-4K.png','left:0;top:0;width:1080px;height:1350px'))
# 5 glaze logo
gl=''.join(A(f'left:{72+(i%2)*474}px;top:{170+(i//2)*370}px;width:462px;height:350px;background:#1A1612;display:flex;align-items:center;justify-content:center',logo(None,150,(pos[i][0],pos[i][1],GL[i][1]),f'c{i}'))+sm(G[i][1],ST,f'left:{72+(i%2)*474}px;top:{526+(i//2)*370}px;font-size:16px') for i in range(6))
add('Glaze logo','#100D0B',ttl('Glaze logo',CR)+gl.replace("font-size:16px","font-size:16px;display:none"))
# 6 palette
pal=''.join(A(f"left:0;top:{i*225}px;width:1080px;height:225px;background:{c}")+A(f"left:72px;top:{i*225+84}px;font:300 44px/1 'Inter Tight';letter-spacing:-.03em;color:{INK if i<2 else CR}",n)+A(f"right:72px;top:{i*225+96}px;font:400 20px 'Work Sans';color:{INK if i<2 else CR};opacity:.8",f'{m} &nbsp; {c}') for i,(k,n,m,c) in enumerate(G))
add('Six glazes',INK,pal)
# 7 type
add('Typography',CR,ttl('Typography')+A("left:72px;top:230px;font:300 330px/1 'Inter Tight';letter-spacing:-.05em",'Aa')+sm('Inter Tight, Light',INK,'left:80px;top:590px')+A("left:72px;top:680px;width:936px;font:300 46px/1.25 'Inter Tight';letter-spacing:-.02em",'No two alike')+A("left:72px;top:800px;width:936px;font:400 26px/1.5 'Work Sans'",'Every ceramic is shaped and glazed by hand, allowing colour, texture and form to take on a life of their own.')+sm('Work Sans, Regular',INK,'left:72px;top:1010px')+A(f"left:72px;top:1080px;width:936px;font:400 22px/1.6 'Work Sans';color:{ST}",'ABCDEFGHIJKLMNOPQRSTUVWXYZ<br>abcdefghijklmnopqrstuvwxyz 0123456789'))
# 8 six glazes product
pr=''.join(im(f'{S}k-{k}-hour.webp',f'left:{72+(i%3)*318}px;top:{220+(i//3)*520}px;width:300px')+sm(n,INK,f'left:{72+(i%3)*318}px;top:{640+(i//3)*520}px') for i,(k,n,m,c) in enumerate(G))
add('Six glazes, product',PB,ttl('Six glazes')+pr)
# 9 two sizes
add('Two sizes',PB,ttl('Two sizes')+im(S+'k-umber-hour.webp','left:150px;bottom:300px;height:470px')+im(S+'k-umber-watch.webp','left:570px;bottom:300px;height:840px')+sm('40 hours',INK,'left:250px;bottom:230px')+sm('80 hours',INK,'left:700px;bottom:230px'))
# 10 product photo
add('Product',PB,im(S+'p-terracotta-watch.jpg','left:0;top:0;width:1080px;height:1350px'))
# 11 night
add('Night',INK,zoom(S+'mk/night-1-nolight.jpg',1600,1002,800,520,1.55))
# 12 film
add('Film',INK,ttl('Film',CR)+''.join(A(f"left:72px;top:{190+i*388}px;width:936px;height:368px;background:url('{FD}film-{n}.png') 50% 0/936px 468px no-repeat") for i,n in enumerate([48,51,53])))
# 13 film still
add('Film still',INK,zoom(FD+'film-50.png',1200,600,600,250,2.5))
# 14 sketches
add('Sketches','#F3EFE6',ttl('Sketches')+im(R+'sketches-and-drawings/SORA-sketches-candles.png',f'left:72px;top:200px;width:936px;{L}')+im(R+'sketches-and-drawings/SORA-sketches-boxes.png',f'left:72px;top:880px;width:936px;height:390px;object-fit:cover;object-position:50% 40%;{L}'))
# 15 technical drawings
add('Technical drawings',CR,ttl('Technical drawings')+im(R+'sketches-and-drawings/SORA-technical-drawing-40-hours.png',f'left:72px;top:200px;width:936px;{L}')+im(R+'sketches-and-drawings/SORA-technical-drawing-80-hours.png',f'left:72px;top:880px;width:936px;height:390px;object-fit:cover;object-position:50% 50%;{L}'))
# 16 packaging
add('Packaging',CR,ttl('Packaging')+im(R+'sketches-and-drawings/SORA-dieline-80-hours-box.png',f'left:72px;top:200px;width:936px;{L}')+zoom(S+'mk/gold-1.jpg',1600,1002,1302,690,1.9,936,390,f'left:72px;top:880px'))
# 17 guidelines
add('Brand guidelines',CR,ttl('Brand guidelines')+sm('37 pages',ST,'left:74px;top:122px')+im(F+'/home/claude/carousel/gl/hi-1-01.png',f'left:72px;top:230px;width:936px;{LD}')+im(F+'/home/claude/carousel/gl/hi-15-15.png',f'left:72px;top:850px;width:936px;height:420px;object-fit:cover;object-position:50% 0;{L}'))
# 18 website desktop
add('Website','#28221D',ttl('Website',CR)+im(R+'website-stills/desktop-01-home-hero.png','left:72px;top:200px;width:936px;border-radius:10px')+im(R+'website-stills/desktop-08-shop.png','left:72px;top:820px;width:936px;height:450px;object-fit:cover;object-position:50% 0;border-radius:10px'))
# 19 mobile
add('Mobile',CR,ttl('Mobile')+''.join(im(R+f'website-stills/mobile-{n}.png',f'left:{72+i*318}px;top:390px;width:300px;border-radius:28px;{L}') for i,n in enumerate(['01-home-hero','08-shop','09-product'])))
# 20 social
order=open('/home/claude/ideas6/final/order.txt').read().split('\n')
pick=[1,13,11,12,27,21,10,28,26]
add('Social','#28221D',ttl('Social',CR)+''.join(im(F+f'/home/claude/ideas6/final/post-{n:02d}.png',f'left:{72+(i%3)*314}px;top:{200+(i//3)*384}px;width:306px;height:375px;object-fit:cover') for i,n in enumerate(pick)))
css=b.CSS+'.post{width:1080px;height:1350px;position:relative;overflow:hidden;padding:0}'
open('posts.html','w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css}</style></head><body style="margin:0">'+''.join(f'<section class="post" style="background:{bg}">{inner}</section>' for n,bg,inner in P)+'</body></html>')
open('names.txt','w').write('\n'.join(n for n,bg,i in P))
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as pw:
        br=await pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files'])
        pg=await br.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2)
        await pg.goto('file:///home/claude/carousel/posts.html',wait_until='networkidle'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(2000)
        for i,el in enumerate(await pg.query_selector_all('.post')): await el.screenshot(path=f'/home/claude/deliverables/SORA-instagram-carousel/SORA-carousel-{i+1:02d}.png')
        await br.close()
asyncio.run(main()); print(len(P))
