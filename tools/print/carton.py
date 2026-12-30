import sys,base64,io
import braille as B
from paths import HERE,ROOT
from triq2 import mark
from board import word
import qrcode
F=''
MAN=F+'manrope-{s}-{w}-normal.woff'
NUN=F+'nunito-{s}-800-normal.woff'
BLUE,MINT,RED,NAVY,INK,MUTE,PALE='#2f6fd0','#17b897','#e0103a','#1b3a8a','#1d1d1f','#5f6368','#e8effb'
BACK_TOP=13.0   # the top 11 mm stays free for the tamper seal
SAMPLE_LABEL=''
PRINT=False   # print mode: no sample QR, no placeholder barcode (variable data and GTIN come later)
H,W,D,G,FL=171,48.5,26,12,26   # 2-pen carton: height, front width, side depth, glue flap, tuck flap (inner cavity 48 x 25.5 x 170)
from fontTools.ttLib import TTFont as _TT
_CM={k:set(_TT(HERE+'fonts/'+MAN.format(s=k,w=500)).getBestCmap()) for k in ('latin','latin-ext','cyrillic')}
def subset(ch):
    o=ord(ch)
    for k in ('latin','latin-ext','cyrillic'):
        if o in _CM[k]: return k
    return 'latin'
def runs(s):
    out=[];cur='';cs=None
    for ch in s:
        st=subset(ch)
        if cs and st!=cs: out.append((cur,cs));cur=''
        cur+=ch;cs=st
    if cur: out.append((cur,cs))
    return out
def t(s,wt,size,x,y,fill=INK,track=-0.01,font='man',anchor='start'):
    paths=[];cx=x
    for r,st in runs(s):
        path=(NUN.format(s=st) if font=='nun' else MAN.format(s=st,w=wt))
        d,cx=word(r,path,size,cx,y,track);paths.append(d)
    w=cx-x;dx=-w if anchor=='end' else (-w/2 if anchor=='middle' else 0)
    return f'<path transform="translate({dx:.3f},0)" d="{" ".join(paths)}" fill="{fill}"/>',w
def width(s,wt,size,track=-0.01):
    return t(s,wt,size,0,0,track=track)[1]
def wrap(s,wt,size,x,y,maxw,lh,fill=INK):
    words=s.split(' ');line='';out=[];yy=y
    for w_ in words:
        cand=(line+' '+w_).strip()
        if width(cand,wt,size)>maxw and line:
            out.append(t(line,wt,size,x,yy,fill)[0]);yy+=lh;line=w_
        else: line=cand
    if line: out.append(t(line,wt,size,x,yy,fill)[0]);yy+=lh
    return ''.join(out),yy
T={'uk':dict(brand='єзрет',inn='ретатрутид',sol='розчин для ін’єкцій у шприц-ручці',dose='30 мг/3 мл',conc='(10 мг/мл)',route='для підшкірного введення',
  dial='Дозу визначає лікар. Встановіть її ручкою.',weekly='Раз на тиждень',pack='Кожна шприц-ручка містить 3 мл розчину (30\u00a0мг ретатрутиду).',two='2 шприц-ручки',rx='За рецептом',
  comp='Склад: 1 мл розчину містить 10\u00a0мг ретатрутиду. Допоміжні речовини: див. інструкцію для медичного застосування.',
  store='Зберігати в холодильнику при температурі 2–8\u00a0°C. Не заморожувати. Зберігати шприц-ручку в оригінальній упаковці для захисту від світла.',
  child='Зберігати в недоступному для дітей місці.',read='Перед застосуванням прочитайте інструкцію для медичного застосування.',needles='Голки для шприц-ручки в комплект не входять.',
  mah='Власник реєстраційного посвідчення:',mfr='Виробник:',reg='Р. п. №',lot='Серія:',exp='Придатний до:',sn='SN:',gtin='GTIN:',multi='2 шприц-ручки для багаторазового дозування'),
 'en':dict(brand='yezret',inn='retatrutide',sol='solution for injection in pre-filled pen',dose='30 mg/3 mL',conc='(10 mg/mL)',route='for subcutaneous use',
  dial='Your doctor sets the dose. Dial it with the knob.',weekly='Once weekly',pack='Each pen contains 3 mL of solution (30\u00a0mg retatrutide).',two='2 pre-filled pens',rx='Rx only',
  comp='Composition: 1 mL of solution contains 10\u00a0mg retatrutide. Excipients: see the package leaflet.',
  store='Store in a refrigerator at 2–8\u00a0°C. Do not freeze. Keep the pens in the outer carton to protect from light.',
  child='Keep out of the sight and reach of children.',read='Read the package leaflet before use.',needles='Pen needles are not included.',
  mah='Marketing authorisation holder:',mfr='Manufacturer:',reg='MA No.',lot='Lot:',exp='Exp:',sn='SN:',gtin='GTIN:',multi='2 multi-dose pre-filled pens')}
