import asyncio, math, random
F='file:///tmp/fonts/node_modules/'
BG='#F3EFE6'; G='#38342F'; TXT='#3A3530'
FONT='Hand'
CSS=f"""@font-face{{font-family:'Hand';src:url({F}@fontsource/nanum-pen-script/files/nanum-pen-script-latin-400-normal.woff2)}}
body{{margin:0}}"""
O=[]
R=random.Random(3)
def noise1(n):
    ph=[R.uniform(0,6.28) for _ in range(3)];fr=[R.uniform(.6,1.4),R.uniform(1.8,3.2),R.uniform(4,7)];am=[1,.45,.18]
    return lambda t:sum(a*math.sin(f*t*6.28+p) for a,f,p in zip(am,fr,ph))
def _path(pts,w,op,col=G):
    d='M'+' L'.join(f'{x:.1f},{y:.1f}' for x,y in pts)
    O.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w:.2f}" stroke-linecap="round" stroke-linejoin="round" opacity="{op:.2f}"/>')
def polyline(pts,w=1.15,op=.82,amp=1.1,passes=2,over=True,col=G):
    # resample
    q=[]
    for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
        L=math.hypot(x1-x0,y1-y0);n=max(1,int(L/5))
        for i in range(n): q.append((x0+(x1-x0)*i/n,y0+(y1-y0)*i/n))
    q.append(pts[-1])
    if len(q)<2: return
    ruled=len(pts)==2
    amp=amp*(0.06 if ruled else 0.4)
    for p in range(passes):
        nz=noise1(0);a=amp*(1 if p==0 else 1.5);N=len(q)
        out=[]
        for i,(x,y) in enumerate(q):
            j=min(max(i,1),N-1);(xa,ya),(xb,yb)=q[j-1],q[j];dx,dy=xb-xa,yb-ya;L=math.hypot(dx,dy) or 1
            nx,ny=-dy/L,dx/L;o=nz(i/N)*a
            out.append((x+nx*o,y+ny*o))
        if over:
            for idx,nb in ((0,1),(-1,-2)):
                (x0,y0),(x1,y1)=out[idx],out[nb];dx,dy=x0-x1,y0-y1;L=math.hypot(dx,dy) or 1;e=R.uniform(1,3.5)
                if p==1: e=R.uniform(-1.5,2)
                out[idx]=(x0+dx/L*e,y0+dy/L*e)
        # pressure: split into 3 chunks with varying weight
        k=len(out);cut=[0,int(k*R.uniform(.25,.4)),int(k*R.uniform(.6,.8)),k]
        for s in range(3):
            seg=out[max(cut[s]-1,0):cut[s+1]]
            if len(seg)>1: _path(seg,w*(1 if p==0 else .6)*R.uniform(.8,1.15),op*(1 if p==0 else .4)*R.uniform(.8,1.05),col)
def line(a,b,**k): polyline([a,b],**k)
def faint(a,b,op=.22): polyline([a,b],w=.6,op=op,amp=.5,passes=1)
def hw(x,y,ln,size,c,rot,anc='start',op=.9):
    # per-letter tilt, baseline drift, spacing and pressure
    import html as _h
    chars=list(_h.unescape(ln));n=len(chars)
    drift=noise1(0)
    rots=' '.join(f'{R.gauss(0,3.2)+drift(i/max(n,1))*1.5:.1f}' for i in range(n))
    dys=[];prev=0
    for i in range(n):
        tgt=drift(i/max(n,1))*size*.035+R.gauss(0,size*.022);dys.append(f'{tgt-prev:.2f}');prev=tgt
    dxs=' '.join(f'{R.gauss(0,size*.025):.2f}' if i else '0' for i in range(n))
    spans=''.join(f'<tspan font-size="{size*R.uniform(.93,1.07):.1f}" opacity="{R.uniform(.72,1):.2f}">{_h.escape(ch)}</tspan>' if ch!=' ' else ' ' for ch in chars)
    O.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{FONT}" font-size="{size}" text-anchor="{anc}" fill="{c}" opacity="{op}" filter="url(#ink)" '
             f'rotate="{rots}" dy="{' '.join(dys)}" dx="{dxs}" transform="rotate({rot:.2f} {x:.1f} {y:.1f})">{spans}</text>')
