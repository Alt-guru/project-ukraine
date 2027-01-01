"""Serial label 50 x 22 mm, same geometry as assets/labels.js, with outlined text."""
from paths import HERE,ROOT
import qrcode, barcode
from carton import t
X=0.254
from barcode.charsets.code128 import CODES,B,START_CODES,STOP
def c128(text):            # set B only: automatic set switching mis-encodes codes that start with 99
    v=[START_CODES['B']]+[B[c] for c in text];v.append((v[0]+sum(i*x for i,x in enumerate(v[1:],1)))%103)
    return ''.join(CODES[x] for x in v)+STOP+'11'
def runs(bits,x,y,m,h):
    o=[];i=0
    while i<len(bits):
        if bits[i]!='1': i+=1;continue
        j=i
        while j+1<len(bits) and bits[j+1]=='1': j+=1
        o.append(f'M{x+i*m:.3f} {y:.3f}h{(j-i+1)*m:.3f}v{h:.3f}h{-(j-i+1)*m:.3f}z');i=j+1
    return ''.join(o)
def label(code,no='',lot='',exp='',ink='#000000'):
    q=qrcode.QRCode(border=0,error_correction=qrcode.constants.ERROR_CORRECT_M);q.add_data(f'https://yezret.eu/verify?code={code}');q.make()
    M=q.get_matrix();n=len(M);c=11.6/n
    d=''.join(runs(['1' if v else '0' for v in row],2,1.4+i*c,c,c) for i,row in enumerate(M))
    bits=c128(code); d+=runs(bits,(50-len(bits)*X)/2,14.8,X,5.6)
    o=[f'<path d="{d}" fill="{ink}"/>',t(f'{code[:4]}-{code[4:8]}-{code[8:]}',700,3.5,16.6,4.5,ink,0.02)[0],t('yezret.eu/verify',500,2.1,16.6,7.7,ink)[0],t(no,500,2.1,48,7.7,ink,anchor='end')[0] if no else '']
    for l,v,x,w in (('LOT',lot,16.6,10),('EXP',exp,34,8.2)):
        o.append(t(l,600,2.3,x,11.6,ink)[0]); o.append(t(v,700,2.5,x+5.6,11.6,ink)[0] if v else f'<rect x="{x+5.6}" y="11.9" width="{w}" height="0.12" fill="{ink}"/>')
    return ''.join(o)
def ean(g,sample=False,ink='#000000'):   # EAN-13 label 38 x 22 mm at 80 %: 0.264 mm module, 29.8 mm with quiet zones
    full=barcode.get('ean13',g[:12]).get_fullcode()
    if len(g)!=13 or full!=g: raise ValueError('GTIN must be 13 digits with the right check digit')
    bits=barcode.get('ean13',g).build()[0].replace('G','1');m=0.264
    x=(38-113*m)/2+11*m;guard=set(range(3))|set(range(45,50))|set(range(92,95))
    d=''.join(f'M{x+i*m:.3f} 1.2h{m}v{18.6 if i in guard else 17.2}h{-m}z' for i,b in enumerate(bits) if b=='1')
    o=[f'<path d="{d}" fill="{ink}"/>',t(g[0],600,2.7,x-1.9,20.9,ink,anchor='middle')[0]]
    for k in range(6):
        o.append(t(g[1+k],600,2.7,x+(3+7*k+3.5)*m,20.9,ink,anchor='middle')[0]+t(g[7+k],600,2.7,x+(50+7*k+3.5)*m,20.9,ink,anchor='middle')[0])
    if sample: o.append(f'<g transform="translate(36.6,10) rotate(-90)">'+t('SAMPLE',700,2,0,0,'#e0103a',anchor='middle')[0]+'</g>')
    return ''.join(o)
