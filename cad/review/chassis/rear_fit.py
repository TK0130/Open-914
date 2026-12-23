"""Rear module. Reference positions in the 1974 layout, all interfaces provisional."""
from fit_center import read
from forms import *
def gather():
    out=[]
    for group in ['Engine','RailR','RailL','Battery','RearSides','Trunk','Pivots']:
        solids=read(group)
        for k,label,c,points,faces,dr in json.loads((build/(group+'-review.json')).read_text()):
            q=solids[k];offset=V(*dr)
            if k.startswith('R17N'):index[k]={'row':'P298-29','reference':'Repair insert','name':label}
            if group=='Battery':
                q=moved(q,V(1549,500,314-solids["R15"].optimalBoundingBox(False).ZMin));offset+=Z*140
            if group=='Trunk':offset+=Z*187
            if group=='Pivots':offset+=V(0,124 if k.endswith('R') else -124,0)
            if k.startswith('R12'):offset+=155*Z
            out.append((k,q,offset,c,group))
    return out
if __name__=='__main__':
    out=gather()
    shape={k:q for k,q,*_ in out}
    gap=shape['R10R'].distToShape(shape['R15'])[0]
    print('Battery foot gap',gap,flush=True)
    assert gap<.01
    export('RearModule',[(k,q,d,c) for k,q,d,c,_ in out],{'registration':'Approximate PET layout, EC and GA suffixes unresolved',
           'battery_xy_mm':[1549,500],'battery_foot_minimum_gap_mm':gap,'rear_floor_run_mm':778})
