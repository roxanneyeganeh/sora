from PIL import Image
import os, re, json
I5='/home/claude/ideas5/'; I6='/home/claude/ideas6/'; I7='/home/claude/ideas7/'
n5=open(I5+'names.txt').read().split('\n'); n6=open(I6+'names.txt').read().split('\n'); n7=['Drawn first, Aurore','Drawn first, Brume','Drawn first, Braise','Drawn first, Minuit','Drawn first, both sizes','Drawn first, the box']
src={}
for i,n in enumerate(n5): src[n]=f'{I5}idea-{i+1:02d}.png'
for i,n in enumerate(n6): src[n]=f'{I6}new-{i+1:02d}.png'
for i,n in enumerate(n7): src[n]=f'{I7}new-{i+1:02d}.png'
rim=['Brume','Crépuscule','Braise','Sous-Bois','Minuit']
for i,g in enumerate(rim): src[f'Rim and wick, {g}']=f'{I7}rim-{i+1:02d}.png'
pats=['on black','staggered','one glaze','dense','sizes']
for i,g in enumerate(pats): src[f'Silhouette pattern, {g}']=f'{I7}pat-{i+1:02d}.png'
extra={}
BOXES=[('Terracotta','orange'),('Sous-Bois','moss'),('Brume','lichen'),('Minuit','peat')]
for a,k in BOXES: src[f'The box, both sizes, tall in {a}']=f'/home/claude/tallbox/post-{k}.png'
board=open(I6+'final/names.txt').read().split('\n')
order=[]
for n in board:
    order.append(n)
    if n=='Rim and wick': order+= [f'Rim and wick, {g}' for g in rim]
    if n=='The box': order+=[f'The box, both sizes, tall in {a}' for a,k in BOXES]
    if n=='Silhouette pattern': order+= [f'Silhouette pattern, {g}' for g in pats]
fin=I6+'final'
for f in os.listdir(fin):
    if f.startswith('post-'): os.remove(f'{fin}/{f}')
for f in os.listdir('/home/claude/picker/img'): os.remove('/home/claude/picker/img/'+f)
for i,n in enumerate(order):
    im=Image.open(src[n]); im.save(f'{fin}/post-{i+1:02d}.png'); im.convert('RGB').resize((720,900),Image.LANCZOS).save(f'/home/claude/picker/img/{i+1:02d}.jpg',quality=88)
open(f'{fin}/order.txt','w').write('\n'.join(order))
h=open('/home/claude/picker/index.html').read()
tiles=''.join(f'<button class="t" data-n="{i+1}"><img src="img/{i+1:02d}.jpg" alt=""><span class="cap"><b>{i+1}</b> {n}</span><span class="tick">✓</span></button>' for i,n in enumerate(order))
h=re.sub(r'<div class="g">.*?</div><div class="bar">',f'<div class="g">{tiles}</div><div class="bar">',h,flags=re.S)
open('/home/claude/picker/index.html','w').write(h)
json.dump([{'as':'index.html','path':'/home/claude/picker/index.html'}]+[{'as':f'img/{i:02d}.jpg','path':f'/home/claude/picker/img/{i:02d}.jpg'} for i in range(1,len(order)+1)],open('/tmp/files.json','w'))
print(len(order))
