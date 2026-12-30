"""Braille for the carton: uncontracted (grade 1) English, Marburg Medium spacing.
Dots per cell as given by liblouis en-ueb-g1 for 'yezret 30 mg/3 ml'."""
TEXT='yezret 30 mg/3 ml'
DOTS={'a':'1','b':'12','c':'14','d':'145','e':'15','f':'124','g':'1245','h':'125','i':'24','j':'245','k':'13','l':'123','m':'134','n':'1345','o':'135',
 'p':'1234','q':'12345','r':'1235','s':'234','t':'2345','u':'136','v':'1236','w':'2456','x':'1346','y':'13456','z':'1356','#':'3456',' ':''}
CELL,LINE,DOT,DIA=6.0,10.0,2.5,1.6       # mm: cell to cell, line to line, dot to dot (centres), dot diameter
def cells(s):
    """[(printed character, dots)] - a number sign goes before every number, the slash takes two cells"""
    out=[];num=False
    for ch in s:
        if ch.isdigit():
            if not num: out.append(('#',DOTS['#']));num=True
            out.append((ch,DOTS['jabcdefghi'[int(ch)]]))
        elif ch=='/': out+=[('/','456'),('','34')];num=False
        else: out.append((ch,DOTS[ch]));num=False
    return out
def width(s=TEXT): return (len(cells(s))-1)*CELL+DOT+DIA
def dots(x,y,s=TEXT,fill='braille'):      # x,y: centre of dot 1 of the first cell
    o=[]
    for i,(_,d) in enumerate(cells(s)):
        for n in d:
            n=int(n);cx=x+i*CELL+(DOT if n>3 else 0);cy=y+((n-1)%3)*DOT
            o.append(f'<rect x="{cx-DIA/2:.3f}" y="{cy-DIA/2:.3f}" width="{DIA}" height="{DIA}" rx="{DIA/2}" fill="{fill}"/>')
    return ''.join(o)
