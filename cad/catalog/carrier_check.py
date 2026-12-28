"""Local, zero-load side bearing trials. No gearbox datum or installed preload."""
from build import App,here,register,read,save,v,Z,pi,Part

def check():
    data=register()
    records=read(here/'CarrierRings.json')
    def load(name):
        doc=App.openDocument(str(here/(name+'.FCStd')))
        out={o.Name:o.Shape.copy() for o in doc.Objects}
        App.closeDocument(doc.Name)
        return out
    bearings=load('CarrierBearings')
    rings=load('CarrierRings')
    def box(q):return q.optimalBoundingBox(False)
    def place(q,x,y,z):
        result=q.copy()
        b=box(q)
        result.translate(v(x-b.Center.x,y-b.Center.y,z-b.ZMin))
        return result
    def area(q,h):
        return max((f for f in q.Faces if abs(f.BoundBox.ZMin-h)<1.e-5 and abs(f.BoundBox.ZMax-h)<1.e-5),
                   key=lambda f:f.Area)
    out={}
    fine='PET91533226300'
    for k in ('PET99905902700','PET99905902702'):
        cone,cup,cage=(bearings[k+role] for role in ('Cone','Cup','Cage'))
        b=box(cone)
        x,y=b.Center.x,b.Center.y
        back=area(cone,b.ZMax)
        journal=Part.makeCylinder(25,30,v(x,y,b.ZMin))
        trials={}
        for key,s in rings.items():
            h=records[key]['dimensions']['height']
            q=place(s,x,y,b.ZMax)
            # All other bearing solids stop short of this plane.
            others=[p for name,p in bearings.items() if name.startswith(k) and name!=k+'Cone']
            assert max(box(p).ZMax for p in others)<b.ZMax-.49999
            gap=q.distToShape(journal)[0]
            assert abs(gap-.5)<1.e-5 and not q.common(cone).Solids
            land=area(q,b.ZMax)
            contact=land.common(back).Area
            assert abs(contact-pi*(31**2-26.02**2))<.001
            trial=dict(journalGap=round(gap,5),contact=round(contact,5),ringFace=round(land.Area,5))
            if key!=fine:
                # The plate orders differ. Exercise both orders.
                for a,c in [(s,rings[fine]),(rings[fine],s)]:
                    first=place(a,x,y,b.ZMax)
                    second=place(c,x,y,box(first).ZMax)
                    assert abs(box(second).ZMax-b.ZMax-h-.25)<1.e-5
                    assert not first.common(second).Solids and first.distToShape(second)[0]<1.e-6
                trial['bothOrders']=round(h+.25,3)
            trials[key]=trial
        # A reversed test at the projecting cage end must collide.
        reverse=place(rings['PET91533226513'],x,y,b.ZMin-3.7)
        clash=reverse.common(cage)
        assert clash.isValid() and clash.Volume>1
        out[k]=dict(trials=trials,reversedCageOverlap=round(clash.Volume,5),
                    cageSetback=round(b.ZMax-box(cage).ZMax,6))
        print(k,trials['PET91533226513'],out[k]['reversedCageOverlap'],flush=True)
    save(here/'carrier-check.json',out)

if __name__=='__main__':check()
