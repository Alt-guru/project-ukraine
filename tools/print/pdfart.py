"""Draw our SVG fragments into press PDFs: exact CMYK per brand colour, K-only text, spot colours for the die."""
import re,io,base64,math
import xml.etree.ElementTree as ET
from reportlab.pdfgen import canvas
from reportlab.lib.colors import CMYKColor, CMYKColorSep
from reportlab.lib.utils import ImageReader
from PIL import Image, ImageCms
from pdfclean import clean
MM=72/25.4
CMYK={'#2f6fd0':(.80,.50,0,0),'#1b3a8a':(1,.80,.10,.10),'#17b897':(.75,0,.50,0),'#e0103a':(0,1,.75,0),'#1d1d1f':(0,0,0,1),'#000000':(0,0,0,1),'#000':(0,0,0,1),
 '#5f6368':(0,0,0,.72),'#6e6e73':(0,0,0,.65),'#d2d2d7':(0,0,0,.18),'#b9bcc2':(0,0,0,.28),'#9a9aa0':(0,0,0,.42),'#ffffff':(0,0,0,0),'#fff':(0,0,0,0)}
SPOT={'die':CMYKColorSep(0,1,0,0,spotName='Dieline'),'crease':CMYKColorSep(1,0,0,0,spotName='Crease'),'braille':CMYKColorSep(.55,.1,0,.25,spotName='Braille'),'note':CMYKColorSep(0,.6,1,0,spotName='Notes')}
def col(c):
    if c in SPOT: return SPOT[c]
    if c.lower() not in CMYK: raise KeyError('no CMYK value for '+c)
    return CMYKColor(*CMYK[c.lower()])
ICC='/usr/share/color/icc/ghostscript/'
_tf=ImageCms.buildTransform(ICC+'srgb.icc',ICC+'default_cmyk.icc','RGB','CMYK',ImageCms.Intent.RELATIVE_COLORIMETRIC,flags=ImageCms.Flags.BLACKPOINTCOMPENSATION)
NUM=re.compile(r'[A-Za-z]|-?\d*\.?\d+(?:e-?\d+)?')
def path(c,d):
    p=c.beginPath();tk=NUM.findall(d);i=0;x=y=sx=sy=0;cmd=None
    def n():
        nonlocal i;v=float(tk[i]);i+=1;return v
    while i<len(tk):
        if tk[i].isalpha(): cmd=tk[i];i+=1
        r=cmd.islower();k=cmd.upper()
        if k=='M': a,b=n(),n();x,y=(x+a,y+b) if r else (a,b);p.moveTo(x,y);sx,sy=x,y;cmd='l' if r else 'L'
        elif k=='L': a,b=n(),n();x,y=(x+a,y+b) if r else (a,b);p.lineTo(x,y)
        elif k=='H': a=n();x=x+a if r else a;p.lineTo(x,y)
        elif k=='V': a=n();y=y+a if r else a;p.lineTo(x,y)
        elif k=='C': v=[n() for _ in range(6)];v=[v[j]+(x if j%2==0 else y) for j in range(6)] if r else v;p.curveTo(*v);x,y=v[4],v[5]
        elif k=='Q':
            v=[n() for _ in range(4)];v=[v[j]+(x if j%2==0 else y) for j in range(4)] if r else v
            p.curveTo(x+2/3*(v[0]-x),y+2/3*(v[1]-y),v[2]+2/3*(v[0]-v[2]),v[3]+2/3*(v[1]-v[3]),v[2],v[3]);x,y=v[2],v[3]
        elif k=='Z': p.close();x,y=sx,sy
        else: raise ValueError('path command '+cmd)
    return p
def tf(c,s):
    for f,a in re.findall(r'(\w+)\(([^)]*)\)',s or ''):
        v=[float(q) for q in re.split(r'[ ,]+',a.strip())]
        if f=='translate': c.translate(v[0],v[1] if len(v)>1 else 0)
        elif f=='rotate':
            if len(v)==3:c.translate(v[1],v[2])
            c.rotate(v[0])
            if len(v)==3:c.translate(-v[1],-v[2])
        else: raise ValueError(f)
