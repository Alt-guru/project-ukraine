from paths import HERE,ROOT
import carton as K, seriallabel as S
B=ROOT+'brand/'
for l in('en','uk'):
    K.lang=l;K.SAMPLE_LABEL=S.label('RT7K4M2Q9XPL','SAMPLE');w,h,b=K.dieline(K.T[l])
    open(B+f'carton-dieline-{l}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-6 -6 {w+12} {h+12}" width="{w+12}mm" height="{h+12}mm"><defs><linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff"/></linearGradient></defs><rect x="-6" y="-6" width="{w+12}" height="{h+12}" fill="#fafafa"/>{b}</svg>\n')
K.lang='en';K.SAMPLE_LABEL=S.label('RT7K4M2Q9XPL','R0000 · 00001','DEMO','09/2028')
open(ROOT+'private/codes-panel.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 26 62" width="26mm" height="62mm"><rect width="26" height="62" fill="#fff"/>{K.side_codes(0,K.T["en"])}</svg>')
