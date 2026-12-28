"""Text as outlines: word(text, font file, size, x, baseline, tracking) -> (path data, end x)."""
import functools
from fontTools.ttLib import TTFont as _T
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from pathlib import Path
F=str(Path(__file__).parent/'fonts')+'/'
TTFont=functools.lru_cache(None)(_T)
def word(text,woff,size,x0,base,track=-0.02):
    f=TTFont(F+woff);gs=f.getGlyphSet();cmap=f.getBestCmap();s=size/f["head"].unitsPerEm
    pen=SVGPathPen(gs);x=x0
    for ch in text:
        g=cmap[ord(ch)];gs[g].draw(TransformPen(pen,(s,0,0,-s,x,base)));x+=gs[g].width*s+track*size
    return pen.getCommands(),x
