"""Attach the unregistered cooler to the browser, outside the installed master."""
import json,sys,zlib,base64
from pathlib import Path
import numpy as np
here=Path(__file__).resolve().parent
root=here.parents[1]
sys.path.insert(0,str(here.parent/'master'))
from webmesh import split_creases
catalog={r['id']:r['number'] for r in map(json.loads,(root/'bom/1.jsonl').read_text(encoding='utf8').splitlines())}
data=json.loads((here/'cooler.json').read_text())
rows=[];chunks=[]
for k,(name,row,col,offset,group) in data.items():
    with np.load(root/'build'/'ga'/(k+'.npz')) as mesh:
        v,f=split_creases(mesh['v'],mesh['f'])
    low=v.min(0)
    span=np.ptp(v,axis=0)
    assert span.min()>0
    wide=len(v)>65535
    pos=np.rint((v-low)*65535/span).astype('<u2')
    payload=pos.tobytes()+np.asarray(f,dtype='<u4' if wide else '<u2').tobytes()
    chunks.append(base64.b64encode(zlib.compress(payload,6)).decode())
    dx=(low[0]+span[0]/2+37.5)*1.3
    if k.startswith('CoolSeal'):dx=125
    rows.append(dict(key=k,name=name,row=row,number=catalog[row],color=col,offset=[dx,0,40 if 'Foam' in k else 0],
                     group=group,base=False,scan=False,category='image reference CAD',evidence='cad/ga/README.md',
                     size=span.round(1).tolist(),lo=low.tolist(),span=span.tolist(),faces=len(f),count=len(v),wide=wide))
def compact(v):return json.dumps(v,separators=(',',':'))
(root/'viewer/cooler.js').write_text('catalog.push(...'+compact(rows)+');\nchunks.push(...'+compact(chunks)+');\n',encoding='utf8')
