import sys,csv,os
from paths import HERE,ROOT
import carton as K, seriallabel as S, carton_geo as G
from pdfart import Doc
from carton import t
OUT=ROOT+'brand/print/';os.makedirs(OUT,exist_ok=True)
what=sys.argv[1]
def carton(lang,proof):
    K.lang=lang;K.PRINT=not proof;L=K.T[lang]
    K.SAMPLE_LABEL=S.label('RT7K4M2Q9XPL','SAMPLE') if proof else ''
    d=Doc(OUT+f'carton-{lang}-{"proof" if proof else "artwork"}.pdf',f'Yezret carton, 2 pens, {lang.upper()}',161,249,bleed=3,margin=7)
    top=39;xs=[12,38,86.5,112.5];o=[]
    # stripe bleed: 3 mm over the cut edges, 1 mm over creases so no white shows after folding
    for i,(x,w) in enumerate(((12,26),(38,48.5),(86.5,26),(112.5,48.5))):
        l,r=(x-1 if i==0 else x),(x+w+(3 if i==3 else 0))
        up=3 if i==3 else 1
        o.append(f'<rect x="{l}" y="{top-up}" width="{x+w/3-l}" height="{up+2.2}" fill="{K.BLUE}"/><rect x="{x+w/3}" y="{top-up}" width="{w/3}" height="{up+2.2}" fill="{K.MINT}"/><rect x="{x+2*w/3}" y="{top-up}" width="{r-(x+2*w/3)}" height="{up+2.2}" fill="{K.RED}"/>')
    b,y=K.back(xs[3],L);assert y<=160.5,y
    o.append(f'<g transform="translate(0,{top})">{K.side_brand(xs[0],L)}{K.front(xs[1],L)}{K.side_codes(xs[2],L)}{b}</g>')
    o.append(K.flap_art(xs[1],top-26,L,9.8,22.9)+K.flap_art(xs[1],top+171,L,1.6,14.8))
    d.add(''.join(o))
    d.overprint();d.add(G.die())
    if proof: d.add(G.notes(t))
    d.save()
def label(lang):
    import label as P
    d=Doc(OUT+f'pen-label-{lang}.pdf',f'Yezret pen label {lang.upper()}, 44 x 52 mm',44,52,bleed=2,margin=5)
    d.add(P.fragment(lang,bleed=2));d.overprint();d.add(f'<rect x="0" y="0" width="44" height="52" rx="1.5" fill="none" stroke="die" stroke-width="0.25"/>');d.save()
def seal():
    d=Doc(OUT+'tamper-seal.pdf','Yezret tamper seal, 16 x 20 mm',16,20,bleed=2,margin=5)
    m,_=K.mark([K.BLUE,K.MINT,K.RED],size=5.4,sw=0.17,gap=0.085,h=0.72)
    o=[f'<g transform="translate(5.3,1.5)">{m}</g>']
    o.append(''.join(f'<rect x="{x}" y="9.85" width="1.1" height="0.3" fill="{K.RED}"/>' for x in (0.4,2.4,4.4,6.4,8.4,10.4,12.4,14.4)))
    for i,s in enumerate(('Do not use if broken','Не використовувати,','якщо пошкоджено','Nie używać, jeśli','naruszona')): o.append(t(s,600,1.45,8,12.3+i*1.65,K.INK,anchor='middle')[0])
    d.add(''.join(o));d.overprint();d.add('<rect x="0" y="0" width="16" height="20" rx="1.5" fill="none" stroke="die" stroke-width="0.25"/>');d.save()
def serials(src,out):      # src: the CSV of a roll from the portal (yezret-R0001.csv)
    import re
    roll=re.search(r'R\d{4,}',src).group(0)
    rows=[r for r in csv.DictReader(open(src,encoding='utf-8-sig')) if r.get('status')!='void']
    d=Doc(out,f'Yezret serial labels {roll}, 50 x 22 mm',50,22)
    for i,r in enumerate(rows):
        if i: d.next()
        d.add(S.label(r['code'],f"{roll} · {int(r['no']):05d}",r.get('batch') or '',r.get('expiry') or ''))
    d.save()
if what=='carton': carton(sys.argv[2],sys.argv[3]=='proof')
elif what=='label': label(sys.argv[2])
elif what=='seal': seal()
elif what=='serials': serials(sys.argv[2],sys.argv[3])
