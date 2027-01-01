import sys,csv,os
from paths import HERE,ROOT
import carton as K, seriallabel as S, carton_geo as G
from pdfart import Doc
from carton import t
OUT=ROOT+'brand/print/';os.makedirs(OUT,exist_ok=True)
what=sys.argv[1]
def carton(lang,proof):
    K.lang=lang;K.BRAILLE_FILL=None;L=K.T[lang]
    K.SAMPLE_LABEL=''
    d=Doc(OUT+f'carton-{lang}-{"proof" if proof else "artwork"}.pdf',f'Yezret carton, 1 pen, {lang.upper()}',161,249,bleed=3,margin=7)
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
    d.overprint()
    if lang=='en': d.add(f'<g transform="translate({xs[0]+13.9},{top+163}) rotate(-90)">{K.braille_row("braille")}</g>')
    d.add(G.die())
    if proof: d.add(G.notes(t,lang=='en'))
    d.save()
def label(lang):
    import label as P
    d=Doc(OUT+f'pen-label-{lang}.pdf',f'Yezret pen label {lang.upper()}, 44 x 52 mm',44,52,bleed=2,margin=5)
    d.add(P.fragment(lang,bleed=2));d.overprint();d.add(f'<rect x="0" y="0" width="44" height="52" rx="1.5" fill="none" stroke="die" stroke-width="0.25"/>');d.save()
def braille():             # one sheet for the maker of the embossing tool, 1:1
    B=K.B;cs=B.cells(B.TEXT);W,x0,y0=150,16,52;o=[]
    say=lambda s,x,y,sz=2.8,wt=500,c=K.INK,**k:o.append(t(s,wt,sz,x,y,c,**k)[0])
    say('Yezret carton EN: Braille for embossing',10,14,5,700);say('Scale 1:1. Seen from the printed side; dots are raised towards the reader.',10,20)
    say('Text: '+B.TEXT,10,29,3.6,700);say('English, uncontracted (grade 1), no capitals. A number sign (#) stands before each number; the slash takes two cells.',10,34,2.4)
    for i,(ch,ds) in enumerate(cs):
        cx=x0+i*B.CELL+B.DOT/2
        say({' ':'space'}.get(ch,ch or '(/)'),cx,y0+11,1.7 if ch==' ' else 3.2,600,anchor='middle')
        say('-'.join(ds) or '-',cx,y0+14.5,1.35,500,K.MUTE,anchor='middle')
    for i,(a,b) in enumerate((('Spacing standard','Marburg Medium'),('Dot to dot in a cell, centres','2.5 mm'),('Cell to cell, centres','6.0 mm (12.0 mm across a space)'),
        ('Dot diameter at the base','1.6 mm (range 1.3 to 1.6)'),('Dot height, target','0.20 mm; agree the tolerance with the printer (ISO 17351)'),('Cells and total length',f'{len(cs)} cells, {B.width():.1f} mm'),
        ('Position','left side panel, reads along the panel like the print next to it'),('In the artwork PDF','spot colour "Braille", set to overprint: a tool layer, do not print as ink'))):
        say(a,10,79+i*5.2,2.6,700);say(b,62,79+i*5.2,2.6)
    say('Have a Braille reader check an embossed sample before the full run.',10,124,2.6,700,K.RED)
    d=Doc(OUT+'braille-en-spec.pdf','Yezret carton EN, Braille specification',W,130,margin=0)
    d.add(''.join(o));d.overprint();d.add(B.dots(x0,y0));d.save()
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
def sticker(name,title,w,h,art):        # one label with its die, 1:1
    d=Doc(OUT+name,title,w,h,bleed=0,margin=5);d.add(art);d.overprint()
    d.add(f'<rect x="0" y="0" width="{w}" height="{h}" rx="1.5" fill="none" stroke="die" stroke-width="0.25"/>');d.save()
def ean(gtin):                          # no GTIN yet: a sample with a number from the GS1 in-house range
    sample=not gtin
    sticker('ean-label-SAMPLE.pdf' if sample else 'ean-label.pdf','Yezret EAN-13 label, 38 x 22 mm'+(', SAMPLE' if sample else ''),38,22,S.ean(gtin or '2000000000008',sample))
if what=='carton': carton(sys.argv[2],sys.argv[3]=='proof')
elif what=='label': label(sys.argv[2])
elif what=='seal': seal()
elif what=='ean': ean(sys.argv[2] if len(sys.argv)>2 else None)
elif what=='verify-sample': sticker('verify-label-SAMPLE.pdf','Yezret verify label, 50 x 22 mm, SAMPLE',50,22,S.label('RT7K4M2Q9XPL','SAMPLE'))
elif what=='braille': braille()
elif what=='serials': serials(sys.argv[2],sys.argv[3])
