import numpy as np, subprocess, math
from PIL import Image, ImageDraw
P=[Image.open(f'/home/claude/social2/SORA-post-{i:02d}.png').convert('RGB') for i in range(1,25)]
W,H=3840,2160; top,winh=270,1620; g=16
th=(winh-3*g)//4; tw=round(th*0.8); cols=3; gw=cols*tw+(cols-1)*g; x0=(W-gw)//2
rowh=th+g; cyc=4*rowh
tiles=[p.resize((tw,th),Image.LANCZOS) for p in P]
for k,(bg,line) in {'minuit':((0x28,0x22,0x1D),(0x4A,0x43,0x3C)),'cream':((0xED,0xE9,0xE1),(0xBD,0xB5,0xA8))}.items():
    rows=8
    strip=Image.new('RGB',(gw,rows*rowh),bg); d=ImageDraw.Draw(strip)
    for r in range(rows):
        for c in range(3):
            t=tiles[r*3+c]; x=c*(tw+g); y=r*rowh
            strip.paste(t,(x,y)); d.rectangle((x,y,x+tw-1,y+th-1),outline=line,width=2)
    S=np.asarray(strip); frame=np.zeros((H,W,3),np.uint8); frame[:]=bg
    fps=60; dur=19
    def off(t):
        e=lambda u:u*u*(3-2*u)
        if t<1: return 0
        if t<9: return cyc*e((t-1)/8)
        if t<10: return cyc
        if t<18: return cyc*(1-e((t-10)/8))
        return 0
    base=0
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(fps),'-i','-','-c:v','libx264','-crf','12','-preset','slow','-profile:v','high','-level:v','5.2','-x264-params','ref=4:keyint=60','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-pix_fmt','yuv420p','-movflags','+faststart',f'tmp-{k}.mp4'],stdin=subprocess.PIPE)
    for i in range(fps*dur):
        o=base+off(i/fps); oi=int(math.floor(o)); fr=o-oi
        a=S[oi:oi+winh].astype(np.float32); b=S[oi+1:oi+1+winh].astype(np.float32)
        frame[top:top+winh,x0:x0+gw]=(a*(1-fr)+b*fr).astype(np.uint8)
        p.stdin.write(frame.tobytes())
    p.stdin.close(); p.wait()
    import os; os.replace(f'tmp-{k}.mp4',f'SORA-social-grid-scroll-{k}-4K.mp4')
print(tw,th,x0)
