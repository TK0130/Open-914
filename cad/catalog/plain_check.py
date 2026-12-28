"""Geometric screening on the existing GA20 study. No installed parts changed."""
from shaft_check import load
from records import here, read, save
from FreeCAD import Vector as V
import Part

def diameter(s,target,axis='x'):
    candidates=[2*f.Surface.Radius for f in s.Faces if isinstance(f.Surface,Part.Cylinder)
                and abs(getattr(f.Surface.Axis,axis))>.99999]
    return round(min(candidates,key=lambda a:abs(a-target)),6)

def check():
    rods=('RF','RA','LF','LA')
    main=['GAMain1','GAMain2A','GAMain3','GAMain4']
    keys=main+['GACrank','GACaseL','GACaseR']+[prefix+k for k in rods
                    for prefix in ['GARod','GABush','GAPin','GAShellA']]
    ga=load(here.parent/'ga','GA20',keys)
    kits=read(here/'MainSets.json')
    bodies=load(here,'MainSets',[k+r for k,d in kits.items() for r in d['components']])
    results=dict(mains={},rods={},repair={},kitTrials={})
    t=ga['GAMain1']
    faces=[f.CenterOfMass.x for f in t.Faces if isinstance(f.Surface,Part.Plane)
           and abs(f.Surface.Axis.x)>.999999]
    results['originalThrust']=round(sorted(faces)[-2]-sorted(faces)[1],6)
    assert results['originalThrust']==20
    for k,d in kits.items():
        delta=d['dimensions']['undersize']
        results['kitTrials'][k]={}
        for role in d['components']:
            q=bodies[k+role]
            i=int(role[4])-1
            bb=q.optimalBoundingBox(False)
            origin=ga[main[i]].optimalBoundingBox(False).Center
            base=V(origin.x,0,origin.z)
            bore=diameter(q,[60,60,60,40][i]-delta+.09,'z')
            journal=diameter(ga['GACrank'],[60,60,60,40][i])
            radial=round((bore-journal)/2,6)
            assert radial==round((.09-delta)/2,6)
            results['kitTrials'][k][role]=radial
            if delta:continue
            # Preserve the through-feed direction and parting line as drawn on the tray.
            cy=bb.YMin if role=='Main2' else bb.YMax if role=='Main2B' else bb.Center.y
            q.translate(-V(bb.Center.x,cy,bb.Center.z))
            q.rotate(V(),V(0,1,0),90)
            q.translate(base)
            report=dict(x=origin.x,oldBore=diameter(ga[main[i]],journal+.12),newBore=bore)
            for mate in ('GACrank','GACaseL','GACaseR'):
                overlap=q.common(ga[mate])
                assert overlap.isValid()
                report[mate]=round(sum(abs(s.Volume) for s in overlap.Solids),5)
            results['mains'][role]=report
            print(role,report,flush=True)
    shells=read(here/'RodShells.json')
    samples=load(here,'RodShells',shells)
    for k,q in samples.items():
        spec=shells[k]['dimensions']
        nominal=spec['journal']+spec['undersize']
        bore=diameter(q,spec['bore'],'z')
        results['repair'][k]=dict(nominal=nominal,radialOnStandard=round((bore-nominal)/2,6))
    target=diameter(samples['PET039105707'],52.8,'z')
    for k in rods:
        rod=diameter(ga['GARod'+k],target)
        original=diameter(ga['GAShellA'+k],target)
        small=diameter(ga['GABush'+k],24)
        pin=diameter(ga['GAPin'+k],24)
        results['rods'][k]=dict(eye=rod,oldShell=original,target=target,bush=small,pin=pin,
                               excess=round(rod-target,6))
        assert (rod,original,target,pin,small)==(54,53.94,52.8,24,24.08)
    save(here/'plain-check.json',results)

if __name__=='__main__':check()