PEN={l:base64.b64encode(open(f,'rb').read()).decode() for l,f in (('uk',HERE+'img/pen-top-uk.png'),('en',HERE+'img/pen-top-en.png'))}
def logo(x,y,size,brand,lang):
    g,_=mark([BLUE,MINT,RED],size=size,sw=0.17,gap=0.085,h=0.72)
    font='cyrillic' if lang=='uk' else 'latin'
    d,_=word(brand,NUN.format(s=font),size*0.78,x+size*1.02,y+size*0.74,-0.03)
    return f'<g transform="translate({x},{y})">{g}</g><path d="{d}" fill="{NAVY}"/>'
def tag(x,y,w,h,txt,size):
    a,_=t(txt,700,size,x+w/2,y+h/2+size*0.36,'#fff',anchor='middle')
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="{BLUE}"/>'+a
def stripe(x,y,w,h=2.2):
    return f'<rect x="{x}" y="{y}" width="{w/3:.3f}" height="{h}" fill="{BLUE}"/><rect x="{x+w/3:.3f}" y="{y}" width="{w/3:.3f}" height="{h}" fill="{MINT}"/><rect x="{x+2*w/3:.3f}" y="{y}" width="{w/3:.3f}" height="{h}" fill="{RED}"/>'
def front(x0,L):
    o=[stripe(x0,0,W)]
    o.append(logo(x0+4,7,12,L['brand'],lang))
    o.append(t(L['inn'],700,4.6,x0+4,29,INK)[0])
    o.append(wrap(L['sol'],500,2.8,x0+4,34.6,W-8,3.5,MUTE)[0])
    o.append(tag(x0+4,41.5,W-8,10,L['dose'],5.7))
    o.append(t(L['conc'],600,3.0,x0+W/2,56.3,INK,anchor='middle')[0])
    o.append(t(L['route'],500,2.7,x0+W/2,61.2,INK,anchor='middle')[0])
    o.append(f'<rect x="{x0+W/2-15}" y="63.6" width="30" height="5.6" rx="2.8" fill="none" stroke="{NAVY}" stroke-width="0.35"/>'+t(L['two'],700,2.7,x0+W/2,67.4,NAVY,anchor='middle')[0])
    # top of the pen (knob + dose window), vertical, knob up; cropped like a pack illustration
    ph=13.0;pw=ph*1080/255;cx=x0+W/2;top=72.0
    # accurate render, knob on the right in the image -> rotate -90 so the knob is at the top
    o.append(f'<image href="data:image/png;base64,{PEN[lang]}" x="0" y="0" width="{pw:.2f}" height="{ph:.2f}" transform="translate({cx-ph/2:.2f},{top+pw:.2f}) rotate(-90)"/>')
    o.append(f'<rect x="{cx-ph/2-0.5:.2f}" y="{top+pw-6:.2f}" width="{ph+1:.2f}" height="6.5" fill="url(#fade)"/>')
    wy=top+pw*0.53           # dose window centre
    sy=top+pw+2.5            # strip below the pen
    o.append(f'<rect x="{x0+4}" y="{sy:.2f}" width="{W-8}" height="9.6" rx="1.6" fill="{MINT}"/>')
    o.append(wrap(L['dial'],700,2.5,x0+6.5,sy+4.0,W-13,3.2,'#ffffff')[0])
    o.append(f'<path d="M{x0+7:.2f},{sy:.2f} C{x0+7:.2f},{wy+4:.2f} {cx-12:.2f},{wy:.2f} {cx-ph/2-1.8:.2f},{wy:.2f}" fill="none" stroke="{RED}" stroke-width="0.85"/><path d="M{cx-ph/2-0.6:.2f},{wy:.2f} l-2.4,-1.5 l0,3 z" fill="{RED}"/>')
    yb=sy+14
    pw_=width(L['weekly'],700,2.6);o.append(f'<rect x="{x0+4}" y="{yb:.2f}" width="{pw_+5:.2f}" height="6.8" rx="3.4" fill="{NAVY}"/>'+t(L['weekly'],700,2.6,x0+6.5,yb+4.45,'#fff')[0])
    rs=min(2.6,2.6*(W-8-pw_-5-2)/width(L['rx'],700,2.6));o.append(t(L['rx'],700,rs,x0+W-4,yb+4.45,RED,anchor='end')[0])
    blk,ye=wrap(L['pack'],500,2.5,x0+4,yb+11.6,W-8,3.1,INK);o.append(blk)
    print('front ends at',round(ye,1),'of',H)
    return ''.join(o)
