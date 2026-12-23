"""Late 914-4 solid rotors. Local +Z is outboard, Z=0 is the inboard friction plane."""
import sys,math,json
from pathlib import Path
import FreeCAD as App,Part
here=Path(__file__).resolve().parent
cad=here.parent
sys.path.insert(0,str(cad/'front-bearings'))
from build_parts import turn,polar,check,export_checked,v,Z,O
from body_tools import X,Y,cyl,box
def at(q,x=0,y=0,z=0):
    s=q.copy();s.translate(v(x,y,z));return s
def holes(q,punch,r,start,n):
    for i in range(n):
        q=q.cut(polar(at(punch,r),start+360*i/n))
    return q
def bore(r,z1,z2,lead):
    return cyl(0,0,z1-1,r,z2-z1+2).fuse(Part.makeCone(r+lead,r,lead,v(0,0,z1),Z)).fuse(Part.makeCone(r,r+lead,lead,v(0,0,z2-lead),Z))
def front():
    # Turned friction annulus, relief channel, bell, raised register and dust cap boss.
    # Nominal seat faces constrained by the two bearing cup diameters. Axial stations estimated.
    p=[(0,139.9),(.6,140.5),(10.4,140.5),(11,139.9),(11,97.5),(10,95),(9,93.2),
       (9,90.3),(12.5,88.5),(15,87.4),(71.8,85),(74,83.5),(74,35.8),
       (82.5,35.8),(83.2,35.1),(83.2,32.6),(77.1,32.6),(77.1,26.2),
       (80.3,23.8),(91.6,23.8),(92.2,23.2),(92.2,21.15),(91.35,20.30),
       (80,20.30),(79.2,19.939),(63.762,19.939),(63.762,17.6),(59.5,17.6),
       (32,22.7),(24.224,22.7),(24.224,25.146),(10.12,25.146),(9.35,26),
       (2.05,26),(1.65,26.4),(1.65,29.25),(0,29.25),(0,32.7),(1,33.7),(51,35.6),
       (57.4,39.7),(57.4,74.4),(53,77.2),(4.6,79.4),(0,82.6)]
    s=turn(p,{4:2.1,5:1,6:1.15,7:.95,8:1.3,9:2,10:.75,12:.48,16:1,17:1.1,
              18:1.6,26:.35,27:1.4,28:2,29:.3,39:3.6,40:2.8,41:2.8,42:3.4,43:2.25})
    # M14x1.5 wheel threads are shown by their tapping diameter and entry relief.
    s=holes(s,bore(6.25,57.4,74,1.12),65,0,4)
    return check(s)
def rear(h):
    p=[(0,140.45),(.55,141),(8.95,141),(9.5,140.45),(9.5,94.8),(9.05,93.3),
       (9.05,91.4),(10.7,90.1),(10.7,87.7),(13.3,86.8),(h-2.1,83.9),
       (h-.75,83.2),(h,82),(h,45.6),(h-.6,45),(h-5,45),(h-5.5,45.5),
       (h-5.5,76.8),(h-8,78.9),(4,81),(0,83)]
    s=turn(p,{4:1.0,5:.6,6:.6,7:.75,8:.85,9:1.5,10:.6,11:.36,17:1.15,18:1.85,19:1.8})
    s=holes(s,bore(7.9,h-5.5,h,.55),65,0,4)
    fix=cyl(0,0,h-7,3.3,8).fuse(Part.makeCone(3.3,6.6,3.3,v(0,0,h-3.3)))
    s=holes(s,fix,70,-55,2)
    s=holes(s,bore(3.4,h-5.5,h,.45),70,45,2)
    return check(s)
def screw():
    # M6 x 12 overall. Simplified thread major diameter, formed cross recess.
    s=Part.Face(Part.makePolygon([v(r,0,z) for z,r in [(-12,0),(-12,2.5),(-11.5,3),(-3.45,3),
      (-3.15,2.87),(-2.98,2.87),(-.23,5.62),(0,5.62),(0,0),(-12,0)]])).revolve(O,Z,360)
    def wire(z,l,w):
        return Part.makePolygon([v(x,y,z) for x,y in [(-l,-w),(l,-w),(l,w),(-l,w),(-l,-w)]])
    tool=Part.makeLoft([wire(-2.95,.88,.37),wire(.1,3.42,.67)],True,True)
    return check(s.cut(tool.fuse(polar(tool,90))).removeSplitter())
def bearing_set(key):
    doc=App.openDocument(str(cad/'front-bearings'/(key+'.FCStd')))
    out=[]
    for o in doc.Objects:
        b=o.Shape.copy()
        if key=='Inner':b.rotate(O,X,180);b.translate(24.732*Z)
        if key=='Outer':b.translate(63*Z)
        out.append((o.Name,b))
    App.closeDocument(doc.Name)
    return out
def screws(h):
    return [('Screw'+str(i+1),polar(at(screw(),70,0,h-.75),-55+i*180)) for i in range(2)]
def make(name,q,row,number):
    d=App.newDocument('Disc'+name);ob=d.addObject('Part::Feature',name);ob.Label=name+'  '+number;ob.Shape=q
    for k,value in [('CatalogRow',row),('Maturity','Unmeasured study'),('PartNumber',number)]:
        ob.addProperty('App::PropertyString',k,'Open914');setattr(ob,k,value)
    d.recompute();d.saveAs(str(here/(name+'.FCStd')))
    export_checked(here/(name+'.step'),[ob]);App.closeDocument(d.Name)
    d=App.openDocument(str(here/(name+'.FCStd')))
    a=check(d.getObject(name).Shape);assert abs(a.Volume-q.Volume)<1e-4
    a.check(True);b=a.optimalBoundingBox(False)
    App.closeDocument(d.Name)
    return dict(row=row,number=number,diameter_mm=round(b.XLength,5),height_mm=round(b.ZLength,5),volume_mm3=round(q.Volume,4))
if __name__=='__main__':
    parts={};fits={}
    for name,shape,row,num in [('FrontDisc',front(),'P254-18','411 407 075 B'),('RearDisc',rear(72.5),'P258-06','914 352 401 10'),
       ('RearAlt',rear(79.5),'P258-06','914 352 401 10'),('Retainer',screw(),'P258-07','900 013 037 02')]:
        parts[name]=make(name,shape,row,num)
        contacts=bearing_set('Inner')+bearing_set('Outer')+bearing_set('Seal38')+bearing_set('Seal40') if name=='FrontDisc' else screws(parts[name]['height_mm']) if name.startswith('Rear') else []
        for key,b in contacts:
            vol=abs(shape.common(b).Volume)
            if vol>.001:print('overlap',name,key,vol,flush=True)
            fits[name+' '+key]=round(vol,6)
        print(name,parts[name],flush=True)
    assert max(fits.values())<.001
    (here/'checks.json').write_text(json.dumps(dict(parts=parts,common_volume_mm3=fits),indent=2)+'\n')
