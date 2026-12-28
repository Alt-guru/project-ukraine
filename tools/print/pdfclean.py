"""Remove the unused, unembedded Helvetica that reportlab always references: print shops reject such files."""
import os
from pypdf import PdfReader,PdfWriter
from pypdf.generic import NameObject,StreamObject
def clean(f):
    w=PdfWriter();src=PdfReader(f)
    for p in src.pages:
        n=p.get_contents().get_data().replace(b'BT /F1 12 Tf 14.4 TL ET',b'')
        assert len(n)>200 and b' Tf' not in n,f
        s=StreamObject();s._data=n
        r=p['/Resources'].get_object();r.pop('/Font',None)
        q=w.add_page(p);q[NameObject('/Contents')]=w._add_object(s.flate_encode())
    w.add_metadata({'/Title':src.metadata.title or '','/Author':'Yezret'})
    w.compress_identical_objects(remove_duplicates=True,remove_unreferenced=True)
    w.write(f+'.tmp');assert len(PdfReader(f+'.tmp').pages)==len(src.pages);os.replace(f+'.tmp',f)
