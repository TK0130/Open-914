"""Reopen both exports. Locate joint centers and check the prior pin in a loose fixture."""
from tub_check import *

def bounds(q):return q.optimalBoundingBox(False)
def common(a,b):return round(sum(abs(u.Volume) for u in a.common(b).Solids),6)
def gap(a,b):return round(a.distToShape(b)[0],5)
def balls(q):
    return [(f.Surface.Center,f.Surface.Radius) for f in q.Faces if isinstance(f.Surface,Part.Sphere)]
def screw(q,x,y):
    tool=line(V(x+3.6,y,10.1),V(x+3.6,y,23.4))
    return sorted(round(e.BoundBox.ZMin,5) for e in q.common(tool).Edges if e.BoundBox.ZLength>.35)
def comparison(shapes):
    meta=data(dest/'rearsway.json')
    meta.update(data(dest/'rearhardware.json'))
    doc=App.newDocument('SwayComparison')
    for k,q in shapes.items():
        t=doc.addObject('Part::Feature',k)
        t.Label=k+'  '+meta[k][0]
        t.Shape=q
        for name,value in dict(Tracker=meta[k][1],CADCategory='image reference CAD',DisplayColor=meta[k][2],
                     EvidencePath='cad/ga/README.md#rear-stabilizer').items():
            t.addProperty('App::PropertyString',name,'Open914')
            setattr(t,name,value)
    doc.recompute()
    doc.saveAs(str(dest/'SwayComparison.FCStd'))
    App.closeDocument(doc.Name)
    check=read_set(dest/'SwayComparison.FCStd')
    assert set(check)==set(shapes)
    for k,a in check.items():
        assert a.isValid() and len(a.Solids)==1
        assert (a.Solids[0].CenterOfMass-shapes[k].Solids[0].CenterOfMass).Length<.0001

def audit():
    original=read_set(dest/'RearSway.FCStd')
    source=read_set(dest/'RearHardware.FCStd')
    exported=Part.read(str(dest/'RearSway.step')).Solids
    assert len(exported)==len(original)==23
    bar=original['SwayBar']
    centers=sorted(balls(bar),key=lambda x:x[0].y)
    assert len(centers)==2
    end=bounds(bar)
    result=dict(bar_width=round(end.YLength,4),ball_pitch=round((centers[0][0]-centers[1][0]).Length,4))
    cut=bar.common(line(V(36,0,-30),V(36,0,30)))
    result['diameter']=round(bounds(cut).ZLength,4)
    assert result['diameter']==16
    fixture=dict(original)
    for side,n in [('R',1),('L',-1)]:
        q={k[4:-1]:a for k,a in original.items() if k.endswith(side)}
        top,inside=balls(q['Top'])[0]
        foot,low=balls(q['Foot'])[0]
        upper,r=centers[int(n>0)]
        assert (top-upper).Length<.0001
        pin=source['ShockPin'+side]
        lower,r2=balls(pin)[0]
        # Rotate rather than reflect the saved RH screw thread.
        pin=moved(spun(moved(pin,-lower),Z,-90*n),foot)
        fixture['ShockPin'+side]=q['Pin']=pin
        q['Bar']=bar
        assert (balls(pin)[0][0]-foot).Length<.0001
        contacts={}
        for a,b in [('Bar','Top'),('Pin','Foot'),('Link','Top'),('Link','Foot'),('Bar','Block'),
                    ('Block','Bow'),('Block','Base'),('Bow','Base'),('Patch','Base')]:
            contacts[a+' '+b]=gap(q[a],q[b])
        print('Joint checks',side,contacts,flush=True)
        for k in ('Bar Top','Pin Foot'):assert abs(contacts[k]-.25)<.002
        assert contacts['Patch Base']==1
        assert all(contacts[k]==0 for k in ('Link Top','Link Foot','Bar Block','Block Bow','Block Base','Bow Base'))
        overlaps={k:common(pin,a) for k,a in q.items() if k!='Pin' and bounds(a).intersect(bounds(pin))}
        assert max(overlaps.values())<.001
        holes=[]
        for j in (1,2):
            bolt,lock=q['Bolt'+str(j)],q['Lock'+str(j)]
            assert gap(lock,bolt)==gap(lock,q['Bow'])==0
            ext=bounds(bolt)
            x,y=ext.Center.x,ext.Center.y
            a=screw(bolt,x,y)
            twin=min(exported,key=lambda v:(v.CenterOfMass-bolt.Solids[0].CenterOfMass).Length)
            b=screw(twin,x,y)
            print('witness',a,b,flush=True)
            assert len(a)==len(b)>=8 and max(abs(i-j) for i,j in zip(a,b))<.002
            assert max(abs(i-1.25) for i in np.diff(a[1:-1]))<.002
            assert sum(common(cyl(x,y,10,4,14),q[k]) for k in ('Bow','Base'))<.001
            holes.append(dict(x=round(x,4),y=round(y,4),native=a,step=b,reach=round(ext.ZMax-bounds(lock).ZMin,4)))
        result[side]=dict(upper_center=list(top),lower_center=list(foot),sphere_diameters=[r*2,r2*2],
              pocket_diameters=[inside*2,low*2],link_pitch=round((top-foot).Length,4),
              gaps_mm=contacts,pin_overlap_mm3=overlaps,screws=holes)
        if side=='R':
            cuts={}
            for k in ('Bar','Pin','Link','Top','Foot'):
                cuts[k]=[[[p.y,p.z] for p in w.discretize(Deflection=.02)] for w in q[k].slice(X,top.x)]
            for k in ('Bar','Block','Base','Bow','Lock1','Lock2','Bolt1','Bolt2','Patch'):
                cuts['Support'+k]=[[[p.x,p.z] for p in w.discretize(Deflection=.015)] for w in q[k].slice(Y,holes[0]['y'])]
            (stage/'sway-sections.json').write_text(json.dumps(cuts))
    (dest/'sway-check.json').write_text(json.dumps(result,indent=2)+'\n')
    comparison(fixture)
if __name__=='__main__':audit()
