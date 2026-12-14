import sys, asyncio
sys.path.insert(0,'/home/claude/brand')
import build as b
from build import logo
from PIL import Image
def shade(hexc,f):
    c=[int(hexc[i:i+2],16) for i in (1,3,5)]; return '#%02X%02X%02X'%tuple(max(0,min(255,int(v*f))) for v in c)
def render(col,out,ry=22,rx=-7):
    W,H,D,LID=200,375,200,80
    noise="url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='200' height='200'%3E%3Cfilter id='n'%3E%3CfeTurbulence baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 .5 0 0 0 0 .5 0 0 0 0 .5 0 0 0 .55 0'/%3E%3C/filter%3E%3Crect width='200' height='200' filter='url(%23n)'/%3E%3C/svg%3E\")"
    def face(w,h,c,tf,inner='',grad=''):
        return f"<div style='position:absolute;left:50%;top:50%;width:{w}px;height:{h}px;margin:{-h/2}px 0 0 {-w/2}px;background:{grad or c};transform:{tf};overflow:hidden'><div style='position:absolute;inset:0;background:{noise};mix-blend-mode:overlay;opacity:.35'></div>{inner}</div>"
    front,side,top=col,shade(col,.80),shade(col,1.07)
    seam=lambda c: f"<div style='position:absolute;left:0;right:0;top:{LID}px;height:2px;background:{shade(c,.55)}'></div><div style='position:absolute;left:0;right:0;top:{LID+2}px;height:3px;background:{shade(c,.9)}'></div>"
    emb=f"<div style='position:absolute;left:50%;top:{LID+(H-LID)/2}px;transform:translate(-50%,-50%);filter:drop-shadow(1.2px 1.2px 0 rgba(255,255,255,.22)) drop-shadow(-1.2px -1.2px 0 rgba(0,0,0,.28))'>{logo(shade(front,.98),78)}</div>"
    g=lambda c: f"linear-gradient(180deg,{shade(c,1.04)},{shade(c,.96)})"
    cube=face(W,H,front,f'translateZ({D/2}px)',seam(front)+emb,g(front))+face(D,H,side,f'rotateY(-90deg) translateZ({W/2}px)',seam(side),g(side))+face(D,H,side,f'rotateY(90deg) translateZ({W/2}px)',seam(side))+face(W,D,top,f'rotateX(90deg) translateZ({H/2}px)',f"<div style='position:absolute;left:50%;top:50%;transform:translate(-50%,-50%) rotate(180deg);filter:drop-shadow(1px 1px 0 rgba(255,255,255,.2)) drop-shadow(-1px -1px 0 rgba(0,0,0,.25))'>{logo(shade(top,.98),46)}</div>")
    html=f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{b.CSS}</style></head><body style='margin:0;background:transparent'><div id='s' style='width:600px;height:700px;position:relative;perspective:2200px'><div style='position:absolute;inset:0;transform-style:preserve-3d;transform:rotateX({rx}deg) rotateY({ry}deg)'>{cube}</div></div></body></html>"
    open('box.html','w').write(html)
    from playwright.async_api import async_playwright
    async def main():
        async with async_playwright() as pw:
            br=await pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files'])
            pg=await br.new_page(viewport={'width':600,'height':700},device_scale_factor=1)
            await pg.goto('file:///home/claude/tallbox/box.html',wait_until='networkidle'); await pg.wait_for_timeout(500)
            await pg.screenshot(path=out,omit_background=True); await br.close()
    asyncio.run(main())
    im=Image.open(out); im.crop(im.getbbox()).save(out)
if __name__=='__main__': render(sys.argv[1],sys.argv[2],float(sys.argv[3]) if len(sys.argv)>3 else 32)
