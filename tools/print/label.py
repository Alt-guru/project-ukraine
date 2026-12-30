from paths import HERE,ROOT
from triq2 import mark
from board import word
import qrcode
# Pen label for the Maggic 3 mL pen body (Ø18.50, circumference 58.1 mm).
# W = 44 mm along the pen, H = 52 mm around it; y 13-39 is the front band, centred on the dose-window line.
F='manrope-'
BLUE,MINT,RED,INK,MUTE,NAVY='#2f6fd0','#17b897','#e0103a','#1d1d1f','#5f6368','#1b3a8a'
T={'uk':dict(name='єзрет',inn='ретатрутид',sol="розчин для ін’єкцій у шприц-ручці",dose='30 мг/3 мл',conc='10 мг/мл',route='Підшкірно. Раз на тиждень.',rx='За рецептом',lot='Серія',exp='Придатний до',multi='Шприц-ручка для багаторазового дозування',store='Зберігати при 2–8 °C. Не заморожувати.'),
   'en':dict(name='yezret',inn='retatrutide',sol='solution for injection in pre-filled pen',dose='30 mg/3 mL',conc='10 mg/mL',route='Subcutaneous use. Once weekly.',rx='Rx only',lot='Lot',exp='Exp',multi='Multi-dose pre-filled pen',store='Store at 2–8 °C. Do not freeze.')}
def txt(s,wt,size,x,y,fill,track=-0.01,anchor='start'):
    runs=[];cur='';cur_set=None
    for ch in s:
        st='cyrillic' if 0x400<=ord(ch)<0x530 else 'latin'
        if st!=cur_set and cur: runs.append((cur,cur_set));cur=''
        cur+=ch;cur_set=st
    if cur: runs.append((cur,cur_set))
    paths=[];cx=x
    for r,st in runs:
        d,cx=word(r,F+f'{st}-{wt}-normal.woff',size,cx,y,track);paths.append(d)
    w=cx-x;dx=-w if anchor=='end' else (-w/2 if anchor=='middle' else 0)
    return f'<path transform="translate({dx:.3f},0)" d="{" ".join(paths)}" fill="{fill}"/>',w
MAXW=39
def fit(s,wt,size,x,y,fill,maxw=MAXW,**k):      # shrink only if a line would pass the margin
    w=txt(s,wt,size,x,y,fill,**k)[1]
    if w>maxw: size*=maxw/w
    return txt(s,wt,size,x,y,fill,**k)[0],size
SIZE=2.65       # English label: 7.05 Didot points, lower-case x 1.43 mm (EU guideline: 7 points or x of 1.4 mm; lines 3 mm apart)
def fragment(lang,bleed=0):
    if lang=='en': return fragment_en(bleed)
    t=T[lang];W=44;o=[];small=[]
    def add(*a,**k):
        g,z=fit(*a,**k);o.append(g);small.append(z)
    add(t['store'],600,2.1,2.5,5.4,INK)
    add(t['rx'],700,2.2,2.5,9.3,RED)
    y0=13.0
    for i,c in enumerate((BLUE,MINT,RED)):
        l=i*W/3-(bleed if i==0 else 0);r=(i+1)*W/3+(bleed if i==2 else 0);o.append(f'<rect x="{l:.3f}" y="{y0}" width="{r-l:.3f}" height="0.9" fill="{c}"/>')
    g,_=mark([BLUE,MINT,RED],size=8.2,sw=0.17,gap=0.085,h=0.72);o.append(f'<g transform="translate(2.3,{y0+2.4})">{g}</g>')
    d,_=word(t['name'],'nunito-'+('cyrillic' if lang=='uk' else 'latin')+'-800-normal.woff',5.4,11.4,y0+7.8,-0.03)
    o.append(f'<path d="{d}" fill="{NAVY}"/>')
    add(t['inn'],700,2.5,11.7,y0+11.1,INK,maxw=30)
    add(t['sol'],500,2.0,2.5,y0+14.7,INK)
    o.append(f'<rect x="2.5" y="{y0+16.4}" width="20.5" height="5.6" rx="2.8" fill="{BLUE}"/>')
    o.append(txt(t['dose'],700,3.0,12.75,y0+20.3,'#fff',anchor='middle')[0])
    add(t['conc'],700,2.2,25.0,y0+20.1,INK,maxw=16)
    add(t['route'],600,2.1,2.5,y0+25.0,INK)
    o.append(f'<line x1="2.5" y1="39.5" x2="{W-2.5}" y2="39.5" stroke="#d2d2d7" stroke-width="0.15"/>')
    for l,y in ((t['lot'],44.2),(t['exp'],48.6)):
        add(l+':',600,2.0,2.5,y,INK,maxw=14);o.append(f'<line x1="17.5" y1="{y+0.5}" x2="29.5" y2="{y+0.5}" stroke="#9a9aa0" stroke-width="0.12"/>')
    q=qrcode.QRCode(border=0,error_correction=qrcode.constants.ERROR_CORRECT_M);q.add_data('https://yezret.eu/verify');q.make()
    M=q.get_matrix();n=len(M);sz=8.6;c=sz/n;x0=W-2.5-sz;yq=40.9
    o.append('<path d="'+''.join(f'M{x0+j*c:.3f} {yq+i*c:.3f}h{c:.3f}v{c:.3f}h-{c:.3f}z' for i in range(n) for j in range(n) if M[i][j])+f'" fill="{INK}"/>')
    print(lang,'smallest text',round(min(small),2),'mm =',round(min(small)*72/25.4,1),'pt')
    return ''.join(o)
