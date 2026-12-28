"""Axial stack at the four GA bores with free service rings, no head movement committed."""
from build import App,Part,here,v,X,Y,Z,register,save,pi,cyl

def check():
    data=register()
    def load(name,prefix):
        doc=App.openDocument(str(here.parent/'ga'/(name+'.FCStd')))
        result={o.Name[len(prefix):]:o.Shape.copy() for o in doc.Objects if o.Name.startswith(prefix)}
        App.closeDocument(doc.Name)
        return result
    heads=load('PortJoints','GAThermHead')
    cases=load('GridCase','GAGridCase')
    barrels=load('GridBarrels','GAGridBarrel')
    doc=App.openDocument(str(here/'CylinderRings.FCStd'))
    def ring(key,x,y,z,hand):
        q=doc.getObject('PET'+key).Shape.copy()
        q.translate(-q.optimalBoundingBox(False).Center)
        q.rotate(v(),X,-90*hand)
        w=data['PET'+key]['dimensions']['height']
        q.translate(v(x,hand*(y+w/2),z))
        return q
    def face(q,r):
        return max((f for f in q.Faces if isinstance(f.Surface,Part.Cylinder)
                    and abs(f.Surface.Radius-r)<.001 and abs(f.Surface.Axis.y)>.99),key=lambda f:f.Area)
    def volume(a,b):
        common=a.common(b)
        assert common.isValid()
        return round(sum(t.Volume for t in common.Solids),6)
    def contact(ring,part):
        # Positive area requires a common planar patch. Use the actual
        # annular face instead of crediting the bore chamfer or fin edge.
        total=0.
        for f in ring.Faces:
            if not isinstance(f.Surface,Part.Plane):continue
            for face2 in part.Faces:
                if isinstance(face2.Surface,Part.Plane):
                    if abs(face2.Surface.Axis.y)>.9999 and abs(f.CenterOfMass.y-face2.CenterOfMass.y)<1.e-5:
                        total+=f.common(face2).Area
        return round(total,5)
    def move(q,y):
        s=q.copy()
        s.translate(y*Y)
        return s
    def limit(q,r,x,hand):
        hits=[f.BoundBox for f in q.Faces if isinstance(f.Surface,Part.Cylinder)
              and abs(f.Surface.Radius-r)<.001 and abs(f.Surface.Center.x-x)<.001]
        assert hits
        return round(max(max(b.YMin*hand,b.YMax*hand) for b in hits),5)
    result={}
    for k,q in barrels.items():
        s=1 if k[0]=='R' else -1
        h,c=heads[k[0]],cases[k[0]]
        axis=face(q,47).Surface.Center
        x,z=axis.x,axis.z
        base=limit(q,50,x,s)
        bb=q.optimalBoundingBox(False)
        deck=round(max(s*y for y in [bb.YMax,bb.YMin]),5)
        foot=limit(c,50.13,x,s)
        roof=limit(h,52.65,x,s)
        t=data['PET021101341A']['dimensions']['height']
        u=data['PET039101343B']['dimensions']['height']
        y=foot+t-base
        delta=round(deck+y+u-roof,5)
        ringA=ring('021101341A',x,foot,z,s)
        ringB=ring('039101343B',x,deck,z,s)
        collisions=dict(baseIntoBarrel=volume(ringA,q),headIntoCasting=volume(ringB,h))
        shifted=move(q,s*y)
        shiftedHead=move(h,s*delta)
        ringTop=move(ringB,s*y)
        test=dict(baseCase=volume(ringA,c),baseBarrel=volume(ringA,shifted),
                  headBarrel=volume(ringTop,shifted),headCasting=volume(ringTop,shiftedHead))
        areas=dict(baseCase=contact(ringA,c),baseBarrel=contact(ringA,shifted),
                   headBarrel=contact(ringTop,shifted),headCasting=contact(ringTop,shiftedHead))
        result[k]=dict(contactMm2=areas,axis=[round(x,5),round(z,5)],bottom=base,deck=deck,caseSeat=foot,
                       headSeat=roof,barrelDelta=round(y,5),headDelta=delta,initial=collisions,trial=test)
        print(k,result[k],flush=True)
    App.closeDocument(doc.Name)
    assert len(result)==4
    save(here/'cylinder-check.json',result)
if __name__=='__main__':check()
