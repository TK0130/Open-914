"""Publish one browser member per distinct PET part, retaining every supported occurrence."""
from records import *
import sys,base64,zlib
import numpy as np
sys.path.insert(0,str(here.parent/'master'))
from webmesh import split_creases

titles={
    'SignalLamps':('Signal and interior lamps','Transparent envelopes show estimated supports. Inspect the staggered BAY15d pins, dual contacts and separate filament heights. Overall size is for the cited replacement.'),
    'Cotters':('Split cotter pins','Nominal hole by short leg length. Measure from under the loop. Straight legs before spreading. Inspect slot and end style before use.'),
    'Retainers':('Radial retaining clips','Size is the groove diameter. Headlamp size 8 would need a 9 to 12 mm shaft. Current 7.90 pins are ungrooved. Verify original hardware.'),
    'PanelScrews':('Panel tapping screws','B is pointed and BZ has a flat pilot. Compare 1970 thread pitches, head forms and drive recesses. Confirm original tips and drive before use.'),
    'SocketHeads':('Socket head screws','Length under head and key width in mm. Inspect the recessed drive by rotating the head toward the camera. Smooth major diameter.'),
    'EndFloat':('Flywheel shims','Six separate thickness options. The 58.6 bore intersects the 60 journal at the trial thrust face on both crank studies.'),
    'ShaftSeals':('Crankshaft seals','Oil side up. The fan seal has a dust lip. Internal sections are estimates. Spring and stiffener are omitted.'),
    'Pins':('Pins and detent ball','The 6 x 28 pedal pin is coiled. Spring pins are free, before compression. Nominal hole and free diameter differ. Check the pin type before ordering.'),
    'WaveRings':('Wave washers','Unloaded three-wave trial. Thickness and free height are distinct. Confirm the number of waves and the installed deflection.'),
    'SplitRings':('Split lock washers','Unloaded B series. Inspect the split and axial rise. Installed clamp loads and compression are unknown.'),
    'HexNuts':('Threaded nuts','M4 to M8 right hand basic profiles. Zoom in to inspect the thread, entrances and head chamfers. Grades and tolerances remain open.'),
    'HexBolts':('Hex bolts','Underhead length, pitch and width across flats in mm. Smooth major diameter. Confirm actual thread extent, head and grade.'),
    'ORings':('O-rings','Free circular sections. First dimension is the bore. Verify compound, groove and squeeze before use.'),
    'SealRings':('Flat sealing rings','Inside diameter, outside diameter and free thickness in mm. Verify material, crush and kit application.'),
    'Washers':('Flat washers','Inside diameter, outside diameter and thickness in mm. Confirm washer series and finish.')
}
def lamp_regions(verts,faces,s):
    # Keep one clickable mesh. Sort triangles into metal, dielectric,
    # internal supports and transparent glass for both WebGL contexts.
    mid=(verts.min(axis=0)+verts.max(axis=0))/2
    mid[1]=verts[:,1].min()
    tri=(verts-mid)[faces]
    u=tri[:,:,1].mean(axis=1)
    r=np.hypot(tri[:,:,0],tri[:,:,2]).max(axis=1)
    region=np.zeros(len(faces),dtype=int)
    h=s['capLength']
    if s['base']=='W2x4.6d':
        glass=np.ones(len(faces),dtype=bool)
        # Opposite wire returns alongside the glass press.
        glass[(u<h-.3)&(np.abs(tri[:,:,2]).max(axis=1)>.741)
              &(np.abs(tri[:,:,0]).max(axis=1)<1.65)]=False
        internals=(u>h+.85)&(u<s['reference']+s['lightCenter']+2.3)&(r<1.56)
    elif s['base']=='SV8.5-8':
        glass=(u>h+.0001)&(u<s['length']-h-.0001)
        internals=glass&(r<2)
    else:
        h+=s['solder']
        region[(u>s['solder']-.0001)&(u<s['solder']+1.25-.0001)]=1
        glass=u>h+.0001
        internals=glass&(r<(2.9 if s['base']=='BA9s' else 5.1))&(u<s['reference']+s['lightCenter']+3.2)
    region[glass]=3
    region[internals]=2
    counts=np.bincount(region,minlength=4).tolist()
    assert min(counts[0],counts[2],counts[3])>0
    return faces[region.argsort(kind='stable')],counts

def js(data):
    return json.dumps(data,separators=(',',':'),ensure_ascii=False)
def publish():
    expected=register()
    progress=read(root/'bom/progress.json')
    catalog=[]
    chunks=[]
    index=['# Part number review','',
           'One row per distinct number. Each page link points to the original US Porsche catalog. Dimensions in mm. All parts are separate studies. See [sources and limits](README.md).','']
    for title,(group,hint) in titles.items():
        items=read(here/(title+'.json'))
        assert set(items)=={k for k,v in expected.items() if v['group']==title}
        points=np.array([i['lo'] for i in items.values()])
        center=(points.min(axis=0)+np.max([i['hi'] for i in items.values()],axis=0))/2
        index.extend(['## '+group,'',f'[Inspect in 3D](https://tk0130.github.io/Open-914/#pet{title.lower()}) · [STEP]({title}.step) · [FreeCAD]({title}.FCStd) · [Dimensions and exchange checks]({title}.json)','',hint,'',
                      '| Number | Study | Catalog occurrences |','| --- | --- | --- |'])
        for k,item in items.items():
            assert all(item[a]==b for a,b in expected[k].items())
            ids=item['rows']
            name=item['name']
            links=' · '.join(f'[{rid}]({pet}#page={int(rid[1:4])})' for rid in ids)
            index.append(f"| {item['number']} | {name} | {links} |")
            for rid in ids:
                path=f'cad/catalog/{title}.step'
                assert rid not in progress or (progress[rid]['path']==path and k in progress[rid]['note']),rid
                progress[rid]=dict(state='Study',path=path,note=f'{k}. {name} mm. Loose part only. {hint} See cad/catalog/README.md.')
            with np.load(root/'build/catalog'/(k+'.npz')) as mesh:
                verts,faces=split_creases(mesh['v'],mesh['f'])
            appearance={}
            if title=='SignalLamps':
                faces,appearance['lampFaces']=lamp_regions(verts,faces,item['dimensions'])
            lo=verts.min(axis=0)
            span=np.ptp(verts,axis=0)
            offset=(lo+span/2-center)*.5
            wide=len(verts)>65535
            raw=np.rint((verts-lo)*65535/span).astype('<u2').tobytes()+faces.astype('<u4' if wide else '<u2').tobytes()
            chunks.append(base64.b64encode(zlib.compress(raw,6)).decode())
            catalog.append(dict(key=k,name=name,row=ids[0],occurrences=ids,number=item['number'],
                 **appearance,color=item['color'],offset=offset.tolist(),group=group,base=False,scan=False,
                 category='image reference CAD',evidence='cad/catalog/README.md',tray=title,
                 size=span.round(2).tolist(),lo=lo.tolist(),span=span.tolist(),
                 faces=len(faces),count=len(verts),wide=wide))
        index.append('')
    assert len(expected)==len(catalog)
    save(root/'bom/progress.json',progress)
    (here/'index.md').write_text('\n'.join(index),encoding='utf8',newline='\n')
    (root/'viewer/pet.js').write_text('const petTrays='+js(titles)+';\ncatalog.push(...'+js(catalog)+');\nchunks.push(...'+js(chunks)+');\n',encoding='utf8',newline='\n')
if __name__=='__main__':publish()