def text(x,y,t,size=30,anc='start',c=TXT,rot=None):
    rot=R.uniform(-2.2,1.2) if rot is None else rot
    for i,ln in enumerate(t.split('\n')):
        yy=y+i*size*.92+R.uniform(-1.5,1.5);xx=x+R.uniform(-3,4)*(i>0)
        hw(xx,yy,ln,size,c,rot+R.uniform(-.9,.9),anc)
def arrow(pts):
    polyline(pts,w=.85,op=.7,amp=.6,passes=1)
    (x1,y1),(x0,y0)=pts[-2],pts[-1];a=math.atan2(y0-y1,x0-x1)
    for s in (1,-1):
        polyline([(x0-11*math.cos(a+s*.42),y0-11*math.sin(a+s*.42)),(x0,y0)],w=.85,op=.7,amp=.3,passes=1,over=False)
def curve(a,b,bend):
    mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2;dx,dy=b[0]-a[0],b[1]-a[1];L=math.hypot(dx,dy) or 1
    c=(mx-dy/L*bend,my+dx/L*bend)
    return [((1-t)**2*a[0]+2*(1-t)*t*c[0]+t*t*b[0],(1-t)**2*a[1]+2*(1-t)*t*c[1]+t*t*b[1]) for t in [i/12 for i in range(13)]]
def hatch(pts_fn,n,w=.6,op=.32):
    for i in range(n):
        a,b=pts_fn(i)
        polyline([a,b],w=w,op=op*R.uniform(.7,1.2),amp=.35,passes=1)
LOGO=('<path d="M77 20 C70 8 57 5 43 5 C24 5 9 15 9 32 C9 49 24 55 43 59 C64 63 77 71 77 89 C77 106 62 115 42 115 C26 115 12 108 6 94"/><circle cx="162" cy="60" r="56"/>'
 '<g transform="translate(0,150)"><path d="M5 5 V120"/><path d="M5 5 H42 A27.5 27.5 0 0 1 42 60 H5"/><path d="M36 60 L73 120"/>'
 '<path d="M131 120 L162 5 L193 120"/><path d="M142 81 H182"/></g>')
def logo_affine(a,b,c,d,e,f,op=.6,sw=7):
    O.append(f'<g transform="matrix({a:.4f},{b:.4f},{c:.4f},{d:.4f},{e:.2f},{f:.2f})" fill="none" stroke="{G}" stroke-width="{sw}" stroke-linecap="round" opacity="{op}">{LOGO}</g>')

def TITLE(title,sub):
    global O
    keep=O;O=[]
    hw(64,98,title,58,G,-1.2);hw(68,138,sub,30,'#6E665C',-.8)
    r=''.join(O);O=keep;return r
def sheet(svg_inner,title,sub):
    return (f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
      f'<div style="width:1600px;height:1100px;position:relative;overflow:hidden;background:{BG}">'
      f'<svg width="1600" height="1100" viewBox="0 0 1600 1100" style="position:absolute;left:0;top:0">'
      '<defs>'
      '<filter id="wob" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".018" numOctaves="2" seed="4" result="n"/>'
      '<feDisplacementMap in="SourceGraphic" in2="n" scale="0.5" xChannelSelector="R" yChannelSelector="G" result="d"/>'
      '<feTurbulence type="fractalNoise" baseFrequency="1.4" numOctaves="1" seed="9" result="g"/>'
      '<feColorMatrix in="g" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -1.6 1.45" result="ga"/>'
      '<feComposite in="d" in2="ga" operator="in"/></filter>'
      '<filter id="ink" x="-5%" y="-20%" width="110%" height="140%"><feTurbulence type="fractalNoise" baseFrequency=".09" numOctaves="2" seed="11" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="1.8" xChannelSelector="R" yChannelSelector="G"/></filter>'
      '<filter id="paper"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="3" seed="2"/>'
      '<feColorMatrix values="0 0 0 0 .22  0 0 0 0 .2  0 0 0 0 .17  0 0 0 .09 0"/></filter>'
      '<radialGradient id="vig" cx=".5" cy=".5" r=".75"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#3a2c1a" stop-opacity=".09"/></radialGradient>'
      '</defs>'
      f'<rect width="1600" height="1100" filter="url(#paper)"/><rect width="1600" height="1100" fill="url(#vig)"/>'
      f'<g filter="url(#wob)">{svg_inner}'
      +TITLE(title,sub)+
      '</g></svg></div></body></html>')

