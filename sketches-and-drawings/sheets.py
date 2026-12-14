import asyncio, math
F='file:///tmp/fonts/node_modules/'
INK='#1E1A16'; BG='#F4F0E8'; MUTE='#6B6359'; ACC='#B5603A'; WRAP='#EAD9CC'
MONO="'IBM Plex Mono', ui-monospace, monospace"
CSS=f"""@font-face{{font-family:'Inter Tight';font-weight:100 900;src:url({F}@fontsource-variable/inter-tight/files/inter-tight-latin-wght-normal.woff2)}}
@font-face{{font-family:'IBM Plex Mono';font-weight:400;src:url({F}@fontsource/ibm-plex-mono/files/ibm-plex-mono-latin-400-normal.woff2)}}
@font-face{{font-family:'IBM Plex Mono';font-weight:500;src:url({F}@fontsource/ibm-plex-mono/files/ibm-plex-mono-latin-500-normal.woff2)}}
body{{margin:0}}"""
LOGO='<g fill="none" stroke="{c}" stroke-width="{w}"><path d="M77 20 C70 8 57 5 43 5 C24 5 9 15 9 32 C9 49 24 55 43 59 C64 63 77 71 77 89 C77 106 62 115 42 115 C26 115 12 108 6 94"/><circle cx="162" cy="60" r="56"/></g><g transform="translate(0,150)" fill="{c}"><rect x="0" y="0" width="10" height="120"/><path d="M5 5 H42 A27.5 27.5 0 0 1 42 60 H5" fill="none" stroke="{c}" stroke-width="{w}"/><polygon points="30,60 42,60 79,120 67,120"/><g transform="translate(-254,0)"><polygon points="366,120 411,0 421,0 466,120 455,120 416,13 377,120"/><rect x="380" y="76" width="72" height="10"/></g></g>'
def logo(cx,cy,wpx,c=ACC,rot=0,outline=False):
    s=wpx/232
    inner=LOGO.format(c=c,w=10)
    if outline: inner=f'<g opacity=".9">{inner}</g>'
    return f'<g transform="translate({cx},{cy}) rotate({rot}) scale({s}) translate(-112,-135)">{inner}</g>'

