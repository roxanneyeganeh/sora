import sys, asyncio, json
sys.path.insert(0,'/home/claude/brand')
import build as b
from build import logo
S='file:///home/claude/site/'
def shade(h,f):
    c=[int(h[i:i+2],16) for i in (1,3,5)]; return '#%02X%02X%02X'%tuple(max(0,min(255,int(v*f))) for v in c)
NOISE="url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='300'%3E%3Cfilter id='n'%3E%3CfeTurbulence baseFrequency='.9' numOctaves='3' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 .5 0 0 0 0 .5 0 0 0 0 .5 0 0 0 .6 0'/%3E%3C/filter%3E%3Crect width='300' height='300' filter='url(%23n)'/%3E%3C/svg%3E\")"
W=D=300; LID=112
def face(w,h,c,tf,inner='',light=1.0):
    g=f"linear-gradient(180deg,{shade(c,1.05*light)},{shade(c,.95*light)})"
    return f"<div style='position:absolute;left:0;top:0;width:{w}px;height:{h}px;margin:{-h/2}px 0 0 {-w/2}px;background:{g};transform:{tf};backface-visibility:hidden;overflow:hidden'><div style='position:absolute;inset:0;background:{NOISE};mix-blend-mode:overlay;opacity:.32'></div>{inner}</div>"
def side_inner(c,H,light):
    fc=shade(c,light)
    seam=f"<div style='position:absolute;left:0;right:0;top:{LID}px;height:2px;background:{shade(c,.55*light)}'></div><div style='position:absolute;left:0;right:0;top:{LID+2}px;height:3px;background:{shade(c,.92*light)}'></div>"
    emb=f"<div style='position:absolute;left:50%;top:{LID+(H-LID)/2}px;transform:translate(-50%,-50%);filter:drop-shadow(1.2px 1.2px 0 rgba(255,255,255,.22)) drop-shadow(-1.2px -1.2px 0 rgba(0,0,0,.26))'>{logo(shade(fc,.985),92)}</div>"
    return seam+emb
def box(c,H,x,z,i,base=0):
    # x,z: floor position of the box centre; the box stands on y=0 (floor), y goes up
    fr=face(W,H,c,f'translate3d({x}px,{-H/2-base}px,{z+D/2}px)',side_inner(c,H,1.0),1.0)
    bk=face(W,H,c,f'translate3d({x}px,{-H/2-base}px,{z-D/2}px) rotateY(180deg)',side_inner(c,H,.85),.85)
    lf=face(D,H,c,f'translate3d({x-W/2}px,{-H/2-base}px,{z}px) rotateY(-90deg)',side_inner(c,H,1.0),1.0)
    rt=face(D,H,c,f'translate3d({x+W/2}px,{-H/2-base}px,{z}px) rotateY(90deg)',side_inner(c,H,.8),.8)
    tp=face(W,D,c,f'translate3d({x}px,{-H-base}px,{z}px) rotateX(90deg)',"",1.08)
    mark=f"<div id='top{i}' style='position:absolute;left:0;top:0;width:2px;height:2px;transform:translate3d({x}px,{-H-base}px,{z}px)'></div>"
    return fr+bk+lf+rt+tp+mark
def cand(k,f,x,y,z,h,cam):
    sh=f"<div style='position:absolute;left:0;top:0;width:{h*.95:.0f}px;height:{h*.95:.0f}px;margin:{-h*.475:.0f}px 0 0 {-h*.475:.0f}px;border-radius:50%;background:radial-gradient(rgba(25,16,8,.5),rgba(25,16,8,.15) 45%,transparent 68%);transform:translate3d({x}px,{y-1}px,{z}px) rotateX(90deg)'></div>"
    img=f"<img src='file:///home/claude/packshot/cut/k-{k}-{f}.png' style='position:absolute;left:0;top:0;height:{h}px;transform:translate3d({x}px,{y}px,{z}px) rotateY({-cam[1]}deg) rotateX({-cam[0]}deg) translate(-50%,-97%);filter:drop-shadow(0 6px 8px rgba(0,0,0,.15))'>"
    return sh+img
