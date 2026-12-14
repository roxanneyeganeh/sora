import asyncio, sys
sys.path.insert(0,'/home/claude/brand')
import build as b
from build import logo, GL, pos
S='file:///home/claude/site/'; FD='file:///home/claude/brand/film/'; P='file:///home/claude/pack/'; ST='file:///home/claude/stills/'
INK,CR,ST_='#0D0B09','#EDE9E1','#8A8278'
G={'sand':('Aurore','Dawn','#D6C6A8','Pale sand and cream, the first light of the day.'),'lichen':('Brume','Mist','#A9A68A','Soft grey-green, like morning mist over fields.'),
   'terracotta':('Crépuscule','Dusk','#BF6D47','Warm pink and terracotta, the colour of a low sun.'),'umber':('Braise','Embers','#6A4A32','Deep brown banded with amber, a fire burning down.'),
   'moss':('Sous-Bois','Forest floor','#3F4A33','Blue-green and moss over clay, the shade under trees.'),'peat':('Minuit','Midnight','#2A211B','Dark smoked brown, almost black, the end of the day.')}
ORDER=['sand','lichen','terracotta','umber','moss','peat']
def P_(bg,inner,col=INK): return f'<section class="post" style="background:{bg};color:{col}">{inner}</section>'
def A(css,inner=''): return f'<div class="abs" style="{css}">{inner}</div>'
def disp(t,size,css='',w=300): return A(f'{css};font:{w} {size}px/1 \'Inter Tight\';letter-spacing:-.045em',t)
def body(t,size=28,css=''): return A(f'{css};font:400 {size}px/1.45 \'Work Sans\'',t)
def mono(t,size=20,css=''): return A(f'{css};font:400 {size}px/1.4 \'Plex\';letter-spacing:.14em;text-transform:uppercase',t)
def im(src,css): return f'<img src="{src}" class="abs" style="{css}">'
cut=lambda k,f='hour': f'{S}k-{k}-{f}.webp'
L='border:1px solid #CFC8BC'
posts=[]
def add(name,html): posts.append((name,html))
# 1 full-bleed product shot + mono label
add('Product, full bleed', P_('#F2EFEA', im(f'{S}p-terracotta-watch.jpg','left:0;top:0;width:1080px;height:1350px')+mono('Crépuscule · 80 hours',22,'left:70px;bottom:70px;color:#0D0B09')))
# 2 glaze field, name at bottom
k='moss'; n,m,c,d=G[k]
add('Glaze field', P_(c, im(cut(k,'watch'),'left:50%;top:140px;transform:translateX(-50%);height:820px')+disp(n,120,'left:70px;bottom:120px',250)+mono(m,20,'left:74px;bottom:76px;opacity:.7'),CR))
# 3 split swatch / cutout
k='terracotta'; n,m,c,d=G[k]
add('Split: colour and piece', P_(CR, A(f'left:0;top:0;width:1080px;height:520px;background:{c}')+disp(n,96,'left:70px;top:70px;color:#EDE9E1',250)+mono(m,20,'left:74px;top:190px;color:#EDE9E1;opacity:.8')+im(cut(k),'left:50%;bottom:90px;transform:translateX(-50%);height:620px')))
# 4 night photo framed + small headline
add('Framed photograph', P_(INK, im(f'{S}mk/night-1-nolight.jpg','left:90px;top:300px;width:900px;border:1px solid #433B33')+disp('No two alike',64,'left:90px;bottom:150px;color:#EDE9E1',300)+mono('Night',18,'left:92px;top:90px;color:#8A8278'),CR))
# 5 type only
add('Type only', P_(CR, disp('No two<br>alike',190,'left:70px;top:420px',200)+A('right:70px;bottom:70px',logo(INK,70))))
# 6 film still with scene number
add('Film scene', P_(INK, mono('01 / 06',20,'left:70px;top:80px;color:#8A8278')+disp('Wedging',96,'left:70px;top:130px;color:#EDE9E1',250)+im(f'{FD}film-48.png','left:0;top:420px;width:1080px')+body('Every piece starts with a little uncertainty.',30,'left:70px;bottom:110px;color:#EDE9E1'),CR))
# 7 film diptych
add('Film diptych', P_(CR, im(f'{FD}film-51.png','left:0;top:0;width:1080px')+im(f'{FD}film-53.png','left:0;top:540px;width:1080px')+mono('04 Glazing · 06 The finished piece',18,'left:70px;top:1120px;color:#6B635A')+disp('Every glaze is one of a kind.',48,'left:70px;top:1170px',300)))
# 8 big stat 40 hours
add('Big number', P_(CR, disp('40',420,'left:50px;top:60px',200)+mono('Hours of burn',22,'left:74px;top:470px')+im(cut('sand'),'right:90px;bottom:90px;height:600px')+body('Aurore, 40 hours',26,'left:74px;bottom:90px')))
# 9 stat on glaze colour
k='umber'; n,m,c,d=G[k]
add('Stat on colour', P_(c, disp('c. 370 g',200,'left:60px;top:90px',200)+mono('Hand-poured wax · 80 hours',20,'left:70px;top:330px;opacity:.75')+im(cut(k,'watch'),'left:50%;bottom:80px;transform:translateX(-50%);height:760px'),CR))
# 10 technical drawing + specs
add('Drawing and specs', P_(INK, im(f'{P}SORA-technical-drawing-40-hours.png','left:70px;top:150px;width:940px')+mono('40 hours',20,'left:70px;top:80px;color:#8A8278')+A('left:70px;bottom:80px;font:400 22px/1.9 \'Plex\';letter-spacing:.14em;color:#EDE9E1','HEIGHT 84–93 MM<br>DIAMETER Ø 80 MM<br>WAX C. 180 G'),CR))
# 11 triptych cutouts
add('Three glazes', P_(CR, ''.join(im(cut(k),f'left:{60+i*330}px;bottom:300px;height:420px') for i,k in enumerate(['sand','lichen','terracotta']))+''.join(body(G[k][0],26,f'left:{90+i*330}px;bottom:240px') for i,k in enumerate(['sand','lichen','terracotta']))+disp('Dawn to dusk',80,'left:70px;top:90px',250)))
# 12 vertical bands palette
add('Glaze bands', P_(CR, ''.join(A(f'left:{i*180}px;top:0;width:180px;height:1350px;background:{G[k][2]}')+A(f'left:{i*180+40}px;bottom:70px;transform:rotate(-90deg);transform-origin:left bottom;font:300 34px \'Inter Tight\';color:{"#0D0B09" if i<2 else "#EDE9E1"};white-space:nowrap',G[k][0]) for i,k in enumerate(ORDER))))
# 13 swatch circles
add('Glaze circles', P_(CR, disp('Six glazes',80,'left:70px;top:90px',250)+A('left:70px;right:70px;top:330px;display:grid;grid-template-columns:repeat(3,1fr);gap:60px 30px',''.join(f'<div style="text-align:center"><div style="width:240px;height:240px;border-radius:50%;margin:0 auto;background:{G[k][2]}"></div><div style="margin-top:20px;font:300 30px \'Inter Tight\'">{G[k][0]}</div><div style="margin-top:6px;font:400 16px \'Plex\';letter-spacing:.14em;text-transform:uppercase;color:#6B635A">{G[k][1]}</div></div>' for k in ORDER))))
# 14 editorial glaze name
k='terracotta'; n,m,c,d=G[k]
add('Glaze name, editorial', P_(CR, disp(n,150,'left:60px;top:90px',200)+body(f'{m}. {d}',30,'left:70px;top:290px;width:620px')+A(f'left:70px;top:470px;width:940px;height:24px;background:{c}')+im(cut(k,'watch'),'left:50%;bottom:70px;transform:translateX(-50%);height:700px')))
# 15 series card
k='lichen'; n,m,c,d=G[k]
add('Glaze series', P_(INK, mono('Glaze 02 / 06',20,'left:70px;top:80px;color:#8A8278')+disp(n,140,'left:66px;top:140px;color:#EDE9E1',200)+body(d,30,'left:70px;top:330px;width:700px;color:#EDE9E1')+A(f'left:70px;right:70px;bottom:70px;height:520px;background:{c};display:flex;align-items:flex-end;justify-content:center',f'<img src="{cut(k)}" style="height:470px;margin-bottom:30px">'),CR))
# 16 photo + quote
add('Photograph and quote', P_(CR, im(f'{S}mk/gold-1.jpg','left:0;top:0;width:1080px')+disp('A piece entirely its own, and entirely yours.',62,'left:70px;top:770px;width:900px',300)))
# 17 logo ink
add('Logo on Ink', P_(INK, A('left:50%;top:50%;transform:translate(-50%,-50%)',logo(CR,380))))
# 18 glaze logo
add('Glaze logo', P_('#161310', A('left:50%;top:50%;transform:translate(-50%,-50%)',logo(None,440,(pos[0][0],pos[0][1],GL[0][1]),'g18')))) 
# 19 logo on glaze colour
add('Logo on glaze colour', P_(G['moss'][2], A('left:50%;top:50%;transform:translate(-50%,-50%)',logo(CR,360))+mono('Sous-Bois',20,'left:70px;bottom:70px;color:#EDE9E1;opacity:.8')))
# 20 size pair
k='peat'; n,m,c,d=G[k]
add('40 and 80 hours', P_('#F2EFEA', im(cut(k),'left:150px;bottom:300px;height:430px')+im(cut(k,'watch'),'left:560px;bottom:300px;height:760px')+mono('40 hours',20,'left:180px;bottom:230px')+mono('80 hours',20,'left:620px;bottom:230px')+disp(n,80,'left:70px;top:80px',250)))
# 21 dieline
add('Packaging', P_(CR, disp('On every side.',96,'left:70px;top:90px',250)+im(f'{P}SORA-dieline-80-hours-box.png',f'left:70px;top:330px;width:940px;{L}')+body('Blind-embossed. No foil, no ink.',28,'left:70px;bottom:90px')))
# 22 sketch
add('Sketch', P_('#F3EFE6', im(f'{P}SORA-sketches-candles.png','left:0;top:250px;width:1080px')+mono('Studies · 40 hours & 80 hours',20,'left:70px;top:90px;color:#6B635A')+body('Drawn by hand first.',30,'left:70px;bottom:110px')))
# 23 2x2 product grid
add('Four pieces', P_('#F2EFEA', ''.join(im(f'{S}p-{k}-{f}.jpg',f'left:{(i%2)*540}px;top:{(i//2)*675}px;width:540px') for i,(k,f) in enumerate([('sand','hour'),('lichen','watch'),('umber','watch'),('moss','hour')]))))
# 24 photo with text box overlay
add('Photograph, caption box', P_(INK, im(f'{S}mk/night-1-nolight.jpg','left:0;top:330px;width:1080px')+A('left:70px;bottom:120px;width:640px;padding:34px 38px;background:#EDE9E1;border-radius:14px;font:300 46px/1.1 \'Inter Tight\';letter-spacing:-.02em;color:#0D0B09','Candles lit, the only light in the room.'),CR))
# 25 film storyboard 6
add('Storyboard', P_(INK, mono('Film · 34 seconds',20,'left:70px;top:80px;color:#8A8278')+A('left:70px;right:70px;top:150px;display:grid;grid-template-columns:1fr 1fr;gap:18px',''.join(f'<div><img src="{FD}film-{n}.png" style="width:100%;display:block"><div style="margin-top:10px;font:400 16px \'Plex\';letter-spacing:.14em;text-transform:uppercase;color:#8A8278">{i+1:02d} {t}</div></div>' for i,(n,t) in enumerate([(48,'Wedging'),(49,'Throwing'),(50,'Shaping'),(51,'Glazing'),(52,'Pouring'),(53,'Finished')]))),CR))
# 26 shop card
k='moss'; n,m,c,d=G[k]
add('Shop card', P_('#F5F5F3', im(cut(k),'left:50%;top:140px;transform:translateX(-50%);height:700px')+A('left:70px;right:70px;bottom:120px;display:flex;justify-content:space-between;font:400 32px \'Work Sans\'',f'<span>{n}, <span style="color:#6F6F6F">40 hours</span></span><span>£68</span>')+A('left:70px;bottom:60px;font:400 22px \'Work Sans\';text-decoration:underline;text-underline-offset:6px','Shop the candles →')))
# 27 website screen
add('Website', P_(INK, im(f'{ST}desktop-09-product.png','left:70px;top:330px;width:940px;border-radius:12px;border:1px solid #433B33')+disp('Shop the candles',80,'left:70px;top:90px;color:#EDE9E1',250)+mono('Glaze by photograph, size by burn time',18,'left:72px;bottom:90px;color:#8A8278'),CR))
# 28 mobile screen
add('Mobile site', P_(CR, im(f'{ST}mobile-09-product.png','left:50%;top:90px;transform:translateX(-50%);height:1170px;border-radius:40px;border:1px solid #BDB5A8')))
# 29 glaze palette with names + meanings list
add('Glaze index', P_(INK, disp('Glazes',96,'left:70px;top:90px;color:#EDE9E1',250)+A('left:70px;right:70px;top:300px',''.join(f'<div style="display:flex;align-items:center;gap:30px;margin-bottom:34px"><div style="width:110px;height:110px;background:{G[k][2]};border:1px solid #433B33"></div><div><div style="font:300 40px \'Inter Tight\';color:#EDE9E1">{G[k][0]}</div><div style="font:400 17px \'Plex\';letter-spacing:.14em;text-transform:uppercase;color:#8A8278;margin-top:6px">{G[k][1]}</div></div></div>' for k in ORDER)),CR))
# 30 big name over cutout on white
k='sand'; n,m,c,d=G[k]
add('Name behind piece', P_('#FFFFFF', disp(n,260,'left:40px;top:330px;color:#E9E3D8',200)+im(cut(k,'watch'),'left:50%;bottom:110px;transform:translateX(-50%);height:900px')+mono('Aurore · 80 hours',20,'left:70px;bottom:70px')))
css=b.CSS+'.post{width:1080px;height:1350px;position:relative;overflow:hidden;page-break-after:always;padding:0}'
open('posts.html','w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css}</style></head><body style="margin:0">{"".join(h for n,h in posts)}</body></html>')
open('names.txt','w').write('\n'.join(n for n,h in posts))
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files'])
        pg=await br.new_page(viewport={'width':1080,'height':1350})
        await pg.goto('file:///home/claude/ideas/posts.html',wait_until='networkidle'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(1200)
        for i,s in enumerate(await pg.query_selector_all('.post')): await s.screenshot(path=f'/home/claude/ideas/idea-{i+1:02d}.png')
        await br.close()
asyncio.run(main())
print(len(posts))
