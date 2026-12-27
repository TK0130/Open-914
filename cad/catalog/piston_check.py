"""Measure both candidate 94 mm ring stacks against the four actual GA study grooves."""
from build import App,Part,here,v,X,save,read
from shaft_check import load
from records import ring_lines

def inspect():
    pack=read(here/'CompressionRings.json')
    pack.update(read(here/'OilControl.json'))
    ids=['PET'+n for n in ring_lines[94]]
    parts=load(here,'CompressionRings',ids[:2])
    parts.update(load(here,'OilControl',[ids[2]+role for role in ('Scraper','Spring')]))
    pistons={'RF':'AR','LF':'BL','RA':'BR','LA':'AL'}
    ga=load(here.parent/'ga','GA20',
            ['GAPiston'+name for name in pistons]+['GABarrel'+c for c in pistons.values()])
    report={}
    for pos,c in pistons.items():
        piston=ga['GAPiston'+pos]
        barrel=ga['GABarrel'+c]
        sign=1 if pos[0]=='R' else -1
        axis=piston.optimalBoundingBox(False).Center
        def land(q,low,high):
            return [f for f in q.Faces if isinstance(f.Surface,Part.Cylinder)
                and abs(f.Surface.Axis.y)>.99999 and low<f.Surface.Radius<high]
        bore,=land(barrel,46.99,47.01)
        delta=(bore.Surface.Center-axis).cross(v(0,1,0)).Length
        assert delta<1e-5
        grooves=sorted(land(piston,42.9,43.7),key=lambda f:-sign*f.CenterOfMass.y)
        assert len(grooves)==3
        report[pos]=[]
        for i,f in enumerate(grooves):
            b=f.optimalBoundingBox(False)
            d=pack[ids[i]]['dimensions']
            h=d['height']
            ring=parts[ids[i]] if i<2 else Part.makeCompound([parts[ids[i]+k] for k in ('Scraper','Spring')])
            q=ring.copy()
            bb=q.optimalBoundingBox(False)
            q.translate(-v(bb.XMin+d['outside']/2,bb.Center.y,bb.Center.z))
            q.rotate(v(),X,-90*sign)
            q.translate(v(axis.x,b.Center.y,axis.z))
            clash=sum(s.Volume for s in q.common(piston).Solids)
            assert clash<1.e-5
            # Both Goetze alternatives are shown in the same 94 mm application.
            gaps=[round(b.YLength-t,5) for t in (h,[1.75,2,4][i])]
            report[pos].append(dict(key=ids[i],width=round(b.YLength,5),grooveRadius=f.Surface.Radius,
                heights=[h,[1.75,2,4][i]],sidePlay=gaps,upperReference=[.12,.10,.10][i],
                pistonOverlap=clash,centerOffset=delta,
                nominalBackSpace=round(47-d['wall']-f.Surface.Radius,6)))
    save(here/'piston-check.json',report)
if __name__=='__main__':inspect()
