"""Convert downloaded originals (raw/) into optimized WebP: <name>.webp (<=1400px) and <name>-sm.webp (<=640px).
Also writes a manifest with dimensions so templates can set width/height (no layout shift)."""
import os, sys, json
from concurrent.futures import ProcessPoolExecutor
from PIL import Image, ImageOps
SRC, DST, MAN = sys.argv[1], sys.argv[2], sys.argv[3]
def conv(rel):
    src=os.path.join(SRC,rel); base=os.path.splitext(rel)[0]
    out=os.path.join(DST,base+'.webp'); outs=os.path.join(DST,base+'-sm.webp')
    try:
        im=Image.open(src); im=ImageOps.exif_transpose(im)
        if im.mode in ('P','LA','RGBA'): im=im.convert('RGBA')
        else: im=im.convert('RGB')
        w,h=im.size
        os.makedirs(os.path.dirname(out),exist_ok=True)
        if not os.path.exists(out):
            a=im.copy(); a.thumbnail((1400,1400*4)); a.save(out,'WEBP',quality=74,method=5)
        if not os.path.exists(outs):
            b=im.copy(); b.thumbnail((640,640*4)); b.save(outs,'WEBP',quality=70,method=5)
        a=Image.open(out); b=Image.open(outs)
        return rel,[a.size[0],a.size[1],b.size[0],b.size[1]]
    except Exception as e:
        return rel,None
files=[os.path.relpath(os.path.join(r,f),SRC) for r,_,fs in os.walk(SRC) for f in fs]
with ProcessPoolExecutor() as ex: res=dict(ex.map(conv,files,chunksize=8))
json.dump({k:v for k,v in res.items() if v},open(MAN,'w'))
print(len(files), sum(1 for v in res.values() if v))
