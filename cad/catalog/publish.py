"""Publish one browser member per distinct PET part, retaining every supported occurrence."""
from records import *
import sys,base64,zlib
import numpy as np
sys.path.insert(0,str(here.parent/'master'))
from webmesh import split_creases

titles={
    'CylinderRings':('Cylinder sealing rings','Loose service rings by actual reference dimensions. The GA study has no base space and only 0.10 mm at the head. Verify engine-specific sealing practice and deck height.'),
    'EngineStuds':('Engine studs','Overall catalog lengths. Both thread lengths and engagement are provisional. The GA exhaust pad holes are too large to engage an M8 stud.'),
    'RepairStuds':('Oversize repair studs','The large thread faces the repaired casting. Check both pitches and the shoulder against the actual repair. Threaded lengths are estimates.'),
    'GeneratorBearings':('Generator ball bearings','Explode the sealed 6201 and 6203 studies to inspect the retainers, stepped seals and balls. This is a component illustration. Confirm alternator and bearing markings.'),
    'CarrierBearings':('Differential side bearings','Explode to separate the cone and cup from the 23 rollers and cage. Both numbers use the same Timken reference. Check original bearing markings and shim stack.'),
    'CarrierRings':('Differential adjusting rings','The 0.25 ring and fourteen thickness choices are shown separately. Trial OD 62 throughout. The 51 bore is documented only for the thin ring. No preload is specified.'),
    'ToothedWashers':('Toothed lock washers','Inspect the twisted teeth at free height. J points inward, A outward. V uses a 90 degree seat. The J8.2 teeth touch the current bumper bolt fillet.'),
    'FormedWashers':('Curved and wave washers','Free height shown. A is curved about a single axis. B has three estimated waves. Check the 19 mm bore on the upper steering shaft before assembly.'),
    'WideWashers':('Wide washers','Flat wide series. Inspect the 24 mm bumper washer and check square bore edges against the bolt fillets. The M5 and M8 seating trials show local contact.'),
    'MachineScrews':('Metric machine screws','Right hand threads with rounded roots. Inspect the straight slots and cross drives. Head standards and thread limits are references. Verify original fasteners before use.'),
    'RoadLamps':('Headlamp and fog bulbs','Inspect the flange keys and filament positions. Lead bends are illustrative. Catalog options include non-US lamps. No change to the US sealed beam.'),
    'SignalLamps':('Signal and interior lamps','Transparent envelopes show estimated supports. Inspect the staggered BAY15d pins, dual contacts and separate filament heights. Overall size is for the cited replacement.'),
    'Cotters':('Split cotter pins','Nominal hole by short leg length. Measure from under the loop. Straight legs before spreading. Inspect slot and end style before use.'),
    'Retainers':('Radial retaining clips','Size is the groove diameter. Headlamp size 8 would need a 9 to 12 mm shaft. Current 7.90 pins are ungrooved. Verify original hardware.'),
    'TrimScrews':('Raised countersunk tapping screws','80 degree seats. The PET length includes the taper and excludes the crown. Check the cross recess and the sill trim production split before using.'),
    'PanelScrews':('Panel tapping screws','B is pointed and BZ has a flat pilot. Compare 1970 thread pitches, head forms and drive recesses. Confirm original tips and drive before use.'),
    'SocketHeads':('Socket head screws','Length under head and key width in mm. Inspect the recessed drive by rotating the head toward the camera. Smooth major diameter.'),
    'EndFloat':('Flywheel shims','Six separate thickness options. The 58.6 bore intersects the 60 journal at the trial thrust face on both crank studies.'),
    'MatStock':('Damping sheet stock','One uncut PET blank shared by twelve lines. All trimming remains open. A Porsche Classic catalog gives a second thickness of 2.3 mm. Verify stock before cutting.'),
    'ServiceRubber':('Rubber service parts','Compare the 8.5 mm oil seal, radio washer and pump bracket pad. Edge radii and the bolt opening in the pad are estimates. No installed compression.'),
    'RearSupport':('Rear stabilizer mount','16 mm split rubber support, alternate 04 reference. Profile estimated from the existing bar and strap. No allowance for rubber compression. Check the bar diameter first.'),
    'RearBearing':('Rear wheel bearing','42 x 75 x 37 alternate. Explode the two angular contact rows, inner races, cages and reinforced seals. The envelope is documented. Internal sections are estimates.'),
    'AxleHardware':('Rear axle hardware','45 mm CV screw and low M20 castle nut. At the trial thread phase the slots clear the pin on both revised stubs. Verify actual nut height, thread indexing and plate relief.'),
    'DriveNuts':('Drivetrain and lamp nuts','M8 x 1 valve adjuster, two M10 alternatives and an M14 x 1.5 generator nut. Basic DIN sections. The M8 nut is incompatible with the GA study using M10 adjusters.'),
    'LocatingPins':('Dowels, sleeve and rivet','Separate crank bearing and gearbox dowels, a free-state slotted pin trial and an unset pedal stop rivet. Confirm both pin ends and sleeve construction before installation.'),
    'MainSets':('Main bearing sets','Four alternatives for a standard case. Explode to separate the center shells. Bearing sizes refer to nominal crank journals. Widths and drillings need verification.'),
    'MainJournals':('Undersize main bearings','Repair bearings for three crankshaft grinds. The No. 2 position uses two identical halves. The four kits also include a standard-size comparison.'),
    'RodShells':('Connecting rod shells','Seven individual halves for different rods and reground journals. The GA big end as modeled is 1.20 mm larger in diameter than the 52.8 reference.'),
    'CompressionRings':('Compression rings','Installed diameter trials with a 0.40 mm gap. Verify groove heights first. The 94 mm studies use the thinner of two listed 2.0 sets. Oversize 1.7 profiles are inferred.'),
    'OilControl':('Oil control rings','Explode to separate slotted scrapers from their spring envelope or the 93 mm steel rails from the spacer. Spring rates and drain patterns are estimates.'),
    'RingPack':('93 mm piston ring set','Four packs for one engine. Explode to separate the two compression rings, spacer and rails. Pitch and spacing are display dimensions.'),
    'ClevisForks':('Clutch cable clevis','Compare two G 6 x 24 fork numbers with a folding spring pin. The same fork geometry is shown twice. The pin profile is a standard-based estimate.'),
    'WoodruffKeys':('Woodruff keys','Both DIN 6888 sizes. The timing key crosses the No. 4 bearing in a trial on the smooth 40 mm journal. See the seat checks before positioning.'),
    'HoseStock':('Hose cross sections','32 mm samples, shown at one scale. ID and OD in mm. See the guide for editable full lengths and comparisons with the existing routed lines. Verify vent tube ID.'),
    'RadialSeals':('Radial shaft seals','Select one seal and explode it to inspect the insert. Only the G section omits the spring. Positive Z faces the oil. Sections are estimates. Check engine, gearbox and hub variant.'),
    'KitRings':('Engine kit O-rings','The two 50 x 4 rings share a service cross-reference. The red pushrod ring is an early option. Verify engine serial and actual tube ends.'),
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
def road_regions(verts,faces,s):
    # Recover each lamp's seat from the extrema, excluding the H3 flying
    # lead from the body length and accounting for the asymmetric H4 lug.
    lo,hi=verts.min(axis=0),verts.max(axis=0)
    axis=(lo+hi)/2
    kind=s['series']
    axis[1]=hi[1]-s['length']+s['rear']
    if kind=='H4':axis[2]=hi[2]-21.5
    if kind=='H3':
        axis[0]=hi[0]-19.8
        axis[2]=hi[2]-10.904
    if kind=='R2':axis[2]=hi[2]-23.5
    tri=(verts-axis)[faces]
    u=tri[:,:,1].mean(axis=1)
    radius=np.hypot(tri[:,:,0],tri[:,:,2])
    r=radius.max(axis=1)
    region=np.zeros(len(faces),dtype=int)
    if kind=='F2':
        region[(u>=-16.01)&(u<-13.15)]=1
        glass=u>8.501
        leads=glass&(r<5.1)&(u<32)
    elif kind in ('H1','H3'):
        h1=kind=='H1'
        if h1:region[(u<-8.65)&(u>-10.001)]=1
        else:
            region[((r>10)&(u<-4))|(u<-10.001)]=1
            region[(tri[:,:,0].mean(axis=1)<-13)&(u<2.765)]=1
        glass=(u>(18.6 if h1 else 7.7))&(r<s['diameter']/2+.025)
        leads=glass&(r<(3.34 if h1 else 4.04))&(u<(35 if h1 else 22))
    else:
        h4=kind=='H4'
        a=14.8 if h4 else 16.3
        region[(u<-a)&(u>=-a-1.761)]=1
        glass=u>(12.101 if h4 else 8.251)
        leads=glass&(r<5.84)&(u<39)
        if h4:region[u>45]=1
        glass&=region!=1
    region[glass]=3
    region[leads]=2
    counts=np.bincount(region,minlength=4).tolist()
    assert min(counts)>0
    return faces[region.argsort(kind='stable')],counts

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
                progress[rid]=dict(state='Study',path=path,note=f'{k}. {name}. Dimensions in mm. Loose part only. {hint} See cad/catalog/README.md.')
            with np.load(root/'build/catalog'/(k+'.npz')) as mesh:
                verts,faces=split_creases(mesh['v'],mesh['f'])
            appearance={}
            if 'bearingFaces' in item:appearance['bearingFaces']=item['bearingFaces']
            if title=='RoadLamps':
                faces,appearance['lampFaces']=road_regions(verts,faces,item['dimensions'])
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
    index.extend(['## Straight hose lengths','',
        '[FreeCAD with editable lengths](HoseLengths.FCStd) · [STEP](HoseLengths.step) · [Route audit](hose-check.json)','',
        'One per reference length. Preserve the quantity and check model restrictions. Positions 27 and 29 are alternatives to 30. The 5 m stock is shown straight.','',
        '| PET | Stock number | ID × OD | Length | Catalog qty |','| --- | --- | --- | --- | --- |'])
    for k,s in read(here/'hose-check.json')['lengths'].items():
        rid=s['row']
        assert cut_info(rid).items()<=s.items()
        link=f"[{rid}]({pet}#page={int(rid[1:4])})"
        index.append(f"| {link} | {s['stock']} | {s['bore']} × {s['outside']} | {s['length']} | {s['quantity']} |")
        if rows[rid]['number']:continue
        path='cad/catalog/HoseLengths.step'
        assert rid not in progress or progress[rid]['path']==path
        progress[rid]=dict(state='Study',path=path,note=f"{k}. {s['stock']} cut to {s['length']} mm. Straight study only. Check variant, vent tube bore and routing. See cad/catalog/README.md.")
    index.append('')
    save(root/'bom/progress.json',progress)
    (here/'index.md').write_text('\n'.join(index),encoding='utf8',newline='\n')
    (root/'viewer/pet.js').write_text('const petTrays='+js(titles)+';\ncatalog.push(...'+js(catalog)+');\nchunks.push(...'+js(chunks)+');\n',encoding='utf8',newline='\n')
if __name__=='__main__':publish()
