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
M=R+'website-stills/'
def phone(src,x,y,w):
    sw=w-24; sh=sw*1688/780
    return A(f'left:{x}px;top:{y}px;width:{w}px;height:{sh+24:.0f}px;background:#141110;border-radius:{w*.15:.0f}px;padding:12px;box-sizing:border-box;box-shadow:0 30px 60px rgba(0,0,0,.28),0 0 0 1.5px #3A332D inset',f"<div style=\"width:{sw}px;height:{sh:.0f}px;border-radius:{w*.12:.0f}px;background:url('{src}') 0 0/100% 100%\"></div>")
add('two-phones-A-inline','#28221D',phone(M+'mobile-01-home-hero.png',150,289,370)+phone(M+'mobile-09-product.png',560,289,370))
add('two-phones-A-staggered','#28221D',phone(M+'mobile-01-home-hero.png',150,249,370)+phone(M+'mobile-09-product.png',560,329,370))
add('two-phones-B-inline','#28221D',phone(M+'mobile-04-home-drawings.png',150,289,370)+phone(M+'mobile-12-footer-glaze.png',560,289,370))
add('two-phones-B-staggered','#28221D',phone(M+'mobile-04-home-drawings.png',150,249,370)+phone(M+'mobile-12-footer-glaze.png',560,329,370))
add('three-phones-A-inline',CR,phone(M+'mobile-01-home-hero.png',60,365,300)+phone(M+'mobile-08-shop.png',390,365,300)+phone(M+'mobile-09-product.png',720,365,300))
add('three-phones-A-staggered',CR,phone(M+'mobile-01-home-hero.png',60,400,300)+phone(M+'mobile-08-shop.png',390,330,300)+phone(M+'mobile-09-product.png',720,400,300))
add('three-phones-B-inline',CR,phone(M+'mobile-02-home-night.png',60,365,300)+phone(M+'mobile-05-home-golden.png',390,365,300)+phone(M+'mobile-10-hero-logo.png',720,365,300))
add('three-phones-B-staggered',CR,phone(M+'mobile-02-home-night.png',60,400,300)+phone(M+'mobile-05-home-golden.png',390,330,300)+phone(M+'mobile-10-hero-logo.png',720,400,300))
add('three-phones-A-inline-light',PB,phone(M+'mobile-01-home-hero.png',60,365,300)+phone(M+'mobile-08-shop.png',390,365,300)+phone(M+'mobile-09-product.png',720,365,300))
add('three-phones-B-inline-light',PB,phone(M+'mobile-02-home-night.png',60,365,300)+phone(M+'mobile-05-home-golden.png',390,365,300)+phone(M+'mobile-10-hero-logo.png',720,365,300))
css=b.CSS+'.post{width:1080px;height:1350px;position:relative;overflow:hidden;padding:0}'
open('posts.html','w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css}</style></head><body style="margin:0">'+''.join(f'<section class="post" style="background:{bg}">{inner}</section>' for n,bg,inner in P)+'</body></html>')
open('names.txt','w').write('\n'.join(n for n,bg,i in P))
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as pw:
        br=await pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files'])
        pg=await br.new_page(viewport={'width':1080,'height':1350},device_scale_factor=3)
        await pg.goto('file:///home/claude/carousel/posts.html',wait_until='networkidle'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(2000)
        for i,el in enumerate(await pg.query_selector_all('.post')): await el.screenshot(path=f'/home/claude/carousel/ph8-{i+1}.png')
        await br.close()
asyncio.run(main()); print(len(P))