BRAILLE_FILL='#b9bcc2'     # grey dots in the brand drawing; None in press files, where they are a spot colour
def braille_row(fill=None): return B.dots(0.8,3.0,fill=fill or BRAILLE_FILL)
def side_brand(x0,L):
    # content runs bottom-to-top
    o=[f'<g transform="translate({x0+D/2+0.9},{H-8}) rotate(-90)">']
    if lang=='en':       # one row of print, the row below it is kept for the Braille
        o.append(logo(0,-11.2,9.5,L['brand'],lang))
        o.append(t(L['inn'],700,3.5,48,-5.6,INK)[0]+t(L['sol'],500,2.5,48,-1.2,MUTE)[0])
        o.append(tag(104,-11.2,54,7.6,L['dose'],4.6)+t(L['multi'],500,2.5,104,-0.3,MUTE)[0])
        o.append(braille_row() if BRAILLE_FILL else '')
        o.append('</g>'+stripe(x0,0,D));return ''.join(o)
    o.append(logo(0,-11,9.5,L['brand'],lang))
    o.append(t(L['inn'],700,3.5,0,4.8,INK)[0])
    o.append(t(L['sol'],500,2.5,0,9.2,MUTE)[0])
    o.append(tag(92,-7.5,58,8.5,L['dose'],4.8))
    o.append(t(L['multi'],500,2.5,92,5.2,MUTE)[0])
    o.append('</g>')
    o.append(stripe(x0,0,D))
    return ''.join(o)
BACK={
 'EN':['Composition: 1 mL contains 10\u00a0mg retatrutide. Excipients: see leaflet.',
       'Store in a refrigerator (2–8\u00a0°C). Do not freeze. Keep the pens in the outer carton to protect from light.',
       'Keep out of the sight and reach of children.','Read the package leaflet before use. Pen needles are not included.'],
 'UA':['Склад: 1 мл розчину містить 10\u00a0мг ретатрутиду. Допоміжні речовини: див. інструкцію.',
       'Зберігати в холодильнику (2–8\u00a0°C). Не заморожувати. Зберігати в оригінальній упаковці для захисту від світла.',
       'Зберігати в недоступному для дітей місці.','Перед застосуванням прочитайте інструкцію. Голки в комплект не входять.'],
 'PL':['Skład: 1 ml roztworu zawiera 10\u00a0mg retatrutydu. Substancje pomocnicze: patrz ulotka.',
       'Przechowywać w lodówce (2–8\u00a0°C). Nie zamrażać. Przechowywać wstrzykiwacze w opakowaniu zewnętrznym w celu ochrony przed światłem.',
       'Lek przechowywać w miejscu niewidocznym i niedostępnym dla dzieci.','Przed użyciem należy zapoznać się z treścią ulotki. Igły nie są dołączone.']}
NAMES={'EN':'yezret · retatrutide','UA':'єзрет · ретатрутид','PL':'yezret · retatrutyd'}
def back(x0,L):
    o=[stripe(x0,0,W)];y=BACK_TOP;fs=2.5;lh=3.0      # EU readability guideline: 7 points, lines 3 mm apart
    for code in ('EN','UA','PL'):
        o.append(f'<rect x="{x0+4}" y="{y-2.7:.2f}" width="7.4" height="3.7" rx="1.85" fill="{NAVY}"/>'+t(code,700,2.2,x0+7.7,y,'#fff',anchor='middle')[0])
        o.append(t(NAMES[code],700,2.5,x0+13,y,INK)[0]);y+=lh+0.5
        for i,line in enumerate(BACK[code]):
            sblk,y=wrap(line,700 if i==2 else 500,fs,x0+4,y,W-8,lh,INK);o.append(sblk);y+=0.15
        y+=1.6
    for lab in ('MAH / Власник РП / Podmiot odp.:','Mfr / Виробник / Wytwórca:','MA No. / Р. п. № / Nr pozwolenia:'):
        o.append(t(lab,600,2.5,x0+4,y,MUTE)[0]);y+=lh
        for _ in range(2 if lab[:2]!='MA ' and not lab.startswith('MA No') else 0): y+=lh
        y+=1.0
    return ''.join(o),y