# ---------------- boxes ----------------
A=math.radians(27);C_,S_=math.cos(A),math.sin(A)
class Proj:
    def __init__(s,ox,oy,k): s.ox,s.oy,s.k=ox,oy,k
    def p(s,x,y,z): return (s.ox+(x-y)*C_*s.k, s.oy+(x+y)*S_*s.k - z*s.k)
def face_logo(P,origin,eu,ev,wmm,op=.55):
    sc=wmm/232;o=P.p(*origin);ux=P.p(*[origin[i]+eu[i] for i in range(3)]);vy=P.p(*[origin[i]+ev[i] for i in range(3)])
    a,b=(ux[0]-o[0])*sc,(ux[1]-o[1])*sc;c,d=(vy[0]-o[0])*sc,(vy[1]-o[1])*sc
    logo_affine(a,b,c,d,o[0]-a*112-c*135,o[1]-b*112-d*135,op)
def box(P,W,H,lid=30,logos=True,z0=0,construct=True):
    p=P.p;T=z0+H
    if construct:
        faint(p(W,0,z0-14),p(W,0,T+16));faint(p(0,W,z0-14),p(0,W,T+16))
        faint(p(-14,0,T),p(W+18,0,T));faint(p(W,W+18,z0),p(W,-16,z0))
    edges=[((W,0,z0),(W,0,T)),((W,W,z0),(W,W,T)),((0,W,z0),(0,W,T)),((W,0,z0),(W,W,z0)),((W,W,z0),(0,W,z0)),
           ((W,0,T),(W,W,T)),((W,W,T),(0,W,T)),((0,W,T),(0,0,T)),((0,0,T),(W,0,T))]
    for a,b in edges: line(p(*a),p(*b),w=1.3)
    if lid:
        L=T-lid;line(p(W,0,L),p(W,W,L),w=1,op=.7);line(p(W,W,L),p(0,W,L),w=1,op=.7)
    # shade right face
    n=int(H/4.2)
    hatch(lambda i:(p(W,4+R.uniform(0,3),z0+4+i*(H-8)/n),p(W,4+R.uniform(18,34),z0+4+i*(H-8)/n+6)),n)
    hatch(lambda i:(p(W,W-4-R.uniform(0,3),z0+4+i*(H-8)/n),p(W,W-4-R.uniform(14,26),z0+4+i*(H-8)/n+4)),n,op=.22)
    if logos:
        bm=z0+(H-lid)/2
        face_logo(P,(W/2,W,bm),(1,0,0),(0,0,-1),40);face_logo(P,(W,W/2,bm),(0,-1,0),(0,0,-1),40)
        face_logo(P,(W/2,W/2,T),(1,0,0),(0,1,0),22,op=.42)
