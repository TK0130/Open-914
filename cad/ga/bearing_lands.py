"""Find load-bearing annular contact on the saved outer ring at each end."""
from tub_check import *

def lands():
    kit=read_set(dest/'WheelEnds.FCStd')
    report={}
    for side,s in [('L',-1),('R',1)]:
        race=shape('RBOuter'+side)
        for prefix,depth in [('WESeat',661.25),('WEPlate',698.25)]:
            key=prefix+side
            def flat(q):
                return [f for f in q.Faces if isinstance(f.Surface,Part.Plane)
                        and abs(f.CenterOfMass.y-s*depth)<1.e-5 and abs(f.normalAt(0,0).y)>.99999]
            contact=[f for face in flat(race) for a in flat(kit[key]) for f in face.common(a).Faces]
            assert len(contact)==1 and len(contact[0].Wires)==2,key
            limits=sorted((w.Length/(2*pi) for w in contact[0].Wires))
            area=contact[0].Area
            assert abs(area-pi*(limits[1]**2-limits[0]**2))<.001
            assert 32<=limits[0]<35 and abs(limits[1]-36.7)<.001
            report[key]=dict(y_mm=s*depth,inside_radius_mm=round(limits[0],4),
                             outside_radius_mm=round(limits[1],4),contact_mm2=round(area,3))
            print(key,report[key],flush=True)
    (dest/'bearing-lands.json').write_text(json.dumps(report,indent=2)+'\n')
if __name__=='__main__':lands()
