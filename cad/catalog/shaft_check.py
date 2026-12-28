"""Test a trial end-play shim station on both 914 GA crank studies, in mm."""
from records import *
from math import pi
import FreeCAD as App
import Part

V=App.Vector
def load(folder,title,keys):
    doc=App.openDocument(str(folder/(title+'.FCStd')))
    shapes={k:doc.getObject(k).Shape.copy() for k in keys}
    App.closeDocument(doc.Name)
    return shapes

def check():
    keys=read(here/'EndFloat.json')
    rings=load(here,'EndFloat',keys)
    ga=load(here.parent/'ga','GA20',['GACrank','GAMain1','GAFlywheel'])
    ga.update(load(here.parent/'ga','BankCore',['GAOffsetCrank']))
    # Start at the outboard face of the current thrust bearing. Datum in ga/common.py.
    x=ga['GAMain1'].optimalBoundingBox(False).XMax
    result=dict(start_x=x,flywheel_x=ga['GAFlywheel'].optimalBoundingBox(False).XMin,trials={})
    for key,q in rings.items():
        box=q.optimalBoundingBox(False)
        q.translate(-box.Center)
        q.rotate(V(),V(0,1,0),90)
        q.translate(V(x+box.ZLength/2,0,216))
        values={}
        for k,g in ga.items():
            values[k]=sum(abs(s.Volume) for s in q.common(g).Solids)
        # The nominal 60 journal overlaps a 58.6 bore. Require geometric confirmation.
        d=keys[key]['dimensions']
        expect=pi*(60**2-d['bore']**2)*d['height']/4
        assert all(abs(values[k]-expect)<.001 for k in ['GACrank','GAOffsetCrank']),values
        assert values['GAMain1']<.001 and values['GAFlywheel']<.001
        result['trials'][key]=values
    save(here/'shaft-check.json',result)
    print(result)
if __name__=='__main__':check()
