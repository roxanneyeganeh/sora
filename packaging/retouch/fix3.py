import cv2, numpy as np, sys, json
RNG=np.random.default_rng(7); S=2
src=cv2.imread(sys.argv[1]); img=cv2.resize(src,None,fx=S,fy=S,interpolation=cv2.INTER_LANCZOS4)
cfg=json.load(open(sys.argv[2])); L=cv2.imread('logomask.png',0)
out=img.astype(np.float32); Hh,Ww=img.shape[:2]
K=cfg.get('k',0.34); D=cfg.get('d',2); LX,LY=cfg.get('light',[-1,-1]); F=cfg.get('factor',1.0)
def rect(r):
    x0,y0,x1,y1=[int(v*S) for v in r]; return max(0,x0),max(0,y0),min(Ww,x1),min(Hh,y1)
ALLOLD=np.zeros((Hh,Ww),np.uint8)
for f in cfg['faces']:
    x0,y0,x1,y1=rect(f['old']); ALLOLD[y0:y1,x0:x1]=1
CAND=np.zeros(src.shape[:2],np.uint8)
for r in cfg.get('candles',[]):
    x0,y0,x1,y1=r; x0=max(1,x0); y0=max(1,y0); x1=min(src.shape[1]-2,x1); y1=min(src.shape[0]-2,y1)
    m=np.zeros(src.shape[:2],np.uint8); bg=np.zeros((1,65),np.float64); fg=np.zeros((1,65),np.float64)
    cv2.grabCut(src,m,(x0,y0,x1-x0,y1-y0),bg,fg,5,cv2.GC_INIT_WITH_RECT)
    fgm=np.where((m==1)|(m==3),1,0).astype(np.uint8)
    n,lb,st,_=cv2.connectedComponentsWithStats(fgm)
    if n>1: fgm=(lb==1+np.argmax(st[1:,cv2.CC_STAT_AREA])).astype(np.uint8)
    cs,_=cv2.findContours(fgm,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    if cs: cv2.fillPoly(fgm,[cv2.convexHull(np.vstack(cs))],1)
    CAND|=fgm
CAND=cv2.dilate(cv2.resize(CAND,(Ww,Hh),interpolation=cv2.INTER_NEAREST),np.ones((5,5),np.uint8))
cv2.imwrite(sys.argv[3]+'.cand.png',CAND*255)
CANDB=cv2.dilate(CAND,np.ones((21,21),np.uint8))
for f in cfg['faces']:
    TL=np.float32(f['tl'])*S; TR=np.float32(f['tr'])*S; u=TR-TL; Wt=f.get('factor',F)*np.linalg.norm(u)
    dep=max(1.75*Wt,(f.get('bot',0)*S-TL[1])+10)
    poly=np.array([TL,TR,TR+[0,dep],TL+[0,dep]],np.int32)
    ox0,oy0,ox1,oy1=rect(f['old']); bw,bh=ox1-ox0,oy1-oy0
    # region of interest
    rx0=max(0,min(poly[:,0].min(),ox0)-40); rx1=min(Ww,max(poly[:,0].max(),ox1)+40)
    ry0=max(0,min(poly[:,1].min(),oy0)-40); ry1=min(Hh,max(poly[:,1].max(),oy1)+40)
    sl=(slice(ry0,ry1),slice(rx0,rx1)); o=out[sl]; h,w=o.shape[:2]
    R=np.zeros((Hh,Ww),np.uint8); cv2.fillPoly(R,[poly],1); R=R[sl]
    face=R&(1-CAND[sl])
    M=np.zeros((h,w),np.uint8); M[oy0-ry0:oy1-ry0,ox0-rx0:ox1-rx0]=1; M&=face
    # clean grain patch from this face
    valid=cv2.erode(R,np.ones((31,31),np.uint8))&(1-ALLOLD[sl])&(1-CANDB[sl])
    gl=cv2.GaussianBlur(o.mean(2),(0,0),3); gx=cv2.GaussianBlur(np.abs(cv2.Sobel(gl,cv2.CV_32F,1,0))+np.abs(cv2.Sobel(gl,cv2.CV_32F,0,1)),(0,0),2)
    best=None
    for pw in (max(60,bw//2),40,26):
        ph=pw
        for yy in range(0,h-ph,6):
            for xx in range(0,w-pw,6):
                if valid[yy:yy+ph,xx:xx+pw].min()==0: continue
                e=gx[yy:yy+ph,xx:xx+pw].max()+0.02*(abs(xx+rx0-ox0)+abs(yy+ry0-oy0))
                if best is None or e<best[0]: best=(e,xx,yy)
        if best is not None: break
    if best is None:
        v2=cv2.erode(R,np.ones((9,9),np.uint8))&(1-ALLOLD[sl])&(1-CANDB[sl])
        ys,xs=np.where(v2)
        if len(ys): pw=ph=16; best=(0,max(0,min(w-16,int(np.median(xs))-8)),max(0,min(h-16,int(np.median(ys))-8)))
    if best is None: print('no clean patch',f['old']); pt=o[oy0-ry0:oy0-ry0+20,ox0-rx0:ox0-rx0+20]
    else: pt=o[best[2]:best[2]+ph,best[1]:best[1]+pw]
    hp=pt-cv2.GaussianBlur(pt,(0,0),7)
    t=np.concatenate([hp,hp[:,::-1]],1); t=np.concatenate([t,t[::-1]],0)
    tile=np.tile(t,(h//t.shape[0]+2,w//t.shape[1]+2,1)); a0=RNG.integers(0,t.shape[0]); b0=RNG.integers(0,t.shape[1]); hi=tile[a0:a0+h,b0:b0+w]
    wgt=(face&(1-M)).astype(np.float32); lowT=None
    for sg_ in (7,21,63,150):
        num=cv2.GaussianBlur(o*wgt[...,None],(0,0),sg_); den=cv2.GaussianBlur(wgt,(0,0),sg_); est=num/np.maximum(den,1e-6)[...,None]
        if lowT is None: lowT=est; have=den>0.2
        else: lowT=np.where(have[...,None],lowT,est); have=have|(den>0.2)
    lowT=np.where(M[...,None]>0,cv2.GaussianBlur(lowT,(0,0),14),lowT)
    a=np.clip(cv2.GaussianBlur(cv2.dilate(M,np.ones((15,15),np.uint8)).astype(np.float32),(0,0),7)*1.3,0,1)*face
    o=o*(1-a[...,None])+(lowT+hi)*a[...,None]
    if not f.get('nologo'):
        kind=f.get('kind','short' if TL[1]/S>800 else 'tall'); off={'short':40/96,'tall':78/96}[kind]
        mid=(TL+TR)/2; C=mid+np.float32([0,off*Wt])-np.float32([rx0,ry0]); lw=40/96
        if 'cy' in f: C=np.float32([mid[0],f['cy']*S])-np.float32([rx0,ry0])
        mh,mw=L.shape; tg=int(lw*Wt*2); small=cv2.resize(L,(tg,int(tg*mh/mw)),interpolation=cv2.INTER_AREA).astype(np.float32)/255
        sh_,sw_=small.shape
        A=np.float32([[lw*u[0]/sw_,0,0],[lw*u[1]/sw_,lw*Wt/sw_,0]]); A[:,2]=C-A[:,:2]@np.float32([sw_/2,sh_/2])
        Hm=cv2.GaussianBlur(cv2.warpAffine(small,A,(w,h),flags=cv2.INTER_LINEAR,borderValue=0),(0,0),0.6)
        shd=np.roll(Hm,(-D*LY,-D*LX),(0,1))-np.roll(Hm,(D*LY,D*LX),(0,1))
        ff=cv2.GaussianBlur(face.astype(np.float32),(0,0),0.8)
        o=o*(1+K*shd*ff-0.02*Hm*ff)[...,None]
    out[sl]=o
cv2.imwrite(sys.argv[3],np.clip(out,0,255).astype(np.uint8))
