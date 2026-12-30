"""Textures for pen.py: the printed label at 40 px/mm and the number drum seen in the dose window.
Usage: textures.py <out folder> (needs node + playwright for the label SVG)."""
import sys,os
from PIL import Image,ImageDraw,ImageFont
out=sys.argv[1];os.makedirs(out,exist_ok=True)
K=80;w,h=int(6.5*K),int(13*K);im=Image.new('RGB',(w,h),(238,238,234));d=ImageDraw.Draw(im)
f=ImageFont.truetype(sys.argv[2],int(4.6*K))
# seen with the knob to the right: "0" at the pointer groove, "2" below it, a tick beside each number and one between
for n,y in (('0',0),('2',3.9),('4',7.8)):
    cy=h/2+y*K;d.text((w*.40,cy),n,font=f,fill=(38,38,40),anchor='mm');d.rectangle((w*.68,cy-.17*K,w*.93,cy+.17*K),fill=(38,38,40))
    d.rectangle((w*.77,cy+1.95*K-.15*K,w*.93,cy+1.95*K+.15*K),fill=(38,38,40))
im.save(out+'/scale.png')
