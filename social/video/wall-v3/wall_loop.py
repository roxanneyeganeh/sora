import numpy as np, subprocess, math, os
from PIL import Image
W,H=3840,2160; cw,ch=779,1153; gx=54; gy=40; step=ch+gy; x0=(W-(4*cw+3*gx))//2
cols=[[0,4,8,12,16,20],[1,5,9,13,17,21],[2,6,10,14,18,22],[3,7,11,15,19,23]]
up=[True,False,True,False]
fps=60; sp=2.625; dur=6*sp; moves=[0.65+k*sp for k in range(6)]; md=1.15
def ease(u): return 4*u*u*u if u<.5 else 1-(-2*u+2)**3/2
def prog(t,lag):
    p=0
    for m in moves:
        u=(t-m-lag)/md
        p+= 0 if u<=0 else (1 if u>=1 else ease(u))
    return p
for k,bg in {'minuit':(0x28,0x22,0x1D)}.items():
    strips=[]
    for c,ids in enumerate(cols):
        st=Image.new('RGB',(cw,3*len(ids)*step),bg)
        for r in range(3):
            for j,i in enumerate(ids):
                im=Image.open(f'cards/{k}-{i:02d}.png'); st.paste(im,(0,(r*len(ids)+j)*step),im)
        strips.append(np.asarray(st).astype(np.float32))
    frame=np.zeros((H,W,3),np.uint8); frame[:]=bg
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(fps),'-i','-','-c:v','libx264','-crf','12','-preset','slow','-profile:v','high','-level:v','5.2','-x264-params','ref=4:keyint=120:min-keyint=60','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-pix_fmt','yuv420p','-movflags','+faststart',f'tmp-{k}.mp4'],stdin=subprocess.PIPE)
    for f in range(round(fps*dur)):
        t=f/fps
        for c in range(4):
            pr=prog(t,0 if up[c] else 0.08)
            # strip y (in strip coords) shown at screen top
            if up[c]: o=(step-910)+pr*step          # card1 at screen y=910 initially
            else:     o=(3*step-390)-pr*step        # card3 at screen y=390 initially
            P=len(cols[c])*step; o=(o%P)+P; oi=int(math.floor(o)); fr=o-oi; S=strips[c]
            a=S[oi:oi+H]; b=S[oi+1:oi+1+H]
            frame[:,x0+c*(cw+gx):x0+c*(cw+gx)+cw]=(a*(1-fr)+b*fr).astype(np.uint8)
        p.stdin.write(frame.tobytes())
    p.stdin.close(); p.wait(); os.replace(f'tmp-{k}.mp4',f'/home/claude/deliverables/SORA-social-wall-{k}-4K-loop.mp4')