def boxes_sheet():
    O.clear();W=96
    P1=Proj(330,520,1.72);box(P1,W,186)
    text(64,730,'SORA on every side,\nnot just the front')
    a=P1.p(W*.35,W,60);arrow(curve((150,712),(a[0]-8,a[1]+12),-22))
    text(512,232,'lid 30 deep,\nsits flush')
    a=P1.p(W,W*.45,186-30);arrow(curve((520,262),(a[0]+6,a[1]-6),18))
    P2=Proj(730,560,1.72);box(P2,W,110)
    text(650,880,'same 96 footprint,\none lid fits both')
    a=P2.p(W,W,0);arrow(curve((710,846),(a[0]-4,a[1]+10),14))
    # exploded
    P3=Proj(1190,600,1.45);p=P3.p;bt=156
    box(P3,W,bt,lid=0,logos=False)
    face_logo(P3,(W/2,W,bt/2),(1,0,0),(0,0,-1),40);face_logo(P3,(W,W/2,bt/2),(0,-1,0),(0,0,-1),40)
    n0,n1=2,W-2;nt=bt+20
    for a_,b_ in [((n1,n0,bt),(n1,n0,nt)),((n1,n1,bt),(n1,n1,nt)),((n0,n1,bt),(n0,n1,nt)),((n1,n0,nt),(n1,n1,nt)),((n1,n1,nt),(n0,n1,nt)),((n0,n1,nt),(n0,n0,nt)),((n0,n0,nt),(n1,n0,nt))]:
        line(p(*a_),p(*b_),w=.95,op=.75)
    lz=bt+78;box(P3,W,30,lid=0,logos=False,z0=lz,construct=False)
    face_logo(P3,(W/2,W/2,lz+30),(1,0,0),(0,1,0),22,op=.42)
    for dx in (-30,30):
        c1=P3.p(W/2+dx*.3,W/2-dx*.3,lz-8);c2=P3.p(W/2+dx*.3,W/2-dx*.3,nt+12);arrow([c1,c2])
    text(1392,262,'lid lifts off,\nneck keeps it true')
    a=P3.p(W,W*.2,lz+12);arrow(curve((1395,292),(a[0]+10,a[1]),-10))
    text(1398,560,'neck rises 20')
    a=P3.p(n1,n0+30,nt-8);arrow(curve((1400,568),(a[0]+8,a[1]+2),12))
    # plan
    cx,cy,s=1250,880,58
    polyline([(cx-s,cy-s),(cx+s,cy-s),(cx+s,cy+s),(cx-s,cy+s),(cx-s,cy-s)],w=1.2)
    for ang in (0,90,180,270):
        r=math.radians(ang);x=cx+math.sin(r)*(s+26);y=cy-math.cos(r)*(s+26);sc=.13
        ca,sa=math.cos(r),math.sin(r)
        a,b,c,d=ca*sc,sa*sc,-sa*sc,ca*sc
        logo_affine(a,b,c,d,x-a*112-c*135,y-b*112-d*135,op=.6,sw=9)
    logo_affine(.075,0,0,.075,cx-.075*112,cy-.075*135,op=.4,sw=12)
    text(1360,868,'plan: one on each wall,\nsmall one on the lid')
    text(1040,1030,'wrap matched to the glaze, blind emboss only',size=27,c='#6E665C')
    return sheet(''.join(O),'Box studies - 40 hours &amp; 80 hours','SORA · sketchbook · Dec 2026')

# ---------------- candles ----------------
def smooth(t): return t*t*(3-2*t)
def make_r(foot,belly,hb,rim,H):
    def r(h):
        if h<=hb: t=h/hb; return foot+(belly-foot)*math.sin(t*math.pi/2)**.85
        t=(h-hb)/(H-hb); return belly+(rim-belly)*smooth(t)
    return r
