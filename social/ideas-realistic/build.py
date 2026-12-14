import asyncio, sys
sys.path.insert(0,'/home/claude/brand')
import build as b
from build import logo
S='file:///home/claude/site/'; FD='file:///home/claude/brand/film/'
INK,CR='#0D0B09','#EDE9E1'
G={'sand':('Aurore','#D6C6A8'),'lichen':('Brume','#A9A68A'),'terracotta':('Crépuscule','#BF6D47'),'umber':('Braise','#6A4A32'),'moss':('Sous-Bois','#3F4A33'),'peat':('Minuit','#2A211B')}
ORDER=['sand','lichen','terracotta','umber','moss','peat']
def P_(bg,inner,col=INK): return f'<section class="post" style="background:{bg};color:{col}">{inner}</section>'
def A(css,inner=''): return f'<div class="abs" style="{css}">{inner}</div>'
def t(txt,size,css='',w=300): return A(f"{css};font:{w} {size}px/1.08 'Inter Tight';letter-spacing:-.03em",txt)
def s(txt,size=26,css=''): return A(f"{css};font:400 {size}px/1.4 'Work Sans'",txt)
def im(src,css): return f'<img src="{src}" class="abs" style="{css}">'
ph=lambda k,f: f'{S}p-{k}-{f}.jpg'; cut=lambda k,f='hour': f'{S}k-{k}-{f}.webp'
FULL='left:0;top:0;width:1080px;height:1350px'
NIGHT,GOLD=f'{S}mk/night-1-nolight.jpg',f'{S}mk/gold-1.jpg'
F=lambda n: f'{FD}film-{n}.png'
mark=lambda c,sz=56,pos='right:56px;bottom:56px': A(pos,logo(c,sz))
p=[]; add=lambda n,h: p.append((n,h))
add('Product photo',P_(CR,im(ph('terracotta','watch'),FULL)))
add('Product photo, small logo',P_(CR,im(ph('moss','hour'),FULL)+mark(INK)))
add('Product photo, glaze name',P_(CR,im(ph('sand','watch'),FULL)+s('Aurore, 80 hours',26,'left:56px;bottom:56px')))
add('Night photograph',P_(INK,im(NIGHT,'left:0;top:337px;width:1080px')+mark(CR,56,'left:50%;bottom:110px;transform:translateX(-50%)'),CR))
add('Golden hour photograph',P_('#E6DCCB',im(GOLD,'left:0;top:337px;width:1080px')))
add('Photograph, one line',P_(INK,im(NIGHT,'left:0;top:250px;width:1080px')+t('No two alike',64,'left:56px;bottom:200px;color:#EDE9E1')))
add('Studio film still',P_(CR,im(F(50),'left:0;top:405px;width:1080px')))
add('Film still',P_(CR,im(F(48),'left:0;top:300px;width:1080px')))
add('Clay to candle',P_(CR,im(F(48),'left:0;top:135px;width:1080px')+im(F(53),'left:0;top:675px;width:1080px')))
add('Glazing, close up',P_(INK,im(F(51),'left:0;top:405px;width:1080px')+mark(CR),CR))
add('Three film stills',P_(CR,''.join(im(F(n),f'left:90px;top:{75+i*410}px;width:900px') for i,n in enumerate([49,51,52]))))
add('Launch cover',P_(CR,im(ph('umber','watch'),FULL)+t('Now available',72,'left:56px;top:70px')))
add('Shop the candles',P_(CR,im(ph('lichen','hour'),FULL)+A('left:50%;bottom:70px;transform:translateX(-50%);background:#0D0B09;color:#EDE9E1;border-radius:999px;padding:18px 36px;font:400 28px Work Sans;white-space:nowrap','Shop the candles')))
add('Piece on glaze colour',P_(G['terracotta'][1],im(cut('terracotta','watch'),'left:50%;top:170px;transform:translateX(-50%);height:960px')))
add('Piece on glaze colour, name',P_(G['moss'][1],im(cut('moss'),'left:50%;top:330px;transform:translateX(-50%);height:640px')+s('Sous-Bois',28,'left:56px;bottom:56px;color:#EDE9E1'),CR))
add('Glaze name, big',P_(G['peat'][1],t('Minuit',190,'left:50px;top:60px;color:#EDE9E1',200)+im(cut('peat','watch'),'left:50%;bottom:80px;transform:translateX(-50%);height:820px'),CR))
add('40 and 80 hours',P_('#F2EFEA',im(cut('umber'),'left:170px;bottom:250px;height:440px')+im(cut('umber','watch'),'left:560px;bottom:250px;height:780px')+s('40 hours',24,'left:250px;bottom:180px')+s('80 hours',24,'left:700px;bottom:180px')))
add('The collection',P_('#F2EFEA',''.join(im(cut(k),f'left:{60+(i%3)*330}px;top:{170+(i//3)*520}px;width:300px') for i,k in enumerate(ORDER))))
add('Four pieces grid',P_(CR,''.join(im(ph(k,f),f'left:{(i%2)*540}px;top:{(i//2)*675}px;width:540px') for i,(k,f) in enumerate([('sand','hour'),('lichen','watch'),('umber','watch'),('moss','hour')]))))
add('Two glazes side by side',P_(CR,im(ph('terracotta','hour'),'left:0;top:0;width:540px')+im(ph('peat','hour'),'left:540px;top:0;width:540px')+s('Crépuscule',24,'left:40px;top:720px')+s('Minuit',24,'left:580px;top:720px')+t('No two alike',72,'left:40px;bottom:80px')))
add('Bordered photograph',P_(CR,im(ph('peat','watch'),'left:90px;top:90px;width:900px;height:1125px')+s('Minuit, 80 hours',24,'left:90px;bottom:60px')))
add('Brand line on cream',P_(CR,t('A piece entirely its own,<br>and entirely yours.',72,'left:56px;top:520px')+mark(INK)))
add('Brand line on photograph',P_(CR,im(ph('sand','hour'),FULL)+t('Shaped and glazed<br>by hand.',68,'left:56px;top:70px')))
add('Logo post',P_(INK,A('left:50%;top:50%;transform:translate(-50%,-50%)',logo(CR,300)),CR))
add('Logo on glaze colour',P_(G['terracotta'][1],A('left:50%;top:50%;transform:translate(-50%,-50%)',logo(CR,300)),CR))
add('Glaze carousel cover',P_(G['lichen'][1],t('Six glazes',96,'left:56px;top:70px',250)+s('Swipe →',26,'right:56px;top:96px')+im(cut('lichen','watch'),'left:50%;bottom:60px;transform:translateX(-50%);height:900px')))
add('Glaze colour and meaning',P_(CR,im(ph('terracotta','hour'),'left:0;top:0;width:1080px;height:1350px')+A('left:56px;right:56px;bottom:56px;background:#EDE9E1;padding:34px 38px;border-radius:6px',"<div style=\"font:300 48px 'Inter Tight';letter-spacing:-.02em\">Crépuscule</div><div style=\"font:400 24px/1.4 'Work Sans';margin-top:10px;color:#4A433C\">Warm pink and terracotta, the colour of a low sun.</div>")))
add('Night, candles lit',P_(INK,im(NIGHT,'left:0;top:337px;width:1080px')+s('Candles lit, the only light in the room.',28,'left:56px;bottom:150px;color:#EDE9E1'),CR))
add('Finished piece, film',P_(INK,im(F(53),'left:0;top:405px;width:1080px')+mark(CR),CR))
add('Pouring',P_(CR,im(F(52),'left:0;top:405px;width:1080px')+s('Hand-poured',26,'left:56px;bottom:56px')))
css=b.CSS+'.post{width:1080px;height:1350px;position:relative;overflow:hidden;padding:0}'
open('posts.html','w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css}</style></head><body style="margin:0">{"".join(h for n,h in p)}</body></html>')
open('names.txt','w').write('\n'.join(n for n,h in p))
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as pw:
        br=await pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files'])
        pg=await br.new_page(viewport={'width':1080,'height':1350})
        await pg.goto('file:///home/claude/ideas2/posts.html',wait_until='networkidle'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(1200)
        for i,el in enumerate(await pg.query_selector_all('.post')): await el.screenshot(path=f'idea-{i+1:02d}.png')
        await br.close()
asyncio.run(main()); print(len(p))
