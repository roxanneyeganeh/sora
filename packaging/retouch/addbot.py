import cv2,numpy as np,json,sys
img=cv2.imread(sys.argv[1]); cfg=json.load(open(sys.argv[2])); H,W=img.shape[:2]
lab=cv2.cvtColor(cv2.GaussianBlur(img,(0,0),1.5),cv2.COLOR_BGR2LAB).astype(np.float32)
for f in cfg['faces']:
    if f.get('nologo'): continue
    TL=np.float32(f['tl']); TR=np.float32(f['tr']); u=TR-TL
    best=[]
    for t in np.linspace(0.12,0.88,15):
        x=int(TL[0]+u[0]*t); ys=int(TL[1]+u[1]*t)+8
        if x<0 or x>=W: continue
        ref=np.median(lab[ys:ys+10,max(0,x-3):x+4].reshape(-1,3),0)
        y=ys; miss=0
        while y<H-1:
            if np.linalg.norm((lab[y,x]-ref)*[0.5,1,1])<14: miss=0
            else:
                miss+=1
                if miss>6: break
            y+=1
        best.append(y-miss)
    b=float(np.percentile(best,80)) if best else H
    if b>=H-8: b=H
    mid_y=(TL[1]+TR[1])/2
    f['_half']=float((b-mid_y)/2); f['bot']=float(b); f['_mid']=float(mid_y); f['_W']=float(np.linalg.norm(u))*cfg.get('factor',1.0)
for row in (True,False):
    fs=[f for f in cfg['faces'] if '_half' in f and (f['tl'][1]>800)==row]
    if not fs: continue
    med=float(np.median([f['_half'] for f in fs]))
    straight=cfg.get('straight',np.ptp([f['_mid'] for f in fs])<10)
    if straight:
        sm=float(np.median([f['_mid'] for f in fs]))
        for f in fs: f['_mid']=sm
    for f in fs:
        lw=40/96*f['_W']; h=lw*278/232; mn=h/2+0.483*lw
        off=(mn if not row else max(med,mn)) if straight else max(f['_half'],mn)
        mx=(f['bot']-f['_mid'])-h/2-0.25*lw
        if off>mx: off=max(mx,(mn+mx)/2) if mx>h/2 else off
        f['cy']=f['_mid']+off
        print('front' if row else 'back',round(f['_mid']),'->',round(f['cy']),'(med',round(med),'min',round(mn),')')
json.dump(cfg,open(sys.argv[3],'w'))