def vessel(cx,by,k,r,H,rimH,e=.26,ring=None,wax=None,lit=False,shade=True,construct=True,notes_pts=None):
    X=lambda rad,th:cx+rad*math.cos(th)*k
    Y=lambda h,rad,th:by-h*k+rad*math.sin(th)*e*k
    if construct:
        faint((cx,by+26),(cx,by-H*k-40),op=.2)
        faint((cx-r(0)*k-40,by),(cx+r(0)*k+40,by),op=.15)
        hb=max(range(int(H)),key=r);faint((cx-r(hb)*k-30,by-hb*k),(cx+r(hb)*k+30,by-hb*k),op=.15)
    # silhouette sides
    hs=[i*H/60 for i in range(61)]
    def side(sg): return [(cx+sg*r(h)*k,by-h*k) for h in hs]
    L=side(-1);Rr=side(1)
    # trim sides to rim height at th=pi or 0
    def trim(pts,th):
        top=rimH(th);return [p for p,h in zip(pts,hs) if h<=top]+[(cx+math.cos(th)*r(top)*k,Y(top,r(top),th))]
    polyline(trim(L,math.pi),w=1.35);polyline(trim(Rr,0),w=1.35)
    # foot: front half solid, back faint
    ths=[i*math.pi/40 for i in range(41)]
    polyline([(X(r(0),t),Y(0,r(0),t)) for t in ths],w=1.25)
    polyline([(X(r(0),-t),Y(0,r(0),-t)) for t in ths],w=.6,op=.28,passes=1)
    # rim outer loop
    ths2=[i*2*math.pi/90 for i in range(91)]
    rim=[(X(r(rimH(t)),t),Y(rimH(t),r(rimH(t)),t)) for t in ths2]
    st=R.randint(0,30);rim=rim[st:]+rim[1:st+8]
    polyline(rim,w=1.25)
    # inner lip
    inner=[(X(r(rimH(t))-6,t),Y(rimH(t)-1.5,r(rimH(t))-6,t)) for t in ths2]
    polyline(inner[45:]+inner[:2],w=.85,op=.6)
    if ring is not None:
        polyline([(X(r(ring),t),Y(ring,r(ring),t)) for t in ths],w=.9,op=.75)
    if wax is not None:
        rw=r(wax)-6
        pts=[(X(rw,t),Y(wax,rw,t)) for t in ths2[48:89]]
        polyline(pts,w=.7,op=.45,passes=1)
        if lit:
            wx,wy=cx,by-wax*k
            line((wx,wy),(wx+1,wy-9),w=1.3,op=.9)
            fl=[(wx+1,wy-8)]+[(wx+1+math.sin(t*math.pi)*10*(1-t)**.6,wy-8-t*58) for t in [i/10 for i in range(11)]]
            fr=[(wx+1-math.sin(t*math.pi)*9*(1-t)**.6,wy-8-t*58) for t in [i/10 for i in range(11)]]
            polyline(fl,w=1,op=.8);polyline(fr,w=1,op=.8)
            for i in range(5):
                a=R.uniform(-2.5,-.6);rr=R.uniform(16,30)
                polyline([(wx+math.cos(a)*rr*.6,wy-26+math.sin(a)*rr*.6),(wx+math.cos(a)*rr,wy-26+math.sin(a)*rr)],w=.5,op=.25,passes=1)
    if shade:
        # hatch on right side, following form
        n=int(H/3.2)
        for i in range(2,n-1):
            h=i*H/n
            if h>rimH(0)-4: break
            th0=R.uniform(.12,.3);th1=th0+R.uniform(.35,.65)
            a=(X(r(h),th0)-0,Y(h,r(h),th0));b=(X(r(h),th1*0.0+0.02),Y(h+4,r(h),0.02))
            a=(cx+r(h)*k*math.cos(.95-th0*0),by-h*k+r(h)*e*k*math.sin(.95))
            b=(cx+r(h)*k*.985,by-(h+3.5)*k+r(h)*e*k*.12)
            polyline([a,b],w=.6,op=.32*R.uniform(.7,1.2),amp=.3,passes=1)
        # contact shadow
        polyline([(cx+r(0)*k*.2,by+r(0)*e*k+6),(cx+r(0)*k*1.5,by+r(0)*e*k-2)],w=.6,op=.3,passes=1)
        for j in range(6):
            yy=by+r(0)*e*k+2+j*1.2
            polyline([(cx+r(0)*k*(.3+j*.12),yy),(cx+r(0)*k*(1.3+j*.05),yy-6+j)],w=.5,op=.2,passes=1)
