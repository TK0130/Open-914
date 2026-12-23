"""Pack exact CAD tessellations for local inspection. Python standard library."""
from pathlib import Path
import json,array,zlib,base64,itertools
here=Path(__file__).resolve().parent
build=here.parents[1]/'build'
buffers=[];groups={};existing={}
def pack(points,kind):
    return array.array(kind,itertools.chain.from_iterable(points)).tobytes()
for k in ['Inner','Outer','Seal38','Seal40']:
    info=json.loads((here/(k+'.json')).read_text())
    sizes={r['key']:r['size_mm'] for r in info['parts']}
    def group(suffix):
        members=[]
        for key,label,color,vs,fs,offset in json.loads((build/('axle-'+k+suffix+'.json')).read_text()):
            blob=pack(vs,'f')+pack(fs,'I')
            if blob not in existing:
                existing[blob]=len(buffers)
                buffers.append(base64.b64encode(zlib.compress(blob,6)).decode())
            members.append(dict(key=key,name=key.replace('Roller','Roller ').replace('SpringEnvelope','Spring envelope'),color=color,
                count=len(vs),mesh=existing[blob],size=sizes[key],offset=offset))
        return members
    d=info['dimensions_mm']
    if 'roller_count' in info:
        title=k+' wheel bearing'
        note='The quarter cut exposes the tapered rollers and raceways. Select Assembled to separate the cup, cage and cone with the slider. The full bearing is in both downloads.'
        metrics='Bore %.3f mm   /   OD %.3f mm   /   Cone %.3f mm   /   Cup %.3f mm   /   Reference width %.3f mm   /   %d rollers'%(d['bore'],d['od'],d['cone_width'],d['cup_width'],d['reference_width'],info['roller_count'])
    else:
        title='Grease seal · '+k[-2:]+' mm'
        note='The cut shows a flanged body, two lips, an embedded case and a simplified spring envelope. The slider separates the materials for inspection only.'
        metrics='Contact study %d mm   /   Land 52 mm   /   Flange 58 mm   /   Width 8.5 mm'%d['nominal_contact']
    groups[k]=dict(title=title,note=note,metrics=metrics,ref=info['catalog_row']+'  ·  '+info['reference'],members=group(''),cut=group('-cut'))
page=(here/'viewer.html.in').read_text(encoding='utf-8-sig').replace('@BUFFERS@',json.dumps(buffers)).replace('@DATA@',json.dumps(groups))
(here/'index.html').write_text(page,encoding='utf8')

