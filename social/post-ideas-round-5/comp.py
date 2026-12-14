import sys
from PIL import Image, ImageFilter, ImageDraw
sys.argv=sys.argv
col,name=sys.argv[1],sys.argv[2]
import box3d; box3d.render(col,f'tall-{name}.png')
tall=Image.open(f'tall-{name}.png'); s=440/tall.height; tall=tall.resize((int(tall.width*s),440),Image.LANCZOS)
g=Image.open('/home/claude/site/mk/gold-1.jpg').convert('RGB')
sc=g.crop((1080,250,1600,1002)); W,H=sc.size
ext=sc.crop((W-60,0,W,H)).resize((320,H),Image.BICUBIC)
s2=Image.new('RGB',(W+260,H)); s2.paste(sc,(0,0)); s2.paste(ext,(W-60,0))
topx=s2.crop((0,0,s2.width,40)).resize((s2.width,100),Image.BICUBIC)
s3=Image.new('RGB',(s2.width,H+60)); s3.paste(topx,(0,0)); s3.paste(s2.crop((0,40,s2.width,H)),(0,100))
base=832-250+60   # floor line of the real box in scene coords
tx=1172-1080+265; bot=max(y for y in range(tall.height) if tall.getpixel((tall.width//3,y))[3]>128); ty=base-bot
sh=Image.new('L',s3.size,0); d=ImageDraw.Draw(sh)
bx=tx+20; by=base
d.polygon([(bx,by-4),(bx+tall.width-30,by-4),(bx+60,by-150),(bx-120,by-160),(bx-150,by-40)],fill=120)
d.rectangle((bx-50,ty+60,bx+30,by-150),fill=70)
sh=sh.filter(ImageFilter.GaussianBlur(28))
s3=Image.composite(Image.new('RGB',s3.size,(40,28,18)),s3,sh.point(lambda v:int(v*.55)))
# contact shadow
al=tall.split()[3].point(lambda v:255 if v>128 else 0); cs=Image.new('L',s3.size,0); cs.paste(al,(tx,ty+5)); cs=cs.filter(ImageFilter.GaussianBlur(5)).point(lambda v:int(v*.7))
s3=Image.composite(Image.new('RGB',s3.size,(30,20,12)),s3,cs)
s3.paste(tall,(tx,ty),tall)
left=1172-1080; right=tx+tall.width; cx=(left+right)//2
Hh=s3.height; Ww=int(Hh*.8); x=max(0,min(s3.width-Ww,cx-Ww//2))
s3.crop((x,0,x+Ww,Hh)).resize((1080,1350),Image.LANCZOS).save(f'raw-{name}.png')
