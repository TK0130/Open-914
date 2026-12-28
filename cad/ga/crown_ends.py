"""Parked rear module. Keep the crown radius and restore the original front sill station."""
from rear_car import *
from arches import cz as sill_z

def crowns():
    old=read_set(dest/'Arches.FCStd')
    for side,n in [('R',1),('L',-1)]:
        key='FitU14'+side
        name,row,col,offset,_=data(dest/'arches.json')[key]
        # With the axle centre at Z150 the former radial end crosses the
        # rocker at Z158. Retain the previous Z160 termination at the front.
        window=box(1400,680 if n==1 else -860,100,300,180,sill_z-100)
        q=old[key].cut(window)
        assert 0<old[key].Volume-q.Volume<1700 and len(q.Solids)==1
        add('OCCrown'+side,name+' with sill return',row,q,col,V(*offset),'Rear crown fit')
    save_study('CrownEnds',.035,check_fit)

def final_use(k,g=None):return use(k,g) and not k.startswith('FitU14')
def assemble():
    assert save('RearModule',files+['CrownEnds'],final_use)==94
    report=data(dest/'rear-car.json')
    prior=report['conflicts_mm3']
    assert set(prior)=={'FitU14R B11R','FitU14L B11L'},prior
    q=read_set(dest/'CrownEnds.FCStd')
    old=read_set(dest/'Arches.FCStd')
    # A trim only subtracts material. Every previously disjoint pair
    # remains disjoint. Verify that fact on the reopened geometry, then
    # explicitly retest the two rocker contacts and nearest tire and rim.
    check={}
    for s in 'RL':
        a=q['OCCrown'+s]
        b=old['FitU14'+s]
        excess=volume(a.cut(b))
        assert excess<.001
        neighbors={}
        for k in ['B11'+s,'RubberR'+s,'SportR'+s]:
            neighbor=original(body,k)
            vol=volume(a.common(neighbor))
            assert vol<.001
            neighbors[k]=round(vol,6)
        gap=a.distToShape(original(body,'B11'+s))[0]
        assert abs(gap-2)<.001
        check[s]=dict(rocker_gap_mm=round(gap,5),new_material_mm3=excess,
                      removed_mm3=round(b.Volume-a.Volume,5),common_mm3=neighbors)
    (dest/'crownends-check.json').write_text(json.dumps(check,indent=2)+'\n')

if __name__=='__main__':
    if 'assemble' in sys.argv:assemble()
    else:crowns()
