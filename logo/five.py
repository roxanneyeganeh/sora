import asyncio
F='file:///tmp/fonts/node_modules/@fontsource-variable/inter-tight/files/inter-tight-latin-wght-normal.woff2'
INK,A='#0D0B09','#B5603A'
def inner(c):
    return f'<g fill="none" stroke="{c}" stroke-width="10"><path d="M77 20 C70 8 57 5 43 5 C24 5 9 15 9 32 C9 49 24 55 43 59 C64 63 77 71 77 89 C77 106 62 115 42 115 C26 115 12 108 6 94"/><circle cx="162" cy="60" r="56"/></g><g transform="translate(0,150)" fill="{c}"><rect x="0" y="0" width="10" height="120"/><path d="M5 5 H42 A27.5 27.5 0 0 1 42 60 H5" fill="none" stroke="{c}" stroke-width="10"/><polygon points="30,60 42,60 79,120 67,120"/><g transform="translate(-254,0)"><polygon points="366,120 411,0 421,0 466,120 455,120 416,13 377,120"/><rect x="380" y="76" width="72" height="10"/></g></g>'
VW,VH=1080,1350
s=453.59375/232; x0=313.203125+4*s; y0=403.234375+4*s
X=lambda u:x0+u*s; Y=lambda u:y0+u*s
O=122; L,R,T_,B=-4-O,228+O,-4-O,274+O
def build(bg,name):
    g=[];o=[]
    k=-int(x0/s)//10*10-20
    while X(k)<VW:
        g.append(f'<line x1="{X(k):.2f}" y1="0" x2="{X(k):.2f}" y2="{VH}" stroke="{INK}" stroke-opacity="{.09 if k%50==0 else .035}" stroke-width=".6"/>');k+=10
    k=-int(y0/s)//10*10-20
    while Y(k)<VH:
        g.append(f'<line x1="0" y1="{Y(k):.2f}" x2="{VW}" y2="{Y(k):.2f}" stroke="{INK}" stroke-opacity="{.09 if k%50==0 else .035}" stroke-width=".6"/>');k+=10
    def ln(a,b,c,d,dash=False,op=1):
        o.append(f'<line x1="{a:.2f}" y1="{b:.2f}" x2="{c:.2f}" y2="{d:.2f}" stroke="{A}" stroke-opacity="{op}" stroke-width="1"{" stroke-dasharray=\"4 4\"" if dash else ""}/>')
    def tx(x,y,t,anc='middle',sz=13,op=1):
        o.append(f'<text x="{x:.2f}" y="{y:.2f}" fill="{A}" fill-opacity="{op}" font-size="{sz}" font-family="I" font-weight="450" text-anchor="{anc}">{t}</text>')
    def dv(ux,ua,ub,t,side=-1):
        x,a,b=X(ux),Y(ua),Y(ub);ln(x,a,x,b);ln(x-5,a,x+5,a);ln(x-5,b,x+5,b)
        tx(x+side*9,(a+b)/2+4.5,t,'end' if side<0 else 'start')
    def dh(ua,ub,uy,t):
        a,b,y=X(ua),X(ub),Y(uy);ln(a,y,b,y);ln(a,y-5,a,y+5);ln(b,y-5,b,y+5)
        if t: tx((a+b)/2,y-8,t)
    o.append(f'<rect x="{X(L):.2f}" y="{Y(T_):.2f}" width="{(R-L)*s:.2f}" height="{(B-T_)*s:.2f}" fill="none" stroke="{A}" stroke-width="1" stroke-dasharray="4 4"/>')
    for v,lab in [(0,'Cap height'),(120,'Baseline'),(150,'Cap height'),(270,'Baseline')]:
        ln(X(L),Y(v),X(R),Y(v),True,.75); tx(X(R)-8,Y(v)-7,lab,'end',12,.85)
    for v in (0,106,228): ln(X(v),Y(T_),X(v),Y(B),True,.55)
    dv(-30,0,120,'120'); dv(-30,120,150,'30 = ¼ cap'); dv(-30,150,210,'60 = ½ cap'); dv(-30,210,270,'60'); dv(-80,-4,274,'278')
    dh(-4,228,-46,'232')
    dh(0,10,292,''); tx(X(16),Y(292)+4.5,'Stroke 10 = 1/12 cap','start')
    o.append(f'<circle cx="{X(162):.2f}" cy="{Y(60):.2f}" r="{61*s:.2f}" fill="none" stroke="{A}" stroke-width="1"/>')
    dh(106,218,-16,'Ø 112')
    ln(X(162),Y(-4),X(162),Y(278),True,.9)
    o.append(f'<circle cx="{X(162):.2f}" cy="{Y(60):.2f}" r="2.5" fill="{A}"/><circle cx="{X(162):.2f}" cy="{Y(150):.2f}" r="2.5" fill="{A}"/>')
    tx(X(162),Y(292)+4.5,'Shared axis')
    ln(X(-30),Y(210),X(90),Y(210),True,.9)
    ln(X(118),Y(231),X(244),Y(231),True,.9); dv(250,150,231,'81',1)
    dh(228,R,T_+28,'x = Ø O')
    body=f'<svg width="{VW}" height="{VH}" style="position:absolute;left:0;top:0">{"".join(g)}<g transform="translate({x0:.2f},{y0:.2f}) scale({s})">{inner(INK)}</g>{"".join(o)}</svg>'
    open(name+'.html','w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>@font-face{{font-family:I;font-weight:100 900;src:url({F})}}*{{margin:0}}body{{width:{VW}px;height:{VH}px;background:{bg};overflow:hidden;position:relative}}</style></head><body>{body}</body></html>')
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files'])
    pg=await b.new_page(viewport={'width':VW,'height':VH},device_scale_factor=3072/1080)
    for bg in ['F2EFEA','F5F5F3']:
      n=f'SORA-logo-construction-{bg}-4x5-4K'; build('#'+bg,n)
      await pg.goto(f'file:///home/claude/grid/{n}.html');await pg.evaluate('document.fonts.ready');await pg.wait_for_timeout(300)
      await pg.screenshot(path=n+'.png')
    await b.close()
asyncio.run(m())
from PIL import Image
im=Image.open('SORA-logo-construction-F2EFEA-4x5-4K.png');print(im.size);im.resize((768,960)).save('/tmp/r.png')
