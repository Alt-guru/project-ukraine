"""Turns the raw renders into the site and brand files. Usage: export.py <render folder> <part> ...
Parts: top capped dial studio anim"""
import sys,glob,os,json
import numpy as np
from PIL import Image
R=sys.argv[1];ROOT=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../..')+'/';A=ROOT+'assets/img/'
def onwhite(i,alpha=None):
    o=Image.new('RGB',i.size,'white');o.paste(i,(0,0),i if alpha is None else alpha);return o
def gain(i,g): return Image.fromarray((np.array(i).astype(float)*g).clip(0,255).round().astype(np.uint8))
def clean(i,edge=0,bottom=0):
    """drop the faint alpha noise of the shadow plane and fade the shadow before the picture ends"""
    a=np.array(i).astype(float);al=a[...,3];h,w=al.shape
    al=np.where(al<200,np.clip((al-5)*1.02,0,255),al)
    soft=al<200
    f=np.ones((h,w))
    if bottom: f*=np.clip((h-1-np.arange(h))/bottom,0,1)[:,None]
    if edge: f*=(np.clip(np.arange(w)/edge,0,1)*np.clip((w-1-np.arange(w))/edge,0,1))[None]
    a[...,3]=np.where(soft,al*f,al);return Image.fromarray(a.round().astype(np.uint8))
for part in sys.argv[2:]:
    if part=='top':
        for l in('en','uk'): onwhite(Image.open(f'{R}/top-{l}.png')).resize((1620,383),Image.LANCZOS).save(ROOT+f'tools/print/img/pen-top-{l}.png',optimize=True)
    if part=='capped':
        for n in('capped','uncapped'): Image.open(f'{R}/{n}.png').save(ROOT+f'brand/pen-render-{n}.png',optimize=True)
        i=Image.open(f'{R}/capped.png');b=i.getchannel('A').point(lambda v:255*(v>8)).getbbox();i=i.crop(b);w=916
        i.resize((w,round(i.height*w/i.width)),Image.LANCZOS).save(A+'pen-en.webp',quality=88,method=6);print('pen-en',w,round(i.height*w/i.width))
    if part=='dial': gain(Image.open(f'{R}/dial.png').convert('RGB'),1.27).save(A+'dial.webp',quality=86,method=6)
    if part=='studio':
        a=clean(Image.open(f'{R}/studio.png'),60,60);M=np.array(Image.open(f'{R}/studio-mirror.png')).astype(float)
        yy=np.where(np.array(a)[...,3]>250)[0].max();M[...,3]*=.22*np.clip(1-(np.arange(M.shape[0])-yy+40)/170,0,1)[:,None]
        o=onwhite(Image.fromarray(M.astype(np.uint8))).convert('RGBA');o.alpha_composite(a);gain(o.convert('RGB'),1.03).save(A+'box-studio-en.webp',quality=90,method=6)
    if part=='anim':
        D=A+'pen-anim/';os.makedirs(D+'s',exist_ok=True);n=0
        for f in sorted(glob.glob(f'{R}/f0*.png')):
            o=onwhite(clean(Image.open(f),40,110));b=os.path.basename(f)[1:4]
            o.save(D+b+'.webp',quality=82,method=6);o.resize((960,181),Image.LANCZOS).save(D+'s/'+b+'.webp',quality=82,method=6);n+=1
        o.save(A+'exploded.webp',quality=88,method=6);print(n,'frames',open(f'{R}/labels.json').read())
