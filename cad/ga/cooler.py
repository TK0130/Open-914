"""Unregistered Type 4 cooler. Local X is normal to the mounting face."""
from common import *
import numpy as np
def cooler():
    def body(k,title,q,c=bright):
        add('Cool'+k,title,'P102-03',q,c,V(0,0,0),'GA cooler')
    # Keep the 130 x 75 x 85 core independent of the longer end tanks.
    # Place nine flattened oil passages across the stack. The interiors
    # and brazing beads require a sectioned sample.
    pitch=9.
    def passage(x):
        a=panel(x-1.5,130,0,130,85,3,3)
        t=panel(x-3.95,49.8,0,30.8,83,6,7.9)
        rear=panel(x-3.95,203.2,0,16.7,83,4,7.9)
        return trim(joined(a,[t,rear]),[axle(x-5,43,z,5,10) for z in (-17,17)]+
                    [axle(x-5,58,z,3.3,10) for z in (-30,30)])
    plate=passage(-1.5)
    # Corrugations are one folded sheet per gap. Rounded returns run
    # parallel to the air direction. 28 periods counted from the image.
    pts=[V(-6+(-1)**i*2.96,66.8+126.4*i/56,-41.7) for i in range(57)]
    fins=strip(pts,83.4*Z,.18,.36)
    for i in range(9):
        body('Tube'+str(i+1),'Flattened oil passage '+str(i+1),moved(plate,-pitch*i*X))
        if i<8:body('Fin'+str(i+1),'Corrugated cooling sheet '+str(i+1),moved(fins,-pitch*i*X),turned)
    profile_pts=[(0,-6),(29,-41.5),(64,-41.5),(64,41.5),(29,41.5),(0,6)]
    face=yz(2.55,profile_pts,[5,9,3,3,9,5],2.2)
    face=joined(face,[axle(4,43,z,9.6,3) for z in (-17,17)]+[axle(4,9,0,7,3)])
    face=trim(face,[axle(1,43,z,5,7) for z in (-17,17)]+[axle(1,9,0,3.3,7)]+
              [axle(1,58,z,3.3,7) for z in (-30,30)]+[axle(6.1,43,z,8.35,3) for z in (-17,17)])
    body('Foot','Port plate and short stud ear',face,alloy)
    back=yz(-80,profile_pts,[5,9,3,3,9,5],2.45)
    back=trim(back,[axle(-81,58,z,3.3,5) for z in (-30,30)]+[axle(-81,9,0,3.3,5)])
    body('Back','Opposite header plate',back,alloy)
    outer=strip([V(-79.3,64.3,-42),V(-79.3,214,-42),V(4.3,214,-42),V(4.3,64.3,-42)],84*Z,1.05,4.5)
    outer=trim(outer,[axle(-81,89,z,2.1,90) for z in (-24,24)])
    body('Wrap','Formed outer shroud',outer,mag)
    for i,z in enumerate([-17,17],1):
        seal=turn([(5,6.3),(8,6.3),(8,8.7),(10,8.7),(10,10.8),(8,10.8),(8,13.2),(5,13.2)],.3)
        add('CoolSeal'+str(i),'Stepped oil cooler seal '+str(i),'P102-04',moved(seal,V(0,43,z)),
            rubber,16*X,'GA cooler')
    for i,x in enumerate([-79.3,4.3],1):
        body('Foam'+str(i),'Air sealing strip '+str(i),slab(5.8,148,2,42.35,5.9,x,138.8),rubber)

if __name__=='__main__':
    cooler()
    doc=App.newDocument('Cooler')
    meta={}
    for k,(q,row) in parts.items():
        o=doc.addObject('Part::Feature',k)
        o.Label=k+'  '+row[0]
        o.Shape=q
        for key,value in dict(Tracker=row[1],CADCategory='image reference CAD',DisplayColor=row[2],
                              EvidencePath='cad/ga/README.md').items():
            o.addProperty('App::PropertyString',key,'Open914')
            setattr(o,key,value)
        mesh=MeshPart.meshFromShape(Shape=q,LinearDeflection=.018,AngularDeflection=.12,Relative=False)
        assert mesh.isSolid(),k
        v,f=mesh.Topology
        np.savez(stage/(k+'.npz'),v=np.asarray(v),f=np.array(f,dtype=np.int32))
        meta[k]=row
    doc.recompute()
    doc.saveAs(str(dest/'Cooler.FCStd'))
    (dest/'cooler.json').write_text(json.dumps(meta,indent=2)+'\n')
    export_checked(dest/'Cooler.step',doc.Objects)
    App.closeDocument(doc.Name)
    doc=App.openDocument(str(dest/'Cooler.FCStd'))
    shapes={o.Name:verify(o.Shape,o.Name) for o in doc.Objects}
    assert shapes.keys()==meta.keys()
    boxes={k:q.optimalBoundingBox(False) for k,q in shapes.items()}
    clashes={}
    for a,b in itertools.combinations(shapes,2):
        if not boxes[a].intersect(boxes[b]):continue
        value=sum(abs(s.Volume) for s in shapes[a].common(shapes[b]).Solids)
        if value>.001:print('COLLISION',a,b,value,flush=True)
        clashes[a+' '+b]=round(value,6)
    assert max(clashes.values())<.001
    (dest/'cooler-fit.json').write_text(json.dumps(clashes,indent=2)+'\n')
    App.closeDocument(doc.Name)
