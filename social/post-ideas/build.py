import asyncio, sys, numpy as np
from PIL import Image
sys.path.insert(0,'/home/claude/brand')
import build as b
from build import logo
SD='/home/claude/site/'; S='file://'+SD; FD='file:///home/claude/brand/film/'
INK,CR,PB='#0D0B09','#EDE9E1','#F2EFEA'
G={'sand':('Aurore','#D6C6A8'),'lichen':('Brume','#A9A68A'),'terracotta':('Crépuscule','#BF6D47'),'umber':('Braise','#6A4A32'),'moss':('Sous-Bois','#3F4A33'),'peat':('Minuit','#2A211B')}
O=['sand','lichen','terracotta','umber','moss','peat']
def A(css,inner=''): return f'<div class="abs" style="{css}">{inner}</div>'
def t(x,size,css='',w=250,lh=.95): return A(f"{css};font:{w} {size}px/{lh} 'Inter Tight';letter-spacing:-.045em",x)
def s(x,size=26,css=''): return A(f"{css};font:400 {size}px/1.4 'Work Sans'",x)
def hand(x,size=64,css=''): return A(f"{css};font:400 {size}px/1 'Pen';white-space:nowrap",x)
def im(src,css): return f'<img src="{src}" class="abs" style="{css}">'
cut=lambda k,f='hour': f'{S}k-{k}-{f}.webp'; ph=lambda k,f: f'{S}p-{k}-{f}.jpg'
NIGHT,GOLD=f'{S}mk/night-1-nolight.jpg',f'{S}mk/gold-1.jpg'
F=lambda n: f'{FD}film-{n}.png'
WASH='filter:sepia(.4) saturate(1.4)'
def bg(src,w,h,css='',pos='50% 50%',size='cover',extra=''): return A(f"{css};width:{w}px;height:{h}px;background:url('{src}') {pos}/{size} no-repeat;{extra}")
def film(n,x=50,w=1080,h=1350,css='',extra=''):
    sc=max(h/540,w/1200); return bg(F(n),w,h,css,f'{x}% 0',f'{1200*sc:.0f}px {600*sc:.0f}px',extra)
SH='filter:drop-shadow(0 40px 40px rgba(0,0,0,.22))'
def arrow(x1,y1,x2,y2,c,bend=60):
    mx,my=(x1+x2)/2,(y1+y2)/2; dx,dy=x2-x1,y2-y1; L=(dx*dx+dy*dy)**.5 or 1
    cx,cy=mx-dy/L*bend,my+dx/L*bend
    ax,ay=x2-cx,y2-cy; la=(ax*ax+ay*ay)**.5; ux,uy=ax/la,ay/la
    h1=(x2-22*ux+12*uy,y2-22*uy-12*ux); h2=(x2-22*ux-12*uy,y2-22*uy+12*ux)
    return f'<svg class="abs" style="left:0;top:0" width="1080" height="1350"><path d="M{x1} {y1} Q{cx:.0f} {cy:.0f} {x2} {y2} M{h1[0]:.0f} {h1[1]:.0f} L{x2} {y2} L{h2[0]:.0f} {h2[1]:.0f}" fill="none" stroke="{c}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def bbox(k,f):
    a=np.asarray(Image.open(f'{SD}p-{k}-{f}.jpg').convert('RGB').resize((1080,1350))).astype(int)
    bgc=a[30:80,30:80].reshape(-1,3).mean(0); d=np.abs(a-bgc).sum(2)>70
    ys,xs=np.where(d); return int(np.percentile(xs,1)),int(np.percentile(ys,.5)),int(np.percentile(xs,99)),int(np.percentile(ys,99.5))
def chips(k,f='hour',n=5):
    a=np.asarray(Image.open(f'{SD}k-{k}-{f}.webp').convert('RGBA')); px=a[a[...,3]>250][:,:3]
    q=Image.fromarray(px.reshape(1,-1,3).astype('uint8')).quantize(n+2,method=Image.Quantize.MEDIANCUT)
    pal=q.getpalette()[:3*(n+2)]; cnt=sorted(q.getcolors(),reverse=True)
    cols=[tuple(pal[i*3:i*3+3]) for c,i in cnt][:n]
    cols.sort(key=lambda c:-(.3*c[0]+.59*c[1]+.11*c[2])); return ['#%02X%02X%02X'%c for c in cols]
