"""Internal audit of the parked 94-member rear module, in vehicle coordinates."""
from crown_ends import final_use
from rear_car import *

def audit():
    source={k:name for name in files+['CrownEnds'] for k in data(dest/(name.lower()+'.json')) if final_use(k)}
    assert len(source)==94
    # Reuse within-study pair reports, including the expensive screw/tap
    # and nut/stud pairs. Recheck all cross-study neighbors as solids.
    own={name:data(dest/(name.lower()+'-fit.json')) for name in set(source.values())}
    q={k:a for name in set(source.values()) for k,a in read_set(dest/(name+'.FCStd')).items() if k in source}
    assert q.keys()==source.keys()
    boxes={k:bounds_of(a) for k,a in q.items()}
    tested={}
    for k,j in itertools.combinations(sorted(q),2):
        if not boxes[k].intersect(boxes[j]):continue
        if source[k]==source[j]:
            lookup=own[source[k]]
            v=lookup.get(k+' '+j,lookup.get(j+' '+k))
            if v is None:v=volume(q[k].common(q[j]))
        else:v=volume(q[k].common(q[j]))
        if v>.001:print('HIT',k,j,v,flush=True)
        tested[k+' '+j]=round(v,6)
    print('Module',len(q),len(tested),max(tested.values()),flush=True)
    (dest/'rear-module-fit.json').write_text(json.dumps(tested,indent=2)+'\n')
    assert max(tested.values())<.001

if __name__=='__main__':audit()