def floorpt(x,z,i): return f"<div id='fl{i}' style='position:absolute;left:0;top:0;width:2px;height:2px;transform:translate3d({x}px,0px,{z}px)'></div>"
G={'sand':'#D6C6A8','lichen':'#A9A68A','terracotta':'#BF6D47','umber':'#6A4A32','moss':'#3F4A33','peat':'#2A211B'}
def render(spec,out,cam=(-14,-30),bg='#E7E1D6',zoomz=0,shift=(0,0)):
    boxes,cands=spec
    scene=''.join(box(G[bx[0]],bx[1],bx[2],bx[3],i,bx[4] if len(bx)>4 else 0) for i,bx in enumerate(boxes))+''.join(cand(k,f,x,(-(boxes[on][1]+(boxes[on][4] if len(boxes[on])>4 else 0)) if on is not None else 0),z,h,cam) for (k,f,x,z,h,on) in cands)
    html=f"""<!DOCTYPE html><html><head><meta charset='utf-8'><style>{b.CSS}html,body{{margin:0}}#s{{width:1080px;height:1350px;position:relative;overflow:hidden;background:radial-gradient(ellipse 120% 80% at 50% 30%,{shade(bg,1.04)},{shade(bg,.9)});perspective:2600px;perspective-origin:50% 40%}}
#w{{position:absolute;left:{540+shift[0]}px;top:{900+shift[1]}px;transform-style:preserve-3d;transform:translateZ({zoomz}px) rotateX({cam[0]}deg) rotateY({cam[1]}deg)}}#w div{{transform-style:preserve-3d}}</style></head><body><div id='s'>
<div id='floor' style='position:absolute;left:0;right:0;top:0;bottom:0'></div><div id='w'>{scene}</div></div>
<script>/*
const C={json.dumps(cands)};
const S={json.dumps(S)};
const out=document.getElementById('c'); const s=document.getElementById('s').getBoundingClientRect();
let html='';
C.forEach((c,i)=>{{const[k,f,x,z,h,on]=c; const id=on===null?'fl'+i:'top'+on; const r=document.getElementById(id).getBoundingClientRect();
 const cx=r.left-s.left, cy=r.top-s.top;
 html+=`<div style="position:absolute;left:${{cx}}px;top:${{cy}}px;width:${{h*0.9}}px;height:${{h*0.14}}px;transform:translate(-50%,-50%);border-radius:50%;background:radial-gradient(rgba(30,20,10,.45),transparent 70%);filter:blur(4px)"></div>`;
 html+=`<img src="${{S}}k-${{k}}-${{f}}.webp" style="position:absolute;left:${{cx}}px;top:${{cy}}px;height:${{h}}px;transform:translate(-50%,-96%);z-index:${{on===null?20:10}};filter:drop-shadow(0 8px 10px rgba(0,0,0,.18))">`}});
out.innerHTML=html;
*/</script></body></html>"""
    open('scene.html','w').write(html)
    from playwright.async_api import async_playwright
    async def main():
        async with async_playwright() as pw:
            br=await pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files'])
            pg=await br.new_page(viewport={'width':1080,'height':1350},device_scale_factor=3)
            await pg.goto('file:///home/claude/packshot/scene.html',wait_until='networkidle'); await pg.wait_for_timeout(1200)
            await pg.screenshot(path=out); await br.close()
    asyncio.run(main())
if __name__=='__main__':
    import sys
    SH,TL=330,570
    boxes=[]; cands=[]
    def B(k,H,x,z,base=0): boxes.append((k,H,x,z,base)); return len(boxes)-1
    def C(k,f,x,z,on): cands.append((k,f,x,z,400 if f=='watch' else 215,on))
    # back: tall boxes with a short box stacked on top, candle on top
    for i,(k1,k2,c) in enumerate([('moss','sand','umber'),('terracotta','peat','lichen'),('sand','umber','moss'),('peat','lichen','terracotta'),('umber','moss','sand')]):
        x=-620+i*310; B(k1,TL,x,-660); j=B(k2,SH,x,-660,TL); C(c,'hour',x,-660,j)
    # middle: tall boxes, candle on top
    for i,(k,c,f) in enumerate([('lichen','peat','watch'),('umber','sand','hour'),('moss','terracotta','watch'),('sand','moss','hour'),('terracotta','umber','watch'),('peat','lichen','hour')]):
        x=-775+i*310; j=B(k,TL,x,-330); C(c,f,x,-330,j)
    # front: short boxes, candle on top
    for i,(k,c,f) in enumerate([('terracotta','sand','hour'),('peat','lichen','watch'),('sand','terracotta','hour'),('moss','peat','watch'),('lichen','umber','hour')]):
        x=-620+i*310; j=B(k,SH,x,0); C(c,f,x,0,j)
    render((boxes,cands),sys.argv[3] if len(sys.argv)>3 else 'test.png',cam=(-10,-14),zoomz=float(sys.argv[1]),shift=(0,int(sys.argv[2])))