def hex_ink(k,f='hour'): return chips(k,f,5)[-1]
p=[]
def add(n,bgc,inner,dark=False): p.append((n,bgc,inner,dark))
# A annotated product photos
NOTES={'sand':('pale sand','and cream','first light','40 hours'),'lichen':('soft grey-green','','morning mist','80 hours'),
'terracotta':('warm pink','and terracotta','a low sun','40 hours'),'umber':('deep brown,','banded<br>with amber','a fire burning down','40 hours'),
'moss':('blue-green','and moss<br>over clay','the shade under trees','80 hours'),'peat':('dark smoked','brown,<br>almost black','the end of the day','40 hours')}
FORM={'sand':'watch','lichen':'hour','terracotta':'watch','umber':'hour','moss':'hour','peat':'watch'}
for k in O:
    f=FORM[k]; sz=NOTES[k][3]; f='watch' if sz=='80 hours' else 'hour'
    x0,y0,x1,y1=bbox(k,f); c=hex_ink(k,f) if k not in('sand','lichen') else '#6A4A32'
    a,a2,m,_=NOTES[k]; h=(y1-y0)
    inner=im(ph(k,f),'left:0;top:0;width:1080px;height:1350px')
    inner+=hand(a+('<br>'+a2 if a2 else ''),60,f'left:60px;top:{y0+h*.42-(150 if not a2 else 230 if '<br>' in a2 else 190):.0f}px;color:{c};transform:rotate(-4deg);line-height:.95')+arrow(150,int(y0+h*.42-20),x0-14,int(y0+h*.5),c,-50)
    inner+=hand(m,60,f'right:60px;top:{max(110,y0-140)}px;color:{c};transform:rotate(3deg)')+arrow(880,max(190,y0-60),x1-30,y0+30,c,50)
    inner+=hand(sz,60,f'right:120px;top:{y1-40}px;color:{c}')
    inner+=t(G[k][0],72,'left:56px;top:66px;color:#0D0B09')
    add(f'Annotated, {G[k][0]}',PB,inner)
# B sampled chips
for i,k in enumerate(O):
    f='watch' if i%2 else 'hour'; cs=chips(k,f,5)
    if i%3==0:   # chips column right
        inner=im(cut(k,f),f'left:90px;top:{220 if f=="watch" else 330}px;height:{900 if f=="watch" else 700}px;{SH}')+''.join(A(f"left:700px;top:{200+j*190}px;width:300px;height:170px;background:{c};border-radius:6px") for j,c in enumerate(cs))
    elif i%3==1: # chips row bottom
        inner=im(cut(k,f),f'left:50%;top:160px;transform:translateX(-50%);height:{780 if f=="watch" else 640}px;{SH}')+''.join(A(f"left:{56+j*196}px;top:990px;width:180px;height:200px;background:{c};border-radius:6px") for j,c in enumerate(cs))
    else:        # fan of chips behind
        inner=''.join(A(f"left:340px;top:200px;width:400px;height:900px;background:{c};border-radius:10px;transform-origin:50% 120%;transform:rotate({-28+j*14}deg)") for j,c in enumerate(cs))+im(cut(k,f),f'left:50%;bottom:110px;transform:translateX(-50%);height:{760 if f=="watch" else 600}px;{SH}')
    inner+=t(G[k][0],72,'left:56px;top:66px')+hand('the colours in one piece',50,'left:60px;top:150px;color:#6B635A' if i%3!=1 else 'left:60px;top:150px;color:#6B635A')
    add(f'Colours from the glaze, {G[k][0]}',CR,inner)
# C moody photos with big type
add('Night, big type',INK,bg(NIGHT,1080,1350,'left:0;top:0','20% 50%',extra=WASH)+t('No two<br>alike',150,'left:56px;bottom:90px;color:#EDE9E1'),True)
add('Golden hour, big type',INK,bg(GOLD,1080,1350,'left:0;top:0','58% 50%',extra=WASH)+t('Shaped and<br>glazed by hand.',104,'left:56px;top:80px;color:#EDE9E1'),True)
for n,x,line,pos in [(48,40,'Every piece starts<br>with a little uncertainty.','top'),(51,50,'Every glaze is<br>one of a kind.','bottom'),(52,55,'Hand-poured','top'),(53,50,'A piece entirely its own,<br>and entirely yours.','bottom'),(50,50,'No two<br>alike','bottom')]:
    sz=150 if len(line)<24 else 96
    add('Film, big type',INK,film(n,x,extra=WASH)+A(f"left:0;{pos}:0;width:1080px;height:600px;background:linear-gradient(to {'bottom' if pos=='top' else 'top'},rgba(13,11,9,.55),transparent)")+t(line,sz,f'left:56px;{pos}:{90 if pos=="bottom" else 80}px;color:#EDE9E1'),True)