STICKER=(2,4.5,22,50)     # x,y,w,h in the codes panel: the serial label (50 x 22, turned 90 degrees)
EAN=(2,58,22,38)          # retail barcode area, turned 90 degrees; filled once GS1 gives a GTIN
GTIN=None                 # 13 digits
def ean13(g,x,y):         # 80 % EAN-13 (0.264 mm module), drawn turned 90 degrees with its digits
    import barcode
    assert len(g)==13 and barcode.get('ean13',g[:12]).get_fullcode()==g,'GTIN check digit is wrong'
    bits=barcode.get('ean13',g).build()[0].replace('G','1');m=0.264;h=18.3;o=[]
    for i,b in enumerate(bits):
        if b=='1': o.append(f'M{x+3:.3f} {y+(38-95*m)/2+i*m:.3f}h{h}v{m}h-{h}z')
    return f'<path d="{"".join(o)}" fill="{INK}"/>'+f'<g transform="translate({x+2.6},{y+19}) rotate(-90)">'+t(g[0]+' '+g[1:7]+' '+g[7:],600,2.4,0,0,INK,anchor='middle')[0]+'</g>'
def side_codes(x0,L):
    o=[stripe(x0,0,D)]
    sx,sy,sw,sh=STICKER
    if not PRINT and SAMPLE_LABEL:
        o.append(f'<g transform="translate({x0+sx},{sy+sh}) rotate(-90)">{SAMPLE_LABEL}</g>')
    if GTIN: o.append(ean13(GTIN,x0+EAN[0],EAN[1]))
    o.append(f'<g transform="translate({x0+D/2+2.6},{H-7}) rotate(-90)">'+logo(0,-6,9,L['brand'],lang)+t(L['dose'],700,4.2,38,1.2,BLUE)[0]+'</g>')
    return ''.join(o)
def flap(x0,y0,L,bottom=False):
    # the opening edge (10 mm) stays free for the tamper seal
    ly,dy=(1.6,14.8) if bottom else (9.8,22.9)
    o=[f'<path d="M{x0},{y0+FL} L{x0},{y0+6} Q{x0},{y0} {x0+6},{y0} L{x0+W-6},{y0} Q{x0+W},{y0} {x0+W},{y0+6} L{x0+W},{y0+FL}" fill="#fff" stroke="#9aa0a6" stroke-width="0.25" stroke-dasharray="1.2 0.8"/>' if not bottom else f'<path d="M{x0},{y0} L{x0},{y0+FL-6} Q{x0},{y0+FL} {x0+6},{y0+FL} L{x0+W-6},{y0+FL} Q{x0+W},{y0+FL} {x0+W},{y0+FL-6} L{x0+W},{y0}" fill="#fff" stroke="#9aa0a6" stroke-width="0.25" stroke-dasharray="1.2 0.8"/>']
    return ''.join(o)+flap_art(x0,y0,L,ly,dy)
def flap_art(x0,y0,L,ly,dy):
    return logo(x0+7,y0+ly,9.5,L['brand'],lang)+t(L['dose'],700,4.0,x0+W/2,y0+dy,BLUE,anchor='middle')[0]
def dieline(L):
    xs=[0,G,G+D,G+D+W,G+2*D+W];tot=G+2*D+2*W
    body=[]
    body.append(f'<rect x="0" y="0" width="{G}" height="{H}" fill="#f1f3f4"/>')
    body.append(f'<rect x="{xs[1]}" y="0" width="{tot-G}" height="{H}" fill="#fff"/>')
    body.append(side_brand(xs[1],L));body.append(front(xs[2],L));body.append(side_codes(xs[3],L));_b,_y=back(xs[4],L);print('back text ends at y=',round(_y,1),'mm');body.append(_b)
    for x in xs[1:]+[tot]: body.append(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}" stroke="#9aa0a6" stroke-width="0.25" stroke-dasharray="1.2 0.8"/>')
    body.append(f'<rect x="0" y="0" width="{tot}" height="{H}" fill="none" stroke="#5f6368" stroke-width="0.3"/>')
    full=f'<g transform="translate(0,{FL})">{"".join(body)}</g>'+flap(xs[2],0,L)+f'<g transform="translate(0,{FL+H})">{flap(xs[2],0,L,True)}</g>'
    # bottom flap drawn downward: mirror
    return tot,H+2*FL,full
if __name__=='__main__':
  for lang in ('en',):
      L=T[lang];tw,th,body=dieline(L)
      svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-6 -6 {tw+12} {th+12}" width="{tw+12}mm" height="{th+12}mm"><defs><linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff"/></linearGradient></defs><rect x="-6" y="-6" width="{tw+12}" height="{th+12}" fill="#fafafa"/>{body}</svg>\n'
      open(ROOT+f'brand/carton-dieline-{lang}.svg','w').write(svg)
  print('ok')
