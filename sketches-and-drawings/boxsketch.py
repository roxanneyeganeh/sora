import asyncio, math, random
random.seed(7)
F='file:///tmp/fonts/node_modules/'
BG='#F6F2EA'; PEN='#2E2924'; TXT='#3A342C'; MUTE='#6B6359'
CSS=f"""@font-face{{font-family:'Caveat';src:url({F}@fontsource/caveat/files/caveat-latin-400-normal.woff2)}}
body{{margin:0}}"""
O=[]
def stroke(pts,w=1.1,op=.85,jit=.9,passes=2):
    for p in range(passes):
        j=jit*(1 if p==0 else 1.6)
        q=[(x+random.uniform(-j,j),y+random.uniform(-j,j)) for x,y in pts]
        # slight overshoot at ends
        if len(q)>=2:
            (x0,y0),(x1,y1)=q[0],q[1];dx,dy=x0-x1,y0-y1;L=math.hypot(dx,dy) or 1;e=random.uniform(1,4)
            q[0]=(x0+dx/L*e,y0+dy/L*e)
            (x0,y0),(x1,y1)=q[-1],q[-2];dx,dy=x0-x1,y0-y1;L=math.hypot(dx,dy) or 1;e=random.uniform(1,4)
            q[-1]=(x0+dx/L*e,y0+dy/L*e)
        d='M'+' L'.join(f'{x:.1f},{y:.1f}' for x,y in q)
        O.append(f'<path d="{d}" fill="none" stroke="{PEN}" stroke-width="{w*(1 if p==0 else .55):.2f}" stroke-linecap="round" stroke-linejoin="round" opacity="{op*(1 if p==0 else .45):.2f}"/>')
def seg(a,b,**k):
    n=max(2,int(math.hypot(b[0]-a[0],b[1]-a[1])/40))
    stroke([(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n) for i in range(n+1)],**k)
def text(x,y,t,size=23,anc='start',c=TXT):
    for i,line in enumerate(t.split('\n')):
        O.append(f'<text x="{x}" y="{y+i*size*1.1:.1f}" font-family="Caveat" font-size="{size}" text-anchor="{anc}" fill="{c}">{line}</text>')
def arrow(pts):
    stroke(pts,w=.8,op=.7,jit=.5,passes=1)
    (x1,y1),(x0,y0)=pts[-2],pts[-1];a=math.atan2(y0-y1,x0-x1)
    for s in (2.6,-2.6):
        stroke([(x0,y0),(x0-9*math.cos(a+s*.2),y0-9*math.sin(a+s*.2))],w=.8,op=.7,jit=.3,passes=1)

A=math.radians(27);C,SN=math.cos(A),math.sin(A)
class Proj:
    def __init__(s,ox,oy,k): s.ox,s.oy,s.k=ox,oy,k
    def p(s,x,y,z): return (s.ox+(x-y)*C*s.k, s.oy+(x+y)*SN*s.k - z*s.k)
LOGO_PATHS=('<path d="M77 20 C70 8 57 5 43 5 C24 5 9 15 9 32 C9 49 24 55 43 59 C64 63 77 71 77 89 C77 106 62 115 42 115 C26 115 12 108 6 94"/><circle cx="162" cy="60" r="56"/>'
 '<g transform="translate(0,150)"><path d="M5 5 V120"/><path d="M5 5 H42 A27.5 27.5 0 0 1 42 60 H5"/><path d="M36 60 L73 120"/>'
 '<path d="M131 120 L162 5 L193 120"/><path d="M142 81 H182"/></g>')
def face_logo(P,origin,eu,ev,width_mm,op=.55):
    # origin = logo centre in world; eu, ev = world unit vectors for logo x (right) and y (down)
    sc=width_mm/232
    o=P.p(*origin); ux=P.p(*[origin[i]+eu[i] for i in range(3)]); vy=P.p(*[origin[i]+ev[i] for i in range(3)])
    a,b=(ux[0]-o[0])*sc,(ux[1]-o[1])*sc; c,d=(vy[0]-o[0])*sc,(vy[1]-o[1])*sc
    e,f=o[0]-a*112-c*135,o[1]-b*112-d*135
    O.append(f'<g transform="matrix({a:.4f},{b:.4f},{c:.4f},{d:.4f},{e:.2f},{f:.2f})" fill="none" stroke="{PEN}" stroke-width="7" stroke-linecap="round" opacity="{op}">{LOGO_PATHS}</g>')
def hatch_right(P,x,y0,y1,z0,z1,step=7):
    # short hatch strokes on right face (x const)
    z=z0+4
    while z<z1-4:
        a=P.p(x,y0+6,z+random.uniform(-1,1));b=P.p(x,y0+6+ (y1-y0)*random.uniform(.25,.45),z+3)
        stroke([a,b],w=.6,op=.35,jit=.4,passes=1); z+=step
def box(P,W,H,lid=30,logos=True,hatch=True,z0=0):
    p=P.p;T=z0+H
    # visible edges
    for a,b in [((W,0,z0),(W,0,T)),((W,W,z0),(W,W,T)),((0,W,z0),(0,W,T)),
                ((W,0,z0),(W,W,z0)),((W,W,z0),(0,W,z0)),
                ((W,0,T),(W,W,T)),((W,W,T),(0,W,T)),((0,W,T),(0,0,T)),((0,0,T),(W,0,T))]:
        seg(p(*a),p(*b),w=1.25)
    if lid:
        L=T-lid
        seg(p(W,0,L),p(W,W,L),w=.9,op=.75);seg(p(W,W,L),p(0,W,L),w=.9,op=.75)
    if hatch: hatch_right(P,W,0,W,z0,T)
    if logos:
        bm=z0+(H-lid)/2
        face_logo(P,(W/2,W,bm),(1,0,0),(0,0,-1),40)           # left face (y=W)
        face_logo(P,(W,W/2,bm),(0,-1,0),(0,0,-1),40)          # right face (x=W)
        face_logo(P,(W/2,W/2,T),(1,0,0),(0,1,0),22,op=.45)     # lid top