for k in ['peat','umber']:
    add('Product, dark wash',INK,bg(ph(k,'watch'),1080,1350,'left:0;top:0',extra='filter:brightness(.55) sepia(.35) saturate(1.3)')+t(G[k][0],170,'left:50px;bottom:80px;color:#EDE9E1',200),True)
# E chips sampled from photos
def photo_chips(path,n=5):
    q=Image.open(path).convert('RGB').resize((200,125)).quantize(n,method=Image.Quantize.MEDIANCUT); pal=q.getpalette()[:3*n]
    cs=[tuple(pal[i*3:i*3+3]) for i in range(n)]; cs.sort(key=lambda c:-(.3*c[0]+.59*c[1]+.11*c[2])); return ['#%02X%02X%02X'%c for c in cs]
for path,src,pos,name in [(SD+'mk/night-1-nolight.jpg',NIGHT,'70% 50%','Night, colour chips'),(SD+'mk/gold-1.jpg',GOLD,'55% 50%','Golden hour, colour chips')]:
    cs=photo_chips(path)
    add(name,INK,bg(src,1080,1350,'left:0;top:0',pos,extra=WASH)+''.join(A(f"left:56px;top:{80+j*130}px;width:220px;height:110px;background:{c};border-radius:6px;border:2px solid rgba(237,233,225,.55)") for j,c in enumerate(cs)),True)
# F collection with chips
add('Six glazes, six chips',CR,''.join(im(cut(k),f'left:{60+(j%3)*330}px;top:{140+(j//3)*560}px;height:330px;{SH}')+A(f"left:{60+(j%3)*330}px;top:{500+(j//3)*560}px;width:300px;height:90px;background:{G[k][1]};border-radius:6px")+s(G[k][0],24,f"left:{76+(j%3)*330}px;top:{524+(j//3)*560}px;color:{'#0D0B09' if j<2 else '#EDE9E1'}") for j,k in enumerate(O)))
# G annotated pair
c='#6A4A32'
add('Annotated, two sizes',PB,im(cut('umber'),f'left:150px;bottom:260px;height:440px;{SH}')+im(cut('umber','watch'),f'left:570px;bottom:260px;height:780px;{SH}')+hand('40 hours<br>c. 180 g of wax',58,f'left:90px;top:380px;color:{c};transform:rotate(-4deg);line-height:.95')+arrow(200,520,280,650,c,-40)+hand('80 hours<br>c. 370 g of wax',58,f'left:640px;top:1130px;color:{c};transform:rotate(2deg);line-height:.95')+arrow(700,1120,720,1070,c,30)+t('Braise',72,'left:56px;top:66px'))
# H annotated golden hour
add('Annotated, golden hour',INK,bg(GOLD,1080,1350,'left:0;top:0','78% 50%')+hand('logo on all four sides',62,'left:120px;top:1020px;color:#fff;transform:rotate(-3deg)')+arrow(560,1050,800,900,'#fff',-60),True)
# keep 3
add('Reflection, centred',INK,im(cut('sand','watch'),'left:50%;top:260px;transform:translateX(-50%);height:760px')+im(cut('sand','watch'),'left:50%;top:1020px;transform:translateX(-50%) scaleY(-1);height:760px;opacity:.25;-webkit-mask-image:linear-gradient(to top,transparent 60%,#000)')+t('Aurore',96,'left:56px;top:70px;color:#EDE9E1'),'nologo')
def wrap(n,bgc,inner,dark):
    m='' if dark=='nologo' else A('right:56px;bottom:56px;z-index:50',logo(CR if dark else INK,56))
    return f'<section class="post" style="background:{bgc}">{inner}{m}</section>'
css=b.CSS+"@font-face{font-family:'Pen';src:url('file:///tmp/fonts/node_modules/@fontsource/nanum-pen-script/files/nanum-pen-script-latin-400-normal.woff2')}.post{width:1080px;height:1350px;position:relative;overflow:hidden;padding:0}"
open('posts.html','w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css}</style></head><body style="margin:0">{"".join(wrap(*x) for x in p)}</body></html>')
open('names.txt','w').write('\n'.join(x[0] for x in p))
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as pw:
        br=await pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files'])
        pg=await br.new_page(viewport={'width':1080,'height':1350})
        await pg.goto('file:///home/claude/ideas4/posts.html',wait_until='networkidle'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(1500)
        for i,el in enumerate(await pg.query_selector_all('.post')): await el.screenshot(path=f'new-{i+1:02d}.png')
        await br.close()
asyncio.run(main()); print(len(p))
