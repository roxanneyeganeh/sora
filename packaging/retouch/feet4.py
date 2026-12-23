import cv2, numpy as np, sys, json
S=2
src=cv2.imread(sys.argv[1]); out=cv2.imread(sys.argv[2]).astype(np.float32); feet=json.load(open(sys.argv[3]))
H,W=out.shape[:2]
big=cv2.resize(src,(W,H),interpolation=cv2.INTER_CUBIC)
L=cv2.GaussianBlur(cv2.cvtColor(big,cv2.COLOR_BGR2LAB)[...,0].astype(np.float32),(0,0),1.5)
dbg=big.copy()
def rfit(x,y,deg=2):
    keep=np.ones(len(x),bool)
    for _ in range(4):
        p=np.polyfit(x[keep],y[keep],deg); r=y-np.polyval(p,x); s=np.std(r[keep])+0.5
        keep=np.abs(r)<2.2*s
    return p
for f in feet:
    cx,hw,yb=f[0]*S,f[1]*S,f[2]*S
    xs=np.arange(int(cx-hw*0.9),int(cx+hw*0.9)); xs=xs[(xs>=0)&(xs<W)]
    if len(xs)<20: continue
    u=(xs-cx)/hw
    bot=[]; top=[]
    for x,uu in zip(xs,u):
        e=yb-0.16*hw*(1-np.sqrt(max(0,1-uu*uu)))
        ys=np.arange(int(e-8*S),int(e+8*S)); ys=ys[(ys>4)&(ys<H-5)]
        bb=ys[np.argmax(L[ys-2,x]-L[ys+3,x])]; bot.append(bb)
        ys2=np.arange(int(bb-0.42*hw),int(bb-0.07*hw)); ys2=ys2[ys2>4]
        sc=L[ys2+3,x]-L[ys2-3,x]
        top.append(ys2[np.argmax(sc)])
    xr=(xs-cx).astype(float); bot=np.array(bot,float); top=np.array(top,float)
    pb=rfit(xr,bot); pt=rfit(xr,top)
    # extend a little past the fitted range, tapering
    # silhouette of the candle near its foot (GrabCut on the original)
    gx0=max(0,int(cx-hw*1.55)); gx1=min(W,int(cx+hw*1.55)); gy0=max(0,int(yb-1.5*hw)); gy1=min(H,int(yb+0.45*hw))
    crop=big[gy0:gy1,gx0:gx1].copy(); m=np.zeros(crop.shape[:2],np.uint8)
    rx0=int(cx-hw*1.32)-gx0; rx1=int(cx+hw*1.32)-gx0; ry0=1; ry1=int(yb+0.06*hw)-gy0
    m[:]=cv2.GC_BGD; m[ry0:ry1,max(1,rx0):min(rx1,gx1-gx0-1)]=cv2.GC_PR_BGD
    # sure foreground: inside the fitted foot band, central part
    for x in range(max(gx0,int(cx-hw*0.8)),min(gx1,int(cx+hw*0.8))):
        r=x-cx; m[int(np.polyval(pt,r))-gy0-int(0.25*hw):int(np.polyval(pb,r))-gy0-2, x-gx0]=cv2.GC_FGD
    for x in range(max(1,rx0),min(rx1,gx1-gx0-1)):
        r=x+gx0-cx; yb0=int(np.polyval(pb,np.clip(r,-0.95*hw,0.95*hw)))-gy0
        m[max(0,ry0):min(ry1,yb0+2),x]=np.where(m[max(0,ry0):min(ry1,yb0+2),x]==cv2.GC_FGD,cv2.GC_FGD,cv2.GC_PR_FGD)
    bgm=np.zeros((1,65)); fgm=np.zeros((1,65))
    cv2.grabCut(crop,m,None,bgm,fgm,5,cv2.GC_INIT_WITH_MASK)
    sil=np.zeros((H,W),np.uint8); sil[gy0:gy1,gx0:gx1]=np.where((m==1)|(m==3),1,0)
    n,lb,st,_=cv2.connectedComponentsWithStats(sil); 
    if n>1: sil=(lb==1+np.argmax(st[1:,4])).astype(np.uint8)
    sil=cv2.morphologyEx(sil,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8))
    xa=np.arange(int(cx-hw*1.3),int(cx+hw*1.3)); xa=xa[(xa>=0)&(xa<W)]
    if len(f)>3: xa=xa[xa<=f[3]*S]
    for x in xa:
        r=x-cx; rc=np.clip(r,-0.95*hw,0.95*hw)
        yb_=int(round(np.polyval(pb,rc)))+1+2*S
        yt_=int(round(np.polyval(pt,rc)-2.5*S))
        if abs(r)>0.95*hw: yt_-=int((abs(r)/hw-0.95)*hw*0.5)
        fh=yb_-yt_+1
        if fh<2 or yt_-fh<0: continue
        mm=sil[yt_:yb_+1,x].astype(np.float32)
        if mm.sum()==0: continue
        repl=out[yt_-fh:yt_,x][::-1].copy()
        src_ok=sil[yt_-fh:yt_,x][::-1]
        if src_ok.mean()<0.6: 
            # source column runs outside the candle: use nearest column inside
            xx=int(cx+np.sign(r)*0.85*hw); repl=out[yt_-fh:yt_,xx][::-1].copy()
        t=np.linspace(0,1,fh)[:,None]; repl*=1-0.14*t**1.6
        a=cv2.GaussianBlur(mm[:,None],(1,3),0); k=min(2*S,fh); a[:k,0]*=np.linspace(0.35,0.95,k)
        out[yt_:yb_+1,x]=out[yt_:yb_+1,x]*(1-a)+repl*a
        dbg[yt_:yb_+1,x][mm>0.5]=(0,0,255)
cv2.imwrite(sys.argv[4],np.clip(out,0,255).astype(np.uint8)); cv2.imwrite('/tmp/feetdbg.png',dbg)
