"""Builds index.html and porsche-light.html: every photo is embedded as base64 WebP, so each page is one self-contained file.

Model photos come from src/photos/studio/<key>.webp when present: real Wikimedia Commons photos with the
background removed (rembg) and a soft studio shadow, on a transparent canvas, so they sit on light and dark themes.
"""
import base64,json,io,os
from PIL import Image,ImageFilter
SRC=os.path.dirname(os.path.abspath(__file__))+'/'
OUT=os.path.dirname(SRC.rstrip('/'))+'/'
meta=json.load(open(SRC+'photos/meta.json'))

def b64(im,q):
    b=io.BytesIO(); im.save(b,'WEBP',quality=q,method=6); return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()

def load(k):
    st=SRC+f'photos/studio/{k}.webp'
    if os.path.exists(st): return Image.open(st).convert('RGBA'),True
    return Image.open(SRC+f'photos/{k}.jpg').convert('RGB'),False

blur={};m={}
for k,v in meta.items():
    im,studio=load(k)
    sm=im.copy();sm.thumbnail((320,320))
    if studio:  # flatten on a neutral tone for the (optional) soft backdrop
        bg=Image.new('RGBA',sm.size,(200,205,210,255));bg.alpha_composite(sm);sm=bg
    blur[k]=b64(sm.convert('RGB').filter(ImageFilter.GaussianBlur(4)),70)
    m[k]={'file':v['file'],'author':v['author'].split(' This file')[0],'license':v['license'],'ar':round(im.width/im.height,4),'studio':studio}

tpl=open(SRC+'template.html',encoding='utf8').read()
for name,maxw,q in [('index.html',None,76),('porsche-light.html',1100,64)]:
    img={}
    for k in meta:
        im,studio=load(k)
        if maxw and k!='home': im.thumbnail((maxw,maxw))
        img[k]=b64(im,80 if k=='home' else q)
    t=tpl.replace('/*__IMG__*/','const IMG='+json.dumps(img)+';').replace('/*__IMGB__*/','const IMGB='+json.dumps(blur)+';').replace('/*__META__*/','const META='+json.dumps(m,ensure_ascii=False)+';')
    open(OUT+name,'w',encoding='utf8').write(t); print(name,round(len(t)/1e6,2),'MB')