class S:
    def __init__(s): s.o=[]
    def add(s,x): s.o.append(x)
    def line(s,x1,y1,x2,y2,w=1.2,dash=None,c=INK,op=1):
        d=f' stroke-dasharray="{dash}"' if dash else ''
        s.add(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{c}" stroke-width="{w}"{d} opacity="{op}"/>')
    def rect(s,x,y,w,h,sw=1.4,fill='none',dash=None,c=INK):
        d=f' stroke-dasharray="{dash}"' if dash else ''
        s.add(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{fill}" stroke="{c}" stroke-width="{sw}"{d}/>')
    def poly(s,pts,sw=1.4,fill='none',c=INK,dash=None):
        d=f' stroke-dasharray="{dash}"' if dash else ''
        s.add(f'<polygon points="{" ".join(f"{x:.2f},{y:.2f}" for x,y in pts)}" fill="{fill}" stroke="{c}" stroke-width="{sw}" stroke-linejoin="round"{d}/>')
    def text(s,x,y,t,size=11,anc='middle',c=INK,rot=0,weight=400,ls='.06em'):
        r=f' transform="rotate({rot} {x:.2f} {y:.2f})"' if rot else ''
        s.add(f'<text x="{x:.2f}" y="{y:.2f}" font-family="IBM Plex Mono" font-size="{size}" font-weight="{weight}" letter-spacing="{ls}" fill="{c}" text-anchor="{anc}"{r}>{t}</text>')
    def arrow(s,x,y,ang):
        a=math.radians(ang);L=7;W=2.6
        p=[(x,y),(x-L*math.cos(a)+W*math.sin(a),y-L*math.sin(a)-W*math.cos(a)),(x-L*math.cos(a)-W*math.sin(a),y-L*math.sin(a)+W*math.cos(a))]
        s.add(f'<polygon points="{" ".join(f"{px:.2f},{py:.2f}" for px,py in p)}" fill="{INK}"/>')
    def dimh(s,x1,x2,y,t,ext_from=None,below=False):
        if ext_from is not None:
            s.line(x1,ext_from,x1,y+(4 if y>ext_from else -4),.6);s.line(x2,ext_from,x2,y+(4 if y>ext_from else -4),.6)
        s.line(x1,y,x2,y,.6);s.arrow(x1,y,180);s.arrow(x2,y,0)
        tw=len(t)*7+10;m=(x1+x2)/2
        s.add(f'<rect x="{m-tw/2:.2f}" y="{y-8:.2f}" width="{tw}" height="16" fill="{BG}"/>');s.text(m,y+4,t)
    def dimv(s,x,y1,y2,t,ext_from=None):
        if ext_from is not None:
            s.line(ext_from,y1,x+(4 if x>ext_from else -4),y1,.6);s.line(ext_from,y2,x+(4 if x>ext_from else -4),y2,.6)
        s.line(x,y1,x,y2,.6);s.arrow(x,y1,-90);s.arrow(x,y2,90)
        tw=len(t)*7+10;m=(y1+y2)/2
        s.add(f'<rect x="{x-8:.2f}" y="{m-tw/2:.2f}" width="16" height="{tw}" fill="{BG}"/>');s.text(x+4,m,t,rot=-90)
    def leader(s,x1,y1,x2,y2,t,anc='start'):
        s.line(x1,y1,x2,y2,.6);s.add(f'<circle cx="{x1:.2f}" cy="{y1:.2f}" r="2" fill="{INK}"/>')
        s.text(x2+(6 if anc=='start' else -6),y2+4,t,anc=anc)
    def label(s,x,y,t,sub):
        s.text(x,y,t,size=11,weight=500,ls='.1em');s.text(x,y+16,sub,size=9.5,c=MUTE,ls='.08em')

def frame(s):
    s.rect(24,24,1552,1052,1.6);s.rect(32,32,1536,1036,.6)
    for x in range(224,1500,192): s.line(x,24,x,32,.6);s.line(x,1068,x,1076,.6)
    s.add(f'<defs><pattern id="hatch" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="6" stroke="{ACC}" stroke-width=".8" opacity=".7"/></pattern>'
          f'<pattern id="hatchk" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="5" stroke="{INK}" stroke-width=".7" opacity=".55"/></pattern></defs>')

def cell(lab,val,span=1):
    return (f'<div style="border:.8px solid {INK};padding:6px 8px;display:flex;flex-direction:column;gap:2px;grid-column:span {span}">'
            f'<span style="font-family:{MONO};font-size:9px;letter-spacing:.08em;color:{MUTE}">{lab}</span>'
            f'<span style="font-family:{MONO};font-size:12px">{val}</span></div>')
def titleblock(title,material,finish,date,dwg,sheet,scale):
    return (f'<div style="position:absolute;right:32px;bottom:32px;width:560px;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));background:{BG};border:1.6px solid {INK}">'
      f'<div style="grid-column:span 2;border:.8px solid {INK};padding:10px;display:flex;flex-direction:column;justify-content:center;gap:4px">'
      f'<span style="font-family:\'Inter Tight\';font-size:28px;letter-spacing:.32em">SORA</span>'
      f'<span style="font-family:{MONO};font-size:10px;color:{MUTE};letter-spacing:.06em">CERAMIC STUDIO</span></div>'
      +cell('TITLE',title,2)+cell('MATERIAL',material,2)+cell('FINISH',finish,2)
      +cell('UNITS','MM')+cell('TOLERANCE','±0.5')+cell('DATE',date)+cell('REV','A')
      +cell('DWG NO',dwg,2)+cell('SCALE',scale)+cell('SHEET',sheet)+'</div>')
def notes(items,x=56,y=820,w=780):
    rows=''.join(f'<div style="display:grid;grid-template-columns:28px 1fr"><span style="font-family:{MONO};color:{MUTE}">{i+1:02d}</span><span>{t}</span></div>' for i,t in enumerate(items))
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;display:flex;flex-direction:column;gap:6px;font-size:12.5px;line-height:1.45;color:{INK}">'
            f'<span style="font-family:{MONO};font-size:11px;font-weight:500;letter-spacing:.1em;margin-bottom:4px">NOTES</span>{rows}</div>')

# ---------- geometry (mm) ----------
T=1.8          # greyboard
W=96           # outer footprint, both boxes
LID=30         # lid depth
NECK_H=50; NECK_UP=20
TURN=15        # wrap turn-in
BOX={'hour':dict(H=110,v=92,name='40 HOURS',vd='Ø80 × 92 max',dwg='SORA-PK-03'),
     'watch':dict(H=186,v=168,name='80 HOURS',vd='Ø80 × 168 max',dwg='SORA-PK-02')}
for b in BOX.values(): b['base']=b['H']-LID

def vessel_profile(cx,base_y,k,hmax,ghost=True):
    # simplified outline after the vessel drawings: foot Ø52, belly Ø80, rim Ø67
    r0,r1,r2=26*k,40*k,33.5*k;h=hmax*k;belly=min(55,hmax*.42)*k
    left=f'M{cx-r0:.1f},{base_y:.1f} C{cx-r1:.1f},{base_y-belly*.35:.1f} {cx-r1:.1f},{base_y-belly:.1f} {cx-r1+1:.1f},{base_y-belly*1.15:.1f} L{cx-r2:.1f},{base_y-h*.9:.1f}'
    right=f'L{cx+r2:.1f},{base_y-h:.1f} L{cx+r1-1:.1f},{base_y-belly*1.15:.1f} C{cx+r1:.1f},{base_y-belly:.1f} {cx+r1:.1f},{base_y-belly*.35:.1f} {cx+r0:.1f},{base_y:.1f} Z'
    return f'<path d="{left} {right}" fill="none" stroke="{INK}" stroke-width="1" stroke-dasharray="5 4" opacity=".7"/>'

def page(body_svg,html_extra,name):
    return (f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div style="width:1600px;height:1100px;position:relative;overflow:hidden;box-sizing:border-box;background:{BG};color:{INK};font-family:\'Inter Tight\',system-ui,sans-serif">'
            f'<svg width="1600" height="1100" viewBox="0 0 1600 1100" style="position:absolute;left:0;top:0">{body_svg}</svg>{html_extra}</div></body></html>')

# ---------- PK-01 general arrangement ----------
def sheet_ga():
    s=S();frame(s);k=2.75
    by=700  # baseline of elevations
    # hour elevation
    def elev(x0,key,show_logo=True):
        b=BOX[key];w=W*k;H=b['H']*k;top=by-H
        s.rect(x0,top,w,H,1.6);s.line(x0,top+LID*k,x0+w,top+LID*k,1.2)
        lw=40*k;s.add(logo(x0+w/2,top+LID*k+(b['base']*k)/2,lw))
        s.dimh(x0,x0+w,by+34,'96',ext_from=by)
        s.dimv(x0-34,top,by,str(b['H']),ext_from=x0)
        s.dimv(x0+w+30,top,top+LID*k,'30',ext_from=x0+w)
        s.dimv(x0+w+30,top+LID*k,by,str(b['base']),ext_from=x0+w)
        return top
    t1=elev(120,'hour');s.label(120+W*k/2,by+80,'40 HOURS BOX','FRONT ELEVATION')
    t2=elev(500,'watch');s.label(500+W*k/2,by+80,'80 HOURS BOX','FRONT ELEVATION')
    s.leader(500+W*k/2-55,t2+LID*k+BOX['watch']['base']*k/2,500+W*k+70,t2+LID*k+BOX['watch']['base']*k/2-140,'EMBOSS 40 W, 4 SIDES')
    # section watch
    x0=1000;b=BOX['watch'];w=W*k;H=b['H']*k;top=by-H;t=T*k*1.6
    base_top=top+LID*k
    # base walls
    s.rect(x0,base_top,t,b['base']*k,0.8,'url(#hatchk)');s.rect(x0+w-t,base_top,t,b['base']*k,0.8,'url(#hatchk)')
    s.rect(x0,by-t,w,t,0.8,'url(#hatchk)')
    # neck
    nk=NECK_H*k;ny=base_top-NECK_UP*k
    s.rect(x0+t,ny,t,nk,0.8,'url(#hatch)');s.rect(x0+w-2*t,ny,t,nk,0.8,'url(#hatch)')
    # lid
    s.rect(x0,top,w,t,0.8,'url(#hatchk)');s.rect(x0,top,t,LID*k,0.8,'url(#hatchk)');s.rect(x0+w-t,top,t,LID*k,0.8,'url(#hatchk)')
    s.rect(x0+t,by-8*k,w-2*t,8*k-t,0.8,f'{WRAP}')
    s.line(x0+w/2,top-20,x0+w/2,by+20,.6,'14 4 2 4',op=.8)
    s.leader(x0+w-t/2,top+LID*k*.6,x0+w+50,top+10,'LID, 30 DEEP')
    s.leader(x0+w-1.5*t,ny+nk*.35,x0+w+50,ny+nk*.35-6,'NECK, RISES 20')
    s.leader(x0+w-t/2,base_top+120,x0+w+50,base_top+110,'GREYBOARD 1.8, WRAPPED')
    s.leader(x0+w-20,by-6*k,x0+w+50,by-30,'PULP INSERT, 8')
    s.dimh(x0+t,x0+w-t,top-26,'92.4',ext_from=top)
    s.label(x0+w/2,by+80,'SECTION','80 HOURS BOX, SAME SCALE')
    # plan of lid (small)
    px,py,pw=1385,450,W*1.25
    s.rect(px,py,pw,pw,1.6);s.rect(px+5,py+5,pw-10,pw-10,.5)
    s.add(logo(px+pw/2,py+pw/2,18*1.25*1.2))
    s.label(px+pw/2,py+pw+30,'LID, PLAN','EMBOSS 22 W, CENTRED')
    return page(''.join(s.o),
        notes(['Two-part rigid box with neck: lid rests on the base, the neck keeps them aligned. Both sizes share one 96 × 96 footprint, so one lid serves the whole range.',
               'Greyboard 1.8 mm, wrapped in uncoated paper matched to the glaze. Turn-ins 15 mm.',
               'SORA blind-embossed on all four sides, 40 mm wide, centred on the base. Lid: 22 mm, centred. Clear space = width of the O.',
               'An 8 mm moulded pulp insert sits in the base.'],y=838,w=820)
        +titleblock('PACKAGING — GENERAL ARRANGEMENT','GREYBOARD 1.8 + WRAP','BLIND EMBOSS','14.12.2026','SORA-PK-01','1 / 3','1 : 2'),'ga')

# ---------- dieline sheets ----------
def sheet_dieline(key):
    s=S();frame(s);b=BOX[key];bh=b['base']
    k=1.45 if key=='watch' else 2.0
    # legend
    lx,ly=1180,80
    s.line(lx,ly,lx+40,ly,1.4);s.text(lx+52,ly+4,'CUT',anc='start')
    s.line(lx,ly+22,lx+40,ly+22,1,'6 4');s.text(lx+52,ly+26,'FOLD',anc='start')
    s.line(lx,ly+44,lx+40,ly+44,1,'1.5 3',c=ACC);s.text(lx+52,ly+48,'TURN-IN, INSIDE',anc='start')
    s.rect(lx,ly+58,40,12,.6,'url(#hatch)');s.text(lx+52,ly+68,'GLUE',anc='start')
    s.rect(lx+190,ly-8,40,12,.8,f'{WRAP}',c=ACC);s.text(lx+242,ly+2,'WRAP PAPER',anc='start')
    s.add(logo(lx+210,ly+30,26));s.text(lx+242,ly+34,'BLIND EMBOSS',anc='start')
    def net(cx,cy,wall,emboss_front=None,emboss_top=None,title='',sub=''):
        c=W*k;h=(wall+TURN)*k;t=TURN*k;tab=TURN*k
        x0,y0=cx-c/2,cy-c/2
        # outline: cross with side tabs on left/right arms
        pts=[(x0,y0-h),(x0+c,y0-h),(x0+c,y0),(x0+c+h-t if False else x0+c, y0)]
        # build polygon clockwise
        P=[(x0,y0-h),(x0+c,y0-h),(x0+c,y0-tab*0),
           (x0+c,y0),(x0+c+h,y0),(x0+c+h,y0+c),(x0+c,y0+c),
           (x0+c,y0+c+h),(x0,y0+c+h),(x0,y0+c),
           (x0-h,y0+c),(x0-h,y0),(x0,y0)]
        # top & bottom arms get corner tabs
        P=[(x0,y0-h),(x0+c,y0-h),(x0+c+tab*0.0,y0-h),
           (x0+c,y0-h),(x0+c+tab,y0-h+t*1.2),(x0+c+tab,y0-t*0.2),(x0+c,y0),
           (x0+c+h,y0),(x0+c+h,y0+c),(x0+c,y0+c),
           (x0+c+tab,y0+c+t*0.2),(x0+c+tab,y0+c+h-t*1.2),(x0+c,y0+c+h),
           (x0,y0+c+h),(x0-tab,y0+c+h-t*1.2),(x0-tab,y0+c+t*0.2),(x0,y0+c),
           (x0-h,y0+c),(x0-h,y0),(x0,y0),
           (x0-tab,y0-t*0.2),(x0-tab,y0-h+t*1.2)]
        s.poly(P,1.4,WRAP)
        # tab glue
        for (tx,ty) in [(x0+c,y0-h+t*1.2),(x0+c,y0+c+t*0.2),(x0-tab,y0+c+t*0.2),(x0-tab,y0-h+t*1.2)]:
            s.rect(tx,ty,tab,h-t*1.4,0,'url(#hatch)',c='none')
        # folds: base square edges
        s.rect(x0,y0,c,c,1,dash='6 4')
        for (a,bb,cc,dd) in [(x0,y0-h,x0,y0),(x0+c,y0-h,x0+c,y0),(x0,y0+c,x0,y0+c+h),(x0+c,y0+c,x0+c,y0+c+h)]: s.line(a,bb,cc,dd,1,'6 4')
        # turn-in lines
        s.line(x0,y0-h+t,x0+c,y0-h+t,1,'1.5 3',c=ACC);s.line(x0,y0+c+h-t,x0+c,y0+c+h-t,1,'1.5 3',c=ACC)
        s.line(x0-h+t,y0,x0-h+t,y0+c,1,'1.5 3',c=ACC);s.line(x0+c+h-t,y0,x0+c+h-t,y0+c,1,'1.5 3',c=ACC)
        if emboss_front:
            # all four walls; each rotated so it reads upright once folded
            m=(wall*k)/2
            s.add(logo(cx,y0+c+m,emboss_front*k,rot=180))
            s.add(logo(cx,y0-m,emboss_front*k,rot=0))
            s.add(logo(x0-m,cy,emboss_front*k,rot=-90))
            s.add(logo(x0+c+m,cy,emboss_front*k,rot=90))
        if emboss_top: s.add(logo(cx,cy,emboss_top*k))
        s.label(cx,y0+c+h+38,title,sub)
        return x0,y0,c,h
    # base net
    bx,by_=(400,400) if key=='watch' else (380,400)
    x0,y0,c,h=net(bx,by_,bh,emboss_front=40,title='BASE WRAP',sub=f'WALLS {bh} + TURN-IN 15  ·  EMBOSS 40 W ON ALL FOUR WALLS')
    s.dimh(x0,x0+c,y0-h-22,'96',ext_from=y0-h)
    s.dimv(x0-h-26,y0-h,y0+c+h,f'{2*(bh+TURN)+W}',ext_from=x0)
    s.dimv(x0+c+h+26,y0+c,y0+c+h-TURN*k,str(bh),ext_from=x0+c)
    s.dimv(x0+c+h+26,y0+c+h-TURN*k,y0+c+h,'15',ext_from=x0+c)
    # lid net
    lk=k
    lx0,ly0=(1010,320) if key=='watch' else (1010,300)
    x1,y1,c1,h1=net(lx0,ly0,LID,emboss_top=22,title='LID WRAP',sub='WALLS 30 + TURN-IN 15')
    s.dimv(x1+c1+h1+26,y1+c1,y1+c1+h1-TURN*k,'30',ext_from=x1+c1)
    s.leader(lx0+10,ly0+6,x1+c1+h1+40,ly0-60,'LID EMBOSS 22 W')
    # neck: two L halves
    ny,nx=(590,880) if key=='watch' else (585,740)
    for i in range(2):
        yy=ny+i*(NECK_H*k+22)
        pw=(W-2*T)*k;tabw=12*k
        s.poly([(nx,yy),(nx+2*pw,yy),(nx+2*pw+tabw,yy+6),(nx+2*pw+tabw,yy+NECK_H*k-6),(nx+2*pw,yy+NECK_H*k),(nx,yy+NECK_H*k)],1.4,'#E4DFD6')
        s.line(nx+pw,yy,nx+pw,yy+NECK_H*k,1,'6 4');s.line(nx+2*pw,yy,nx+2*pw,yy+NECK_H*k,1,'6 4')
        s.rect(nx+2*pw,yy+6,tabw,NECK_H*k-12,0,'url(#hatch)',c='none')
    s.dimh(nx,nx+(W-2*T)*k,ny-18,'92.4',ext_from=ny)
    s.dimv(nx-22,ny,ny+NECK_H*k,'50',ext_from=nx)
    s.label(nx+(W-2*T)*k,ny+2*NECK_H*k+22+38,'NECK, 2 × L','GREYBOARD, WRAPPED SEPARATELY')
    sc='1 : 3' if key=='watch' else '1 : 2'
    nm=b['name']
    return page(''.join(s.o),
        notes([f'Outer box {W} × {W} × {b["H"]}. Base {bh} high, lid 30. Shared footprint across the range.',
               'Wrap paper shown. Greyboard trays 1.8 mm are cut 1.8 mm smaller per side and stayed at the corners.',
               'Corner tabs wrap round the short edges before the side walls fold up. Turn-ins fold to the inside.',
               'SORA is embossed on all four walls. On the flat each one is turned to face the base, so it reads the right way up once its wall folds.'],y=870,w=820)
        +titleblock(f'{nm} BOX — DIELINE','GREYBOARD 1.8 + WRAP','BLIND EMBOSS','14.12.2026',b['dwg'],'2 / 3' if key=='watch' else '3 / 3',sc),key)

async def main():
    from playwright.async_api import async_playwright
    pages={'SORA-packaging-general-arrangement':sheet_ga(),'SORA-dieline-watch-box':sheet_dieline('watch'),'SORA-dieline-hour-box':sheet_dieline('hour')}
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1600,'height':1100},device_scale_factor=2.4)
        for n,h in pages.items():
            open(f'/home/claude/pack/{n}.html','w').write(h)
            await pg.goto(f'file:///home/claude/pack/{n}.html');await pg.evaluate('document.fonts.ready');await pg.wait_for_timeout(300)
            await pg.screenshot(path=f'/home/claude/pack/{n}.png')
        await b.close()
asyncio.run(main())
