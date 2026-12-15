import asyncio, subprocess, math, os
from playwright.async_api import async_playwright
FPS=60; DUR=13.0; N=int(FPS*DUR)
def ease(t): return t*t*(3-2*t)
def path(pts,t):
    # pts: list of (time, x, y); smooth interpolation between keyframes
    for (t0,x0,y0),(t1,x1,y1) in zip(pts,pts[1:]):
        if t0<=t<=t1:
            u=ease((t-t0)/(t1-t0)) if t1>t0 else 1
            return x0+(x1-x0)*u, y0+(y1-y0)*u
    return pts[-1][1],pts[-1][2]
async def main():
    async with async_playwright() as pw:
        br=await pw.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg=await br.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2)
        await pg.goto('file:///home/claude/carousel/logovid/logo.html'); await pg.wait_for_timeout(500)
        L,T,W,H=await pg.evaluate('logoBox()')
        cx,cy=L+W/2,T+H/2
        pts=[(0,1180,1150),(0.8,1180,1150),
             (2.0,cx+40,cy+150),(3.0,cx-140,cy-80),(4.0,cx+120,cy-200),(4.6,cx+60,cy+40),(5.4,1150,cy+340),   # hover 1
             (6.2,1150,cy+340),(7.2,cx-170,cy+230),(8.2,cx+10,cy-60),(9.0,cx-120,cy-230),(9.6,-80,cy-380),    # hover 2
             (10.2,-80,cy-380),(11.0,cx-30,cy-10),(12.2,cx+20,cy+30),(13.0,cx+20,cy+30)]                      # hover 3, rests
        ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','slow','-crf','14','-profile:v','high','-level:v','5.2','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart','tmp.mp4'],stdin=subprocess.PIPE)
        for i in range(N):
            x,y=path(pts,i/FPS)
            await pg.evaluate(f'step({x},{y})')
            ff.stdin.write(await pg.screenshot(type='jpeg',quality=95))
        ff.stdin.close(); ff.wait(); await br.close()
    os.replace('tmp.mp4','/home/claude/deliverables/SORA-carousel-logo-hover-4x5.mp4')
asyncio.run(main())
