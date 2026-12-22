import cv2, numpy as np, sys, json
S=2
img=cv2.imread(sys.argv[1]); img=cv2.resize(img,None,fx=S,fy=S,interpolation=cv2.INTER_LANCZOS4)
cfg=json.load(open(sys.argv[2])); L=cv2.imread('logomask.png',0)
lab=cv2.cvtColor(img,cv2.COLOR_BGR2LAB).astype(np.float32)
out=img.copy().astype(np.float32); Hh,Ww=img.shape[:2]
def rect(r): x0,y0,x1,y1=[int(v*S) for v in r]; return max(0,x0),max(0,y0),min(Ww,x1),min(Hh,y1)
for f in cfg['faces']:
    x0,y0,x1,y1=rect(f['face'])
    cx0,cy0,cx1,cy1=rect(f['clean']); ref=np.median(lab[cy0:cy1,cx0:cx1].reshape(-1,3),0)
    R=np.zeros((Hh,Ww),np.uint8); R[y0:y1,x0:x1]=1
    occ=(np.linalg.norm(lab-ref,axis=2)>f.get('tol',40)).astype(np.uint8)
    occ=cv2.morphologyEx(occ,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
    n,lb,st,_=cv2.connectedComponentsWithStats(occ); keep=np.zeros(n,np.uint8); keep[1:]=(st[1:,cv2.CC_STAT_AREA]>6000)
    occ=keep[lb]; occ=cv2.dilate(occ,np.ones((9,9),np.uint8))
    face=R&(1-occ)
    ox0,oy0,ox1,oy1=rect(f['old']); M=np.zeros((Hh,Ww),np.uint8); M[oy0:oy1,ox0:ox1]=1; M&=face
    w=(face&(1-M)).astype(np.float32); sg=90
    low=cv2.GaussianBlur(out*w[...,None],(0,0),sg)/np.maximum(cv2.GaussianBlur(w,(0,0),sg),1e-4)[...,None]
    pt=out[cy0:cy1,cx0:cx1]; hp=pt-cv2.GaussianBlur(pt,(0,0),5)
    reps=(int(np.ceil(Hh/hp.shape[0])),int(np.ceil(Ww/hp.shape[1])),1)
    grain=np.tile(np.concatenate([hp,hp[::-1]],0),reps)[:Hh,:Ww] if False else np.tile(hp,reps)[:Hh,:Ww]
    a=cv2.GaussianBlur(M.astype(np.float32),(0,0),1.5)*face
    out=out*(1-a[...,None])+(low+grain)*a[...,None]
    # emboss ours, centred
    cx,cy=f['centre'][0]*S,f['centre'][1]*S; lw=int(f['w']*S); lh=int(lw*L.shape[0]/L.shape[1])
    lm=cv2.resize(L,(lw,lh),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    Hm=np.zeros((Hh,Ww),np.float32); lx,ly=int(cx-lw/2),int(cy-lh/2)
    sx,sy=max(0,-lx),max(0,-ly); dx0,dy0=max(0,lx),max(0,ly); dx1,dy1=min(Ww,lx+lw),min(Hh,ly+lh)
    Hm[dy0:dy1,dx0:dx1]=lm[sy:sy+dy1-dy0,sx:sx+dx1-dx0]
    Hm=cv2.GaussianBlur(Hm,(0,0),0.6); d=cfg.get('d',2); lx_,ly_=cfg.get('light',[-1,-1])
    sh=np.roll(Hm,(d*ly_*-1,d*lx_*-1),(0,1))-np.roll(Hm,(d*ly_,d*lx_),(0,1))
    ff=cv2.GaussianBlur(face.astype(np.float32),(0,0),0.8)
    out=out*(1+cfg.get('k',0.22)*sh*ff-0.02*Hm*ff)[...,None]
cv2.imwrite(sys.argv[3],np.clip(out,0,255).astype(np.uint8))
