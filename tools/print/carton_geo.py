"""Die of the 2-pen carton (same geometry as brand/carton-2pen-construction), in flat coordinates, mm."""
def die():
    top,bot,D,T,DU=39,210,26,13,20;sa,fr,sb,bk,en=12,38,86.5,112.5,161
    cut=(f'M0,{top+6} L{sa},{top} L{sa},{top-DU+6} L{sa+4},{top-DU} L{fr-1},{top-DU} L{fr},{top-4} L{fr},4 Q{fr},0 {fr+4},0 L{sb-4},0 Q{sb},0 {sb},4 L{sb},{top-4} L{sb+1},{top-DU} L{bk-4},{top-DU} L{bk},{top-DU+6} L{bk},{top} L{en},{top} L{en},{bot} L{bk},{bot} '
         f'L{bk},{bot+DU-6} L{bk-4},{bot+DU} L{sb+1},{bot+DU} L{sb},{bot+4} L{sb},245 Q{sb},249 {sb-4},249 L{fr+4},249 Q{fr},249 {fr},245 L{fr},{bot+4} L{fr-1},{bot+DU} L{sa+4},{bot+DU} L{sa},{bot+DU-6} L{sa},{bot} L0,{bot-6} Z')
    o=[f'<path d="{cut}" fill="none" stroke="die" stroke-width="0.25" stroke-linejoin="round"/>']
    L=lambda a,b,c,d:o.append(f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="crease" stroke-width="0.25" stroke-dasharray="2 1.2"/>')
    for x in (sa,fr,sb,bk): L(x,top,x,bot)
    for y in (top,bot): L(sa,y,bk,y)
    L(fr,top-D,sb,top-D);L(fr,bot+D,sb,bot+D)
    return ''.join(o)
def notes(t,braille=False):
    o=[]
    def box(x,y,w,h,lines,rot=False):
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="note" stroke-width="0.2" stroke-dasharray="0.8 0.6"/>')
        g=f'translate({x+w/2},{y+h/2})'+(' rotate(-90)' if rot else '')
        n=len(lines);o.append(f'<g transform="{g}">'+''.join(t(s,600,1.9,0,(i-(n-1)/2)*2.4+0.6,'note',anchor='middle')[0] for i,s in enumerate(lines))+'</g>')
    box(88.5,43.5,22,50,[],True)
    o.append(t('serial label 50 x 22,',600,1.6,99.5,95.0,'note',anchor='middle')[0]+t('no ink or varnish under it',600,1.6,99.5,96.7,'note',anchor='middle')[0])
    box(88.5,97,22,38,['EAN-13 area, 22 x 38','needs a GTIN from GS1'],True)
    box(128.75,39,16,10,['seal']);box(54.25,13,16,10,['seal']);box(128.75,200,16,10,['seal']);box(54.25,226,16,10,['seal'])
    o.append(f'<g transform="translate(6.5,124) rotate(-90)">'+t('glue flap: no ink, no varnish',600,2.2,0,0,'note',anchor='middle')[0]+'</g>')
    if braille: o.append(f'<g transform="translate(6.5,174) rotate(-90)">'+t('Braille, embossed: yezret 30 mg/3 ml',600,2.2,0,0,'note',anchor='middle')[0]+'</g>')
    return ''.join(o)
