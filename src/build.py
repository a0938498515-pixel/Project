import base64,json,io
from PIL import Image,ImageFilter
import os
SRC=os.path.dirname(os.path.abspath(__file__))+'/'
OUT=os.path.dirname(SRC.rstrip('/'))+'/'
meta=json.load(open(SRC+'photos/meta.json'))
def b64(im,q):
    # WebP: ~30% smaller than JPEG at the same visual quality (supported by all current browsers)
    b=io.BytesIO(); im.save(b,'WEBP',quality=q,method=6); return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
blur={}
for k in meta:
    im=Image.open(SRC+f'photos/{k}.jpg').convert('RGB'); im.thumbnail((320,320)); blur[k]=b64(im.filter(ImageFilter.GaussianBlur(4)),70)
m={k:{'file':v['file'],'author':v['author'].split(' This file')[0],'license':v['license'],'ar':round((lambda im:im.width/im.height)(Image.open(SRC+f'photos/{k}.jpg')),4)} for k,v in meta.items()}
tpl=open(SRC+'template.html',encoding='utf8').read()
for name,maxw,q in [('index.html',None,74),('porsche-light.html',1100,62)]:
    img={}
    for k in meta:
        im=Image.open(SRC+f'photos/{k}.jpg').convert('RGB')
        if maxw and k!='home': im.thumbnail((maxw,maxw))
        img[k]=b64(im,80 if k=='home' else q)
    t=tpl.replace('/*__IMG__*/','const IMG='+json.dumps(img)+';').replace('/*__IMGB__*/','const IMGB='+json.dumps(blur)+';').replace('/*__META__*/','const META='+json.dumps(m,ensure_ascii=False)+';')
    open(OUT+name,'w',encoding='utf8').write(t); print(name,round(len(t)/1e6,2),'MB')
