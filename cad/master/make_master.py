"""Build the service assembly plus switchable references in a single FreeCAD file."""
import sys,json,zipfile,math
from pathlib import Path
import FreeCAD as App,Part,Mesh,MeshPart
here=Path(__file__).resolve().parent
root=here.parents[1];cad=root/'cad';build=root/'build'
build.mkdir(exist_ok=True)
sys.path.insert(0,str(cad/'discs'))
from rotors import bearing_set,at,X,Y,Z,O,v,export_checked,polar
from body_tools import *
sys.path.insert(0,str(cad/'fenders'))
from export_set import check_splines
fits=cad/'fitments'
sys.path.insert(0,str(fits))
from exchange import check_fit,glass_keys,seam_keys
def interchange(*args):return check_fit(*args) or check_splines(*args)
def data(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def load_doc(path):
    d=App.openDocument(str(path))
    shapes={o.Name:o.Shape.copy() for o in d.Objects if o.TypeId=='Part::Feature'}
    App.closeDocument(d.Name)
    return shapes
def wheel(q,front,side,face=None):
    # Wheel-local origin at bead midpoint. Rotor-local zero at inboard friction face.
    if face is None:face=74 if front else 72.5
    half_track=671.5 if front else 691.5
    b=q.copy();b.rotate(O,X,-90*side)
    return at(b,-510 if front else 1940,side*(half_track+40-face),150)
vehicle=cad/'review/chassis/Vehicle'
colors=data(here/'body-display.json')
categories={}
for category,batches in data(here/'categories.json').items():
    for batch in batches:
        for key in batch['keys']:
            assert key not in categories,key
            categories[key]=(category,batch['evidence'])
catalog={item['id']:item['number'] for f in (root/'bom').glob('*.jsonl') for item in map(json.loads,f.read_text(encoding='utf-8-sig').splitlines())}
doc=App.newDocument('Open914')
groups={};items=[];links=[]
def add(k,label,group,q,row,col,offset,base=True,mesh=False):
    assert k not in {it['key'] for it in links},k
    if group not in groups:
        folder=doc.addObject('App::DocumentObjectGroup','Assembly'+str(len(groups)))
        folder.Label=group;groups[group]=folder
    obj=doc.addObject('Mesh::Feature' if mesh else 'Part::Feature',k)
    if mesh:obj.Mesh=q
    else:
        assert len(q.Solids)==1 and q.isValid() and q.Volume>0,k
        obj.Shape=q
    obj.Label=k+'  '+label
    category,evidence=categories.get(k,('Crude placeholder',''))
    for prop,value in [('CADCategory',category),('EvidencePath',evidence),('Tracker',row),('StudyGroup',group),('Evidence','Review only - fit unverified'),('DisplayColor',col)]:
        obj.addProperty('App::PropertyString',prop,'Open914');setattr(obj,prop,value)
    groups[group].addObject(obj);obj.Visibility=base
    if base:items.append(obj)
    links.append(dict(key=k,native=obj.Name,name=label,group=group,row=row,category=category,evidence=evidence,number='' if k in ('U02','U04') else catalog.get(row,''),color=col,offset=offset,base=base,scan=mesh))
def bodygroup(r):
    k=r['key'];g=r['source_group']
    if g=='Body':return {'C':'Center structure','F':'Front structure','R':'Rear structure','U':'Upper structure','B':'Sills'}[k[0]]
    return {'E':'Exterior','B':'Trim and bumpers','G':'Glass and seals','L':'Lighting and mirrors'}[k[0]]
shapes=load_doc(vehicle/'Vehicle.FCStd')
wings=load_doc(cad/'fenders/FrontSet.FCStd')
assert len(wings)==21 and set(wings)-set(shapes)=={'BrowL','BrowR'}
shapes.update(wings)
rear=load_doc(cad/'rear/RearSet.FCStd')
assert set(rear)=={'E02L','E02R','E08','E09','B06'} <= set(shapes)
shapes.update(rear)
top=load_doc(cad/'targa/Targa.FCStd')
roof_info=data(cad/'targa/members.json')
assert set(top)==set(roof_info) and set(top)-set(shapes)=={'E14L','E14R'}
shapes.update(top)
shapes.update(load_doc(fits/'Signals.FCStd'))
windshield=load_doc(cad/'windshield/Windshield.FCStd')
frame=data(cad/'windshield/frame.json')
assert set(windshield)==glass_keys and set(windshield)-set(shapes)=={'PostRailL','PostRailR'}
shapes.update(windshield)
tail_info={}
tail_parts={}
for name in ('Hatch','Bumper'):
    meta=data(cad/'tail'/(name+'.json'))
    bodies=load_doc(cad/'tail'/(name+'.FCStd'))
    assert set(meta)==set(bodies) and not set(meta)&set(tail_info)
    tail_parts.update(bodies)
    tail_info.update(meta)
added=set(tail_info)-set(shapes)
assert len(added)==10
shapes.update(tail_parts)
rocker_info=data(cad/'rockers/parts.json')
rockers=load_doc(cad/'rockers/Rockers.FCStd')
assert set(rocker_info)==set(rockers) and len(rockers)==66
hardware=set(rockers)-set(shapes)
assert len(hardware)==58 and all(k.startswith('Sill') for k in hardware)
shapes.update(rockers)
axle_info=data(cad/'axle/parts.json')
axle=load_doc(cad/'axle/FrontAxle.FCStd')
assert set(axle_info)==set(axle) and set(axle)&set(shapes)=={'F01'}
shapes.update(axle)
seams=load_doc(cad/'seams/Seams.FCStd')
assert set(seams)==seam_keys <= set(shapes)
shapes.update(seams)
controls_info=data(cad/'controls/parts.json')
controls=load_doc(cad/'controls/Controls.FCStd')
shared=set(controls)&set(shapes)
assert set(controls)==set(controls_info) and shared=={'C03','G33L','G33R','G34L','G34R'}
shapes.update(controls)

for r in data(vehicle/'check.json')['parts']:
    k=r['key'];c,d=colors[k]
    if c=='#bc5f36':c='#b93b2e'
    row={'E07L':'P444-24','E07R':'P444-26'}.get(k,r['row'])
    if k in top:row,label,c,d=roof_info[k]
    else:label=r['name']
    if k in tail_info:label,row,c,d=tail_info[k]
    if k in rocker_info:label,row,c,d=rocker_info[k]
    if k in axle_info:label,row,c,d,_=axle_info[k]
    if k in shared:label,row,c,d,_=controls_info[k]
    if k in frame:label,row,c,d=frame[k]
    if k.startswith('L15'):label='Domed amber turn signal lens '+k[-1]
    add(k,label,bodygroup(r),shapes[k],row,c,d)
for k in ('E14L','E14R'):
    row,label,c,d=roof_info[k]
    add(k,label,'Exterior',top[k],row,c,d)
for sign,side,row in [(-1,'L','P302-16'),(1,'R','P302-19')]:
    add('Brow'+side,'Fixed headlamp eyebrow '+side,'Exterior',wings['Brow'+side],row,'#b93b2e',[-190,sign*85,115])
for k,(label,row,col,offset) in tail_info.items():
    if k in added:add(k,label,'Trim and bumpers',shapes[k],row,col,offset)
for k,(label,row,col,offset) in rocker_info.items():
    if k in hardware:add(k,label,'Rocker hardware',shapes[k],row,col,offset)
for k in ('PostRailL','PostRailR'):
    label,row,c,d=frame[k]
    add(k,label,'Glass and seals',shapes[k],row,c,d)
assert len(items)==371
print('Reviewed body loaded',flush=True)
discs={k:load_doc(cad/'discs'/(k+'.FCStd'))[k] for k in ('FrontDisc','RearDisc','RearAlt','Retainer')}
for s,letter in [(-1,'L'),(1,'R')]:
    for front,k in [(True,'FrontDisc'),(False,'RearDisc')]:
        add(k+letter,('Late front rotor and hub ' if front else 'Rear rotor ')+letter,'Front brakes' if front else 'Rear brakes',
            wheel(discs[k],front,s),'P254-18' if front else 'P258-06','#8295a3',[0,s*380,0])
    for i in range(2):
        b=polar(at(discs['Retainer'],70,0,72.5-.75),-55+i*180)
        add('Retainer'+letter+str(i+1),'M6 x 12 rear disc screw '+letter,'Rear brakes',wheel(b,False,s),'P258-07','#d3bd8a',[0,s*458,0])
    for part,row in [('Inner','P228-06'),('Outer','P228-10')]:
        for name,b in bearing_set(part):
            label=part+' bearing '+name[len(part):]+' '+letter
            c='#c3a16c' if 'Cage' in name else '#dce4eb' if 'Roller' in name else '#98a8b6'
            travel=1 if part=='Outer' else -1
            add(name+letter,label,'Front bearings',wheel(b,True,s),row,c,[0,s*(380+travel*(150+(75 if 'Cone' in name else -55 if 'Cup' in name else 0))),0])
assert len(items)==461
rim=load_doc(fits/'Road.FCStd')
seat=load_doc(fits/'Bucket.FCStd')
road_info=data(fits/'Road.json')
seat_info=data(fits/'Bucket.json')
for s,letter in [(-1,'L'),(1,'R')]:
    for front,code in [(True,'F'),(False,'R')]:
        for k,(label,row,col,spread) in road_info.items():
            add(k+code+letter,label+' '+code+letter,'Road wheels',wheel(rim[k],front,s,40),row,col,[0,s*(535+spread),0])
    for k,(label,row,col,delta) in seat_info.items():
        if not k.startswith('SeatBase') and s>0:row='P351-34'
        add(k+letter,label+' '+letter,'Seats',at(seat[k],598,337.5*s,146),row,col,delta)
assert len(items)==511
for k,(label,row,col,offset,group) in axle_info.items():
    if k!='F01':add(k,label,group,shapes[k],row,col,offset)
assert len(items)==656
cabin_info=data(cad/'cabin/parts.json')
cabin=load_doc(cad/'cabin/Cabin.FCStd')
assert set(cabin)==set(cabin_info) and len(cabin)==89
for k,(label,row,col,offset,group) in cabin_info.items():
    add(k,label,group,cabin[k],row,col,offset)
assert len(items)==745
for k,(label,row,col,offset,group) in controls_info.items():
    if k not in shared:add(k,label,group,controls[k],row,col,offset)
assert len(items)==814
drive_info=data(cad/'drive/parts.json')
drive=load_doc(cad/'drive/Drivetrain.FCStd')
assert set(drive)==set(drive_info) and len(drive)==210
for k,(label,row,col,offset,group) in drive_info.items():
    add(k,label,group,drive[k],row,col,offset)
assert len(items)==1024
ga_info=data(cad/'ga/parts.json')
ga=load_doc(cad/'ga/GA20.FCStd')
assert set(ga)==set(ga_info) and len(ga)==365
for k,(label,row,col,offset,group) in ga_info.items():
    add(k,label,group,ga[k],row,col,offset)
assert len(items)==1389
for s,letter in [(-1,'L'),(1,'R')]:
    for part in ['Seal38','Seal40']:
        for name,b in bearing_set(part):
            c='#38434a' if 'Body' in name else '#b0bbc2'
            add(name+letter,part+' '+name[len(part):]+' '+letter,part+' option',wheel(b,True,s),'P228-13',c,[0,s*110,0],False)
    add('RearAlt'+letter,'Rear rotor 79.5 mm option '+letter,'Rear height option',wheel(discs['RearAlt'],False,s,79.5),'P258-06','#8295a3',[0,s*380,0],False)
panelpath=cad/'review/outer'
alt=load_doc(panelpath/'Outer.FCStd')
for row in data(panelpath/'check.json')['parts']:
    k=row['key'];side=-1 if k.endswith('L') else 1
    add('Skin'+k,row['name'],'Curved skins',alt[k],row['bom'],'#c63622',[0,side*370,0] if k[:3] in ('E01','E02','E03') else [0,0,410],False)
roller=Part.read(str(next((root/'Stock parts').rglob('Trunk roller bearing.step'))))
add('StockRoller','Trunk roller bushing','Stock roller',roller,'P321-38','#cba056',[0,0,0],False)
for k in ('Fullseat','SeatFoam'):
    with zipfile.ZipFile(next((root/'Stock parts').rglob(k+'.zip'))) as z:
        f=build/(k+'.stl');f.write_bytes(z.read(k+'.stl'))
    add(k,'Driver seat scan' if k=='Fullseat' else 'Seat foam scan','Seat scans',Mesh.Mesh(str(f)),'S13','#c6956c',[0,0,0],False,True)
for g,grp in groups.items():grp.Visibility=any(r['base'] for r in links if r['group']==g)
assert set(categories)<={r['key'] for r in links}
doc.recompute()
print('Saving',len(links),'items',flush=True)
doc.saveAs(str(here/'Open914.FCStd'))
(here/'parts.json').write_text(json.dumps(links,indent=1)+'\n')
if 'step' in sys.argv:
    from compact import compact
    import gzip
    full=build/'Open914.step'
    export_checked(full,items,interchange,postprocess=compact)
    archive=here/'Open914.step.gz'
    archive.write_bytes(gzip.compress(full.read_bytes(),compresslevel=6,mtime=0))
    assert gzip.decompress(archive.read_bytes())==full.read_bytes()
App.closeDocument(doc.Name)
doc=App.openDocument(str(here/'Open914.FCStd'))
for i,row in enumerate(links):
    ob=doc.getObject(row['native'])
    assert ob.Visibility==row['base'],(ob.Name,ob.Visibility)
    if row['scan']:assert ob.Mesh.CountFacets>0;continue
    assert ob.Shape.isValid() and len(ob.Shape.Solids)==1
print('Reopened',len(links),'objects,',len(items),'active',flush=True)
App.closeDocument(doc.Name)
