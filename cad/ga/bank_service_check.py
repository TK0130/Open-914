"""Measure the interfaces again from their BReps, including a shift clearance sweep."""
from bank_service import *
from bank_cooling import neck_x,jy
from shift_motion import solve
from itertools import product

def inspect():
    bank,new,fixed,_=build_set()
    model={**bank,**new,**fixed}
    def gap(a,b):return round(model[a].distToShape(model[b])[0],5)
    gaps={}
    for pair in data(dest/'bank-context.json')['overlaps_mm3']:
        a,b=pair.split()
        b=b.replace('GASeatTin','GAPathTin').replace('FlowBranch','GAPathBranch')
        gaps[a+' '+b]=gap(a,b)
    for a,b in [('GAPathTinR','GAOffsetCaseR'),('GAPathTinL','GAFlapRod'),('GAPathPipeL','GAOffsetHeadL'),
                ('GAPathSignal','GasRailR'),('GAPathSignal','GAPathGasDelivery'),('GAPathBranchL','SupportBar'),
                ('GAPathPipeL','GAPathBranchL')]:
        gaps[a+' '+b]=gap(a,b)
    print('gaps',gaps,flush=True)
    def spheres(k,r):
        return [f.Surface.Center for f in model[k].Faces
                if isinstance(f.Surface,Part.Sphere) and abs(f.Surface.Radius-r)<.00001]
    rods={}
    for tag in ('IA','IB','EA','EB'):
        for h in 'LR':
            end=tag+h
            lower,=spheres('GATappet'+end,5.13)
            upper,=spheres('GAPathLever'+end,5.13)
            centers=spheres('GAPathPush'+end,5)
            error=max(min((c-p).Length for c in centers) for p in (lower,upper))
            rods[end]=dict(center_length_mm=round((upper-lower).Length,6),misalignment_mm=round(error,7),
                           axial_run_mm=round(upper.x-lower.x,4))
    print('rod sockets',rods,flush=True)
    seats={}
    for i in '1234':
        h='L' if int(i)<3 else 'R'
        # A ruled loft may encode a flat seat as a B-spline. Intersect the
        # seal's planar underside with the solid, independent of surface type.
        contact=sum(f.common(model['GAPathTin'+h]).Area for f in model['FireSeal'+i].Faces
                    if isinstance(f.Surface,Part.Plane) and abs(f.CenterOfMass.z-303.5)<.00001)
        seats[i]=dict(water_cap_mm2=round(contact,4),
                      cap_wire_mm=gap('GAPathWire'+i,'HTCap'+i),plug_wire_mm=gap('GAPathWire'+i,'FireEnd'+i))
    print('seals',seats,flush=True)
    branch=model['GAPathBranchL']
    faces={k:planar(branch,model[k]) for k in ('FlowPlateL','FlowHousing')}
    probes=[(box(1451,-257,42,4,32,20),'FlowPlateL'),(box(1292,-185,103,18,30,209),'FlowHousing'),
            (cyl(neck_x,-jy,97,16,60),'GAPathPipeL')]
    blocked={k:round(volume(q,branch)+volume(q,model[k]),5) for q,k in probes}
    travel=[]
    for dy,dx in product([0,-4,4],[0,-5,5,-10,10]):
        a=model['LinkRod'].copy()
        a.Placement=solve(dx,dy)['rear'].multiply(a.Placement)
        travel.append(dict(dx=dx,dy=dy,clearance_mm=round(min(a.distToShape(model[k])[0] for k in
            ['GAPathBranchL','GAPathPipeL','FlowSealL','FlowLidL','FlowScrew1L','FlowScrew2L']),5)))
    print('heater',faces,blocked,min(v['clearance_mm'] for v in travel),flush=True)
    report=dict(gap_mm=gaps,pushrods=rods,leads=seats,heater_contact_mm2=faces,blocked_mm3=blocked,shift=travel)
    (dest/'bank-service-check.json').write_text(json.dumps(report,indent=2)+'\n')
    assert min(gaps.values())>0 and all(v['center_length_mm']==260 and v['misalignment_mm']<.001 for v in rods.values())
    assert all(min(row.values())>0 for row in seats.values())
    assert not any(blocked.values()) and min(faces.values())>0 and min(v['clearance_mm'] for v in travel)>0
if __name__=='__main__':inspect()