def fragment_en(bleed=0):
    t=T['en'];W=44;o=[]
    def add(s_,wt,x,y,fill=INK,**k):
        g,w=txt(s_,wt,SIZE,x,y,fill,**k);assert w<=MAXW,(s_,w);o.append(g)
    add(t['store'],600,2.5,5.4);add(t['rx'],700,2.5,9.6,RED);add('Once weekly.',600,W-2.5,9.6,anchor='end')
    for i,c in enumerate((BLUE,MINT,RED)):
        l=i*W/3-(bleed if i==0 else 0);r=(i+1)*W/3+(bleed if i==2 else 0);o.append(f'<rect x="{l:.3f}" y="13" width="{r-l:.3f}" height="0.9" fill="{c}"/>')
    g,_=mark([BLUE,MINT,RED],size=8.2,sw=0.17,gap=0.085,h=0.72);o.append(f'<g transform="translate(2.3,14.8)">{g}</g>')
    d,_=word(t['name'],'nunito-latin-800-normal.woff',5.4,11.4,20.1,-0.03);o.append(f'<path d="{d}" fill="{NAVY}"/>')
    add(t['inn'],700,11.7,23.9)
    add('solution for injection',500,2.5,27.6);add('in pre-filled pen',500,2.5,30.7)
    o.append(f'<rect x="2.5" y="32.5" width="20.5" height="5.4" rx="2.7" fill="{BLUE}"/>'+txt(t['dose'],700,3.0,12.75,36.25,'#fff',anchor='middle')[0])
    add(t['conc'],700,25.0,36.1)
    o.append(f'<line x1="2.5" y1="39.4" x2="{W-2.5}" y2="39.4" stroke="#d2d2d7" stroke-width="0.15"/>')
    add('Subcutaneous use.',600,2.5,42.8)
    for l,y in ((t['lot'],46.5),(t['exp'],50.0)):
        add(l+':',600,2.5,y);o.append(f'<line x1="9" y1="{y+0.5}" x2="29.5" y2="{y+0.5}" stroke="#9a9aa0" stroke-width="0.12"/>')
    q=qrcode.QRCode(border=0,error_correction=qrcode.constants.ERROR_CORRECT_M);q.add_data('https://yezret.eu/verify');q.make()
    M=q.get_matrix();n=len(M);sz=8.6;c=sz/n;x0=W-2.5-sz;yq=40.9
    o.append('<path d="'+''.join(f'M{x0+j*c:.3f} {yq+i*c:.3f}h{c:.3f}v{c:.3f}h-{c:.3f}z' for i in range(n) for j in range(n) if M[i][j])+f'" fill="{INK}"/>')
    return ''.join(o)
def label(lang): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 52" width="44mm" height="52mm"><rect width="44" height="52" fill="#fff"/>{fragment(lang)}</svg>\n'
if __name__=='__main__':
  for lang in ('uk','en'):
    open(ROOT+f'brand/pen-label-{lang}.svg','w').write(label(lang))
