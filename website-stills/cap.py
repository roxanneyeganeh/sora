import asyncio,threading,http.server,functools
F='/tmp/fonts/node_modules/'
FONTS={'it.woff2':F+'@fontsource-variable/inter-tight/files/inter-tight-latin-wght-normal.woff2','ws4.woff2':F+'@fontsource/work-sans/files/work-sans-latin-400-normal.woff2','ws5.woff2':F+'@fontsource/work-sans/files/work-sans-latin-500-normal.woff2','pm.woff2':F+'@fontsource/ibm-plex-mono/files/ibm-plex-mono-latin-400-normal.woff2'}
CSS='''@font-face{font-family:'Inter Tight';font-weight:100 900;src:url(https://fonts.gstatic.com/l/it.woff2) format('woff2')}
@font-face{font-family:'Work Sans';font-weight:400;src:url(https://fonts.gstatic.com/l/ws4.woff2) format('woff2')}
@font-face{font-family:'Work Sans';font-weight:500;src:url(https://fonts.gstatic.com/l/ws5.woff2) format('woff2')}
@font-face{font-family:'IBM Plex Mono';font-weight:400 500;src:url(https://fonts.gstatic.com/l/pm.woff2) format('woff2')}'''
JS={'lenis.min.js':'/tmp/libs/node_modules/lenis/dist/lenis.min.js','gsap.min.js':'/tmp/libs/node_modules/gsap/dist/gsap.min.js','ScrollTrigger.min.js':'/tmp/libs/node_modules/gsap/dist/ScrollTrigger.min.js'}
H=functools.partial(http.server.SimpleHTTPRequestHandler,directory='/home/claude/site');H.log_message=lambda *a:None
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8931),H);srv.handle_error=lambda *a:None;threading.Thread(target=srv.serve_forever,daemon=True).start()
async def route(r):
  u=r.request.url;n=u.split('/')[-1].split('?')[0]
  if 'fonts.googleapis.com' in u: return await r.fulfill(body=CSS,content_type='text/css')
  if 'fonts.gstatic.com/l/' in u: return await r.fulfill(path=FONTS[n],content_type='font/woff2')
  if n in JS: return await r.fulfill(path=JS[n],content_type='application/javascript')
  if u.startswith('http://127.0.0.1'): return await r.continue_()
  return await r.abort()
from playwright.async_api import async_playwright
OUT='/home/claude/stills/'
async def shoot(b,dev,w,h,mobile):
  ctx=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=2,is_mobile=mobile,has_touch=mobile)
  await ctx.route('**/*',route)
  await ctx.add_init_script("if(!sessionStorage.getItem('c')){localStorage.clear();sessionStorage.setItem('c',1)};addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.textContent='.fxsw,.cur,.vp{display:none!important}';document.head.appendChild(s)})")
  pg=await ctx.new_page();n=0
  async def snap(name):
    nonlocal n;n+=1;await pg.screenshot(path=f'{OUT}{dev}-{n:02d}-{name}.png')
  async def centre(js):
    for _ in range(8):
      d=await pg.evaluate("(()=>{const r=("+js+").getBoundingClientRect();return r.top-Math.max(0,(innerHeight-r.height)/2)})()")
      if abs(d)<12: break
      await pg.evaluate(f"window.scrollBy(0,{d})");await pg.wait_for_timeout(1600)
  await pg.goto('http://127.0.0.1:8931/index.html',wait_until='load');await pg.wait_for_timeout(5000);await snap('home-hero')
  for sel,nm in [("document.querySelectorAll('.boxshot')[0]",'night'),("document.querySelector('.intro')",'intro'),("document.querySelector('.spec')",'drawings'),("document.querySelectorAll('.boxshot')[1]",'golden'),("document.querySelector('.filmwrap .film')",'film')]:
    try: await centre(sel);await pg.wait_for_timeout(1500);await snap('home-'+nm)
    except Exception as e: print(nm,e)
  await pg.evaluate("window.scrollTo(0,document.documentElement.scrollHeight)");await pg.wait_for_timeout(2500);await snap('home-footer')
  await pg.goto('http://127.0.0.1:8931/12-shop.html',wait_until='load');await pg.wait_for_timeout(2500);await snap('shop')
  await pg.goto('http://127.0.0.1:8931/12-product.html#moss-hour',wait_until='load');await pg.wait_for_timeout(2500);await snap('product')
  await ctx.close()
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required'])
    await shoot(b,'desktop',1440,900,False);await shoot(b,'mobile',390,844,True)
    await b.close()
asyncio.run(main())
