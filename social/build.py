import asyncio, sys
sys.path.insert(0,'/home/claude/brand')
import build as b
from build import logo, INK, CREAM, STONE, S, GL, pos
FD='file:///home/claude/brand/film/'
W,H=1080,1350
def post(bg, inner): return f'<section class="post" style="background:{bg}">{inner}</section>'
def inset(src, bg, w=880, cap=None, capcol=STONE):
    c = f'<p style="position:absolute;left:100px;bottom:96px;font:300 30px/1.3 \'Inter Tight\';letter-spacing:-.01em;color:{capcol};max-width:880px">{cap}</p>' if cap else ''
    return post(bg, f'<img src="{src}" style="position:absolute;left:{(W-w)//2}px;top:50%;transform:translateY(-50%);width:{w}px;height:auto">{c}')
posts = [
 post(INK, f'<div style="position:absolute;left:50%;top:50%;transform:translate(-50%,-50%)">{logo(CREAM,360)}</div>'),
 post('#F2EFEA', f'<img src="{S}p-moss-hour.jpg" style="width:1080px;height:1350px;display:block">'),
 post(CREAM, '<div style="position:absolute;left:100px;top:110px;font:250 128px/.95 \'Inter Tight\';letter-spacing:-.045em;color:#0D0B09">No two<br>alike</div>'
             '<p style="position:absolute;left:100px;bottom:110px;width:760px;font:400 28px/1.5 \'Work Sans\';color:#0D0B09">Every ceramic is shaped and glazed by hand, allowing colour, texture and form to take on a life of their own.</p>'),
 inset(f'{FD}film-51.png', CREAM, 880),
 inset(f'{S}mk/night-1-nolight.jpg', INK, 1080),
 post('#F2EFEA', f'<img src="{S}p-peat-watch.jpg" style="width:1080px;height:1350px;display:block">'),
 post(CREAM, '<div style="position:absolute;left:100px;right:100px;top:150px;display:grid;grid-template-columns:repeat(3,1fr);gap:56px 24px">'
     + ''.join(f'<div style="text-align:center"><img src="{S}k-{k}-hour.webp" style="height:300px;max-width:100%;object-fit:contain"><div style="margin-top:20px;font:300 28px/1 \'Inter Tight\';color:#0D0B09">{n}</div></div>' for n,m,k,s in b.GLAZES) + '</div>'),
 inset(f'{S}mk/gold-1.jpg', CREAM, 880),
 post(INK, f'<div style="position:absolute;left:50%;top:50%;transform:translate(-50%,-50%)">{logo(None,360,(pos[2][0],pos[2][1],GL[2][1]),"sg")}</div>'),
]
CSS = b.CSS + f'.post{{width:{W}px;height:{H}px;position:relative;overflow:hidden;page-break-after:always}}'
html = f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body style="margin:0">{"".join(posts)}</body></html>'
open('/home/claude/social/posts.html','w').write(html)
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files'])
        pg = await br.new_page(viewport={'width':W,'height':H}, device_scale_factor=1)
        await pg.goto('file:///home/claude/social/posts.html', wait_until='networkidle'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(800)
        for i, s in enumerate(await pg.query_selector_all('.post')):
            await s.screenshot(path=f'/home/claude/social/SORA-social-post-{i+1:02d}.png')
        await br.close()
asyncio.run(main())
