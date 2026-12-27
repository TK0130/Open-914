"""Right wheel-end alternative at the audited bearing and nut datums."""
import sys
from records import here,read,save
from shaft_check import load,V
from axle_check import bounds,overlap,annulus
sys.path.insert(0,str(here.parent))
from body_tools import export_checked,App,Part

def build():
    out=here.parent/'drive'
    hub=['RearHubR','RearStubR','StubWasherR','StubPinR']
    ref=load(out,'Drivetrain',hub+['RBOuterR'])
    center=bounds(ref.pop('RBOuterR')).Center
    meta=read(out/'parts.json')
    ref.update(load(here.parent/'ga','WheelEnds',['WEPlateR','WESeatR']))
    meta.update(read(here.parent/'ga'/'wheelends.json'))
    k='PET99905303500'
    bearing=read(here/'RearBearing.json')[k]
    keys=[k+role for role in bearing['components']]
    for key,q in load(here,'RearBearing',keys).items():
        q.rotate(V(),V(1,0,0),-90)
        q.translate(center)
        ref[key]=q
        meta[key]=[key[len(k):]+' / 999 053 035 00','P242-27']
    nut='PET90133280600'
    trial=load(here,'AxleHardware',[nut])[nut]
    b=bounds(trial)
    trial.translate(-V(b.Center.x,b.Center.y,b.ZMin))
    trial.rotate(V(),V(1,0,0),-90)
    trial.translate(V(center.x,bounds(ref['StubWasherR']).YMax,center.z))
    ref[nut]=trial
    meta[nut]=['M20 x 1.5 low nut / 901 332 806 00','P242-47']
    assert len(ref)==44
    doc=App.newDocument('RearAxleFit')
    for key,q in ref.items():
        obj=doc.addObject('Part::Feature',key)
        obj.Label=key+'  '+meta[key][0]
        obj.Shape=q
        for name,value in dict(Tracker=meta[key][1],CADCategory='image reference CAD',
                               EvidencePath='cad/catalog/README.md#rear-wheel-bearing-and-axle-hardware').items():
            obj.addProperty('App::PropertyString',name,'Open914')
            setattr(obj,name,value)
    doc.recompute()
    native=out/'RearAxleFit.FCStd'
    doc.saveAs(str(native))
    reopened={}
    def compare(path,key,a,b,dv,dc):
        assert dv<.1 and dc<.001,(key,dv,dc)
        reopened[key]=b
        return False
    export_checked(out/'RearAxleFit.step',doc.Objects,compare)
    App.closeDocument(doc.Name)
    assert set(reopened)==set(ref)
    saved=load(out,'RearAxleFit',ref)
    for key,q in saved.items():
        assert q.isValid() and len(q.Solids)==1 and abs(q.Volume-ref[key].Volume)<.001
    # Recheck all axial seats on the actual exported solids.
    def audit(p):
        areas={}
        for a,b,s in [('RearStubR',k+'InnerB',661.25),(k+'InnerB',k+'InnerA',679.75),
                      (k+'InnerA','RearHubR',698.25),('RearHubR','StubWasherR',730),
                      ('StubWasherR',nut,733.4)]:
            areas[a]=annulus(p[a],p[b],s)
            assert overlap(p[a],p[b])==0
        for name in ['StubPinR','RearStubR']:
            assert overlap(p[nut],p[name])==0
        for name in ['WEPlateR','WESeatR']:
            assert overlap(p[k+'Outer'],p[name])==0
            assert p[k+'Outer'].distToShape(p[name])[0]<1.e-5
        return areas
    a,b=audit(saved),audit(reopened)
    assert all(abs(a[key]-b[key])<.001 for key in a)
    save(out/'axle-seats.json',dict(native=a,step=b))
    print('Checked 44 components, both pin and thread interfaces and five seats in native and STEP files.')

if __name__=='__main__':build()