def draw(c,e,skip_images=False):
    tag=e.tag.split('}')[-1];g=e.get;c.saveState();tf(c,g('transform'))
    if tag in('svg','g'):
        for k in e: draw(c,k,skip_images)
    elif tag in('path','rect','line'):
        fill,stroke=g('fill','#000000' if tag!='line' else 'none'),g('stroke','none')
        if fill.startswith('url'): c.restoreState();return      # the fade is baked into the picture
        if fill!='none': c.setFillColor(col(fill))
        if stroke!='none':
            c.setStrokeColor(col(stroke));c.setLineWidth(float(g('stroke-width',1)))
            c.setLineCap({'round':1,'square':2}.get(g('stroke-linecap'),0));c.setLineJoin(1 if g('stroke-linejoin')=='round' else 0)
            if g('stroke-dasharray'): c.setDash([float(v) for v in re.split('[ ,]+',g('stroke-dasharray'))])
        f=lambda k:float(g(k,0))
        if tag=='line': c.line(f('x1'),f('y1'),f('x2'),f('y2'))
        elif tag=='path': c.drawPath(path(c,g('d')),stroke=stroke!='none',fill=fill!='none',fillMode=1)
        elif f('rx'): c.roundRect(f('x'),f('y'),f('width'),f('height'),min(f('rx'),f('width')/2,f('height')/2),stroke=stroke!='none',fill=fill!='none')
        else: c.rect(f('x'),f('y'),f('width'),f('height'),stroke=stroke!='none',fill=fill!='none')
    elif tag=='image':
        im=Image.open(io.BytesIO(base64.b64decode(g('href').split(',')[1]))).convert('RGB')
        w,h=float(g('width')),float(g('height'));n=round(im.width*6.5/w)              # fade 6.5 mm at the label end to paper white
        white=Image.new('RGB',im.size,'white');m=Image.new('L',(im.width,1),255);m.putdata([min(255,round(255*max(0,(x-2))/n)) for x in range(im.width)]);im=Image.composite(im,white,m.resize(im.size))
        rgb=im;im=ImageCms.applyTransform(im,_tf)
        px,wp=im.load(),rgb.load()
        for yy in range(im.height):
            for xx in range(im.width):
                if min(wp[xx,yy])>=253: px[xx,yy]=(0,0,0,0)
        c.translate(float(g('x',0)),float(g('y',0))+h);c.scale(1,-1);c.drawInlineImage(im,0,0,w,h)
        print('  picture',im.size,f'{im.width/(w/25.4):.0f} dpi')
    c.restoreState()
def parse(fragment): return ET.fromstring('<svg xmlns:xlink="x">'+fragment+'</svg>')
class Doc:
    def __init__(s,file,title,w,h,bleed=0,margin=0):   # trim w x h in mm; page = trim + bleed + margin
        s.file=file
        s.w,s.h,s.b,s.m=w,h,bleed,margin;s.o=bleed+margin;pw,ph=(w+2*s.o)*MM,(h+2*s.o)*MM
        s.c=canvas.Canvas(file,pagesize=(pw,ph),pageCompression=1,initialFontName='Helvetica');s.c.setTitle(title);s.c.setAuthor('Yezret');s.c.setCreator('')
        s.pw,s.ph=pw,ph;s.begin()
    def begin(s):
        c=s.c;c.setTrimBox((s.o*MM,s.o*MM,s.pw-s.o*MM,s.ph-s.o*MM));c.setBleedBox((s.m*MM,s.m*MM,s.pw-s.m*MM,s.ph-s.m*MM))
        c.saveState();c.translate(0,s.ph);c.scale(MM,-MM);c.translate(s.o,s.o)
    def add(s,frag): draw(s.c,parse(frag))
    def overprint(s,on=True): s.c.setFillOverprint(on);s.c.setStrokeOverprint(on);s.c.setOverprintMask(1 if on else 0)
    def next(s): s.c.restoreState();s.c.showPage();s.begin()
    def save(s): s.c.restoreState();s.c.showPage();s.c.save();clean(s.file)
