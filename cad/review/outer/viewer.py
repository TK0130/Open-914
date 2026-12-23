"""Create an offline WebGL review from FreeCAD display meshes."""
import json,base64,zlib
from pathlib import Path
import numpy as np
here=Path(__file__).resolve().parent
build=here.parents[2]/'build'
members=[];buffers=[];rows=[]
root=here.parents[2]
numbers={r['id']:r['number'] for f in (root/'bom').glob('*.jsonl') for r in map(json.loads,f.read_text(encoding='utf-8-sig').splitlines())}
numbers.update({r[0]:r[4] for r in json.loads((root/'bom/supplement.json').read_text(encoding='utf-8-sig'))})
check=json.loads((here/'check.json').read_text())
for r,(key,_,color,pts,faces,offset) in zip(check['parts'],json.loads((build/'Outer-review.json').read_text()),strict=True):
    assert r['key']==key
    blob=np.array(pts,dtype='<f4').tobytes()+np.array(faces,dtype='<u4').tobytes()
    number=numbers[r['bom']]
    rows.append(dict(key=key,module='Flanks' if key[:3] in ('E01','E02','E03') else 'Upper panels',name=r['name'],row=r['bom'],
                     part_number=number,state='Provisional BOM' if key.startswith('Brow') else 'Mirrored study' if key.endswith('L') else 'Photo study',groups=['Outer']))
    members.append(dict(key=key,name=r['name'],row=r['bom'],size=r['size_mm'],color=color,offset=offset,count=len(pts),mesh=len(buffers)))
    buffers.append(base64.b64encode(zlib.compress(blob,6)).decode())
groups={}
for name,title,keys,view,note in [
    ('Outer','Exterior curves',None,[-1.17,-1.68,.94],'Rotate the panels under the reflection stripes to inspect how the shoulders flow into the doors and decks. All dimensions are CAD estimates.'),
    ('Side','Fender, door and quarter',['E01L','E03L','E02L'],[0,-1,.08],'Follow the roll around both wheel openings. The handle aperture is in the door and the adjacent finger pocket is drawn into the quarter.'),
    ('Nose','Front lid and fenders',['E01L','E01R','E05','E07R','E07L','BrowR','BrowL','U01'],[-1,-.57,.6],'Inspect the swept front edge, raised lamp shoulders, cover boundaries and hood crown.'),
    ('Rear','Rear deck and quarters',['B13','B16L','B16R','E08','E02R','E02L'],[1,-.8,.54],'The rear lid turns down over the lamp cutouts. The central opening is reserved for a separate grille.')]:
    groups[name]=dict(title=title,view=view,note=note,members=[m for m in members if not keys or m['key'] in keys])
html=(here/'viewer.html.in').read_text(encoding='utf-8-sig')
for k,v in [('BUFFERS',buffers),('DATA',groups),('ROWS',rows)]:html=html.replace('@'+k+'@',json.dumps(v,separators=(',',':')))
(here/'index.html').write_text(html,encoding='utf8')
(here/'panels.json').write_text(json.dumps(rows,indent=2)+'\n')

import csv,io
from PIL import Image
stations={}
with (here/'sections.csv').open() as f:
    data=csv.reader(f);next(data)
    for x,key,edge,i,y,z in data:
        if i=='0':stations.setdefault(x,[]).append((key,[]))
        stations[x][-1][1].append([float(y),float(z)])
assert len(stations)==37
im=Image.open(build/'outer-Side.png').convert('RGBA')
# Side rendering looks from +Y. Flip the thumbnail so that +X points right.
im=im.crop(im.getbbox()).transpose(Image.Transpose.FLIP_LEFT_RIGHT)
pic=io.BytesIO();im.save(pic,format='PNG')
html=(here/'sections.html.in').read_text(encoding='utf-8-sig')
html=html.replace('@SECTIONS@',json.dumps(stations,separators=(',',':'))).replace('@SIDE@',base64.b64encode(pic.getvalue()).decode())
(here/'sections.html').write_text(html,encoding='utf8')