def candles_sheet():
    O.clear()
    # 40 hours, lit, 3 lobes
    H40=92;r40=make_r(27,40,37,35,H40)
    rim40=lambda th:H40-4+4*math.cos(3*th+.6)
    vessel(330,780,3.55,r40,H40,rim40,ring=27,wax=72,lit=True)
    text(60,270,'3 lobes, rim pushed\nout of round by hand')
    arrow(curve((150,300),(240,388),-20))
    text(70,700,'ring scored\nat 27')
    a=(330-40*3.55*.92,780-27*3.55+38);arrow(curve((150,708),(a[0]+6,a[1]),14))
    text(470,885,'foot left raw')
    arrow(curve((470,876),(420,830),-10))
    text(520,330,'one wick,\ncentred')
    arrow(curve((516,350),(350,470),20))
    text(160,965,'40 hours',size=40,c=G)
    # 80 hours, one deep dip
    H80=168;r80=make_r(26,40,62,33.5,H80)
    rim80=lambda th:H80-17*max(0,math.sin(th))**2.2
    vessel(860,830,3.05,r80,H80,rim80,ring=88)
    text(990,210,'one deep dip\nfacing the room')
    arrow(curve((990,232),(880,346),-16))
    text(1010,560,'ring at 88')
    arrow(curve((1006,566),(970,586),8))
    text(1000,760,'same foot as 40 hours,\ntaller, slimmer')
    text(700,965,'80 hours',size=40,c=G)
    # rim plans
    def plan(cx,cy,rf,lab):
        pts=[(cx+rf(t)*math.cos(t),cy+rf(t)*math.sin(t)) for t in [i*2*math.pi/80 for i in range(81)]]
        st=R.randint(0,20);polyline(pts[st:]+pts[1:st+6],w=1.1)
        pts2=[(cx+(rf(t)-7)*math.cos(t),cy+(rf(t)-7)*math.sin(t)) for t in [i*2*math.pi/80 for i in range(81)]]
        polyline(pts2,w=.6,op=.45,passes=1)
        text(cx,cy+rf(1.57)+40,lab,anc='middle',size=28)
    plan(1300,280,lambda t:58+6*math.cos(3*t+.4),'rim from above: 3 lobes')
    plan(1300,520,lambda t:56+2*math.cos(2*t),'slight oval')
    # to scale silhouettes
    bx=1210;bb=900;kk=.85
    for off,H,rf,rr in [(0,92,r40,rim40),(120,168,r80,rim80)]:
        cx=bx+off
        polyline([(cx-rf(h)*kk,bb-h*kk) for h in range(0,int(H),4)]+[(cx-rf(H)*kk,bb-H*kk)],w=1,op=.75)
        polyline([(cx+rf(h)*kk,bb-h*kk) for h in range(0,int(rr(0)),4)]+[(cx+rf(rr(0))*kk,bb-rr(0)*kk)],w=1,op=.75)
        polyline([(cx+rf(rr(t))*kk*math.cos(t),bb-rr(t)*kk) for t in [math.pi*i/20 for i in range(21)]],w=1,op=.75)
        line((cx-rf(0)*kk,bb),(cx+rf(0)*kk,bb),w=1,op=.7)
    faint((bx-60,bb),(bx+190,bb),op=.3)
    text(bx-80,bb+48,'to scale: 92 / 168',size=28)
    return sheet(''.join(O),'Candle studies - 40 hours &amp; 80 hours','SORA · sketchbook · Dec 2026')

async def main():
    from playwright.async_api import async_playwright
    pages={'SORA-sketches-boxes':boxes_sheet(),'SORA-sketches-candles':candles_sheet()}
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1600,'height':1100},device_scale_factor=2.4)
        for n,h in pages.items():
            open(f'/home/claude/pack/{n}.html','w').write(h)
            await pg.goto(f'file:///home/claude/pack/{n}.html');await pg.evaluate('document.fonts.ready');await pg.wait_for_timeout(400)
            await pg.screenshot(path=f'/home/claude/pack/{n}.png')
        await b.close()
asyncio.run(main())
