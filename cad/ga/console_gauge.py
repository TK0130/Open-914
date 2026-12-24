"""Factory Group 8, sheet 18.1-3/1, dimension c. Datum geometry only.
Optional command line after build: side, bead X, Y and Z in assembly mm.
"""
from tub_check import *

def gauge():
    report={}
    parts=read_set(dest/'Returns.FCStd')
    doc=App.newDocument('ConsoleGauge')
    for s,n in [('R',1),('L',-1)]:
        for part in ('FitR06','FitR07','FitR08'):
            obj=doc.addObject('Part::Feature',part+s)
            obj.Shape=parts[part+s]
            obj.Label=part+s+'   '+rows[part[3:]+s]['name']
        q=parts['FitR08'+s]
        pilots=set()
        for f in q.Faces:
            a=f.Surface
            if isinstance(a,Part.Cylinder) and abs(a.Axis.z)>.9999 and abs(a.Radius-4.25)<.001:
                pilots.add((round(a.Center.x,5),round(a.Center.y,5)))
        assert len(pilots)==3
        x,y=max(pilots,key=lambda p:(p[0],n*p[1]))
        assert x==max(p[0] for p in pilots) and n*y==max(n*p[1] for p in pilots)
        # Find the mounting land beneath the pilot chamfer by section,
        # then project out of the downward-facing seat.
        def contact(d):
            cut=q.common(line(V(x+d,y,75),V(x+d,y,140)))
            assert cut.Edges
            return cut.optimalBoundingBox(False).ZMin
        z=contact(7)
        assert abs(z-contact(-7))<.001
        start=V(x,y,z)
        head=start-182*Z
        pin=doc.addObject('Part::Feature','BoltAxis'+s)
        pin.Label='M10 test bolt '+s+'   seat to head axis only'
        pin.Shape=Part.makeCompound([line(start,head),line(head-12*X,head+12*X),
                                     line(head-12*Y,head+12*Y),Part.makeCircle(5,head)])
        pin.addProperty('App::PropertyLength','Projection','Gauge').Projection=182
        pin.addProperty('App::PropertyLength','TargetDistance','Gauge').TargetDistance=846
        pin.addProperty('App::PropertyVector','HeadCenter','Gauge').HeadCenter=head
        pin.addProperty('App::PropertyString','Status','Gauge').Status='Open. Survey the corresponding form bead.'
        report[s]=dict(land_mm=[round(v,5) for v in start],head_mm=[round(v,5) for v in head],
                       projection_mm=182,target_mm=846,bead_xyz_mm=None,residual_mm=None)
    doc.recompute()
    doc.saveAs(str(dest/'ConsoleGauge.FCStd'))
    App.closeDocument(doc.Name)
    doc=App.openDocument(str(dest/'ConsoleGauge.FCStd'))
    for s in report:
        obj=doc.getObject('BoltAxis'+s)
        assert abs(obj.Shape.optimalBoundingBox(False).ZLength-182)<.001
        assert (obj.HeadCenter-V(*report[s]['head_mm'])).Length<.001
    App.closeDocument(doc.Name)
    print(report)
    (dest/'console-gauge.json').write_text(json.dumps(report,indent=2)+'\n')

if __name__=='__main__':
    if len(sys.argv)==1:gauge()
    else:
        side,x,y,z=sys.argv[1:]
        entry=data(dest/'console-gauge.json')[side]
        measured=(V(float(x),float(y),float(z))-V(*entry['head_mm'])).Length
        print('Distance, mm',measured,'Difference from target, mm',measured-entry['target_mm'])