def build():
    O.clear()
    O.append(f'<text x="64" y="96" font-family="Caveat" font-size="44" fill="{PEN}">Box studies — 40 hours &amp; 80 hours</text>')
    O.append(f'<text x="66" y="132" font-family="Caveat" font-size="23" fill="{MUTE}">SORA · sketchbook · Dec 2026</text>')
    W=96
    # 80 hours box, closed
    P1=Proj(330,500,1.7); box(P1,W,186)
    text(64,720,'SORA on every side,\nnot just the front')
    a=P1.p(W*.35,W,60);arrow([(150,705),(a[0]-8,a[1]+10)])
    text(500,236,'lid 30 deep,\nsits flush on the base')
    a=P1.p(W,W*.45,186-30);arrow([(510,272),(a[0]+6,a[1]-4)])
    # 40 hours box, closed
    P2=Proj(720,540,1.7); box(P2,W,110)
    text(640,880,'same 96 footprint,\none lid fits both',anc='start')
    a=P2.p(W,W,0);arrow([(700,850),(a[0]-6,a[1]+8)])
    # exploded 80 hours
    P3=Proj(1190,575,1.45)
    p=P3.p;bt=156
    box(P3,W,bt,lid=0,logos=False)
    face_logo(P3,(W/2,W,bt/2),(1,0,0),(0,0,-1),40);face_logo(P3,(W,W/2,bt/2),(0,-1,0),(0,0,-1),40)
    # neck rising 20
    n0,n1=1.8,W-1.8;nt=bt+20
    for a_,b_ in [((n1,n0,bt),(n1,n0,nt)),((n1,n1,bt),(n1,n1,nt)),((n0,n1,bt),(n0,n1,nt)),
                  ((n1,n0,nt),(n1,n1,nt)),((n1,n1,nt),(n0,n1,nt)),((n0,n1,nt),(n0,n0,nt)),((n0,n0,nt),(n1,n0,nt))]:
        seg(p(*a_),p(*b_),w=.9,op=.8)
    i0,i1=n0+2.5,n1-2.5
    for a_,b_ in [((i1,i0,nt),(i1,i1,nt)),((i1,i1,nt),(i0,i1,nt)),((i0,i1,nt),(i0,i0,nt)),((i0,i0,nt),(i1,i0,nt))]:
        seg(p(*a_),p(*b_),w=.6,op=.55)
    # lid floating
    lz=bt+75
    box(P3,W,30,lid=0,logos=False,hatch=False,z0=lz)
    face_logo(P3,(W/2,W/2,lz+30),(1,0,0),(0,1,0),22,op=.45)
    c1=P3.p(W/2,W/2,lz-6);c2=P3.p(W/2,W/2,nt+14);arrow([c1,c2])
    text(1395,260,'lid lifts off,\nneck keeps it true')
    a=P3.p(W,W*.2,lz+12);arrow([(1400,300),(a[0]+10,a[1])])
    text(1400,560,'neck rises 20\nabove the base')
    a=P3.p(n1,n0+30,nt-8);arrow([(1395,560),(a[0]+8,a[1]+2)])
    # small plan: four sides
    cx,cy,s=1250,860,60
    seg((cx-s,cy-s),(cx+s,cy-s));seg((cx+s,cy-s),(cx+s,cy+s));seg((cx+s,cy+s),(cx-s,cy+s));seg((cx-s,cy+s),(cx-s,cy-s))
    for ang in (0,90,180,270):
        r=math.radians(ang);x=cx+math.sin(r)*(s+26);y=cy-math.cos(r)*(s+26)
        O.append(f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang}) scale(.13) translate(-112,-135)" fill="none" stroke="{PEN}" stroke-width="9" stroke-linecap="round" opacity=".6">{LOGO_PATHS}</g>')
    O.append(f'<g transform="translate({cx},{cy}) scale(.075) translate(-112,-135)" fill="none" stroke="{PEN}" stroke-width="12" stroke-linecap="round" opacity=".45">{LOGO_PATHS}</g>')
    text(1360,850,'plan: one on each wall,\nsmall one on the lid')
    text(1060,1010,'paper wrap matched to the glaze, blind emboss only',size=21,c=MUTE)
    return ''.join(O)

def page():
    svg=build()
    return (f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div style="width:1600px;height:1100px;position:relative;overflow:hidden;background:{BG}">'
            f'<svg width="1600" height="1100" viewBox="0 0 1600 1100" style="position:absolute;left:0;top:0">{svg}</svg></div></body></html>')

async def main():
    from playwright.async_api import async_playwright
    open('/home/claude/pack/box-sketch.html','w').write(page())
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1600,'height':1100},device_scale_factor=2.4)
        await pg.goto('file:///home/claude/pack/box-sketch.html');await pg.evaluate('document.fonts.ready');await pg.wait_for_timeout(300)
        await pg.screenshot(path='/home/claude/pack/SORA-sketches-boxes.png')
        await b.close()
asyncio.run(main())
