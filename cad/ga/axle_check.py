"""Reopen the installed comparison, test interfaces and sample thread flanks."""
from mount_check import bounds_of, volume, save
from tub_check import *

def thread_check(stud,nut,p,d):
    # Each cut traverses the threaded steel portion of the reopened nut.
    # Compare successive intervals of material, independent of BOP common.
    gaps=[]
    for u in [X,Z,-X,-Z]:
        for r in [6.45,6.88]:
            a=p+r*u
            tool=line(a+d*1.6,a+d*7.9)
            bands=[]
            for k,q in enumerate([stud,nut]):
                for e in q.common(tool).Edges:
                    ends=sorted((v.Point-p).dot(d) for v in e.Vertexes)
                    bands.append((*ends,k))
            bands.sort()
            assert len(bands)>=8,bands
            for (l,h,i),(x,y,j) in zip(bands,bands[1:]):
                assert i!=j and .035<x-h<.065,(r,u,bands)
                gaps.append(x-h)
    return dict(flanks=len(gaps),axial_clearance_mm=[round(f(gaps),5) for f in (min,max)])

def audit():
    revised=read_set(dest/'AxlePivots.FCStd')
    previous=read_set(dest/'Arms.FCStd')
    mounts=read_set(dest/'Mounts.FCStd')
    old=data(dest/'mount-check.json')
    keep={k:q for k,q in {**previous,**mounts}.items() if not k.startswith('TAEnd')}
    for side in 'RL':
        for k in ['RubberR','SportR','TubC06','RegSeat']:keep[k+side]=shape(k+side)
    boxes={k:bounds_of(q) for k,q in {**revised,**keep}.items()}
    pairs={}
    for key,q in revised.items():
        for other,s in keep.items():
            if boxes[key].intersect(boxes[other]):
                pairs[key+' '+other]=round(volume(q.common(s)),6)
                assert pairs[key+' '+other]<.001,(key,other,pairs[key+' '+other])
    report={}
    for side,n in [('R',1),('L',-1)]:
        for i,(tag,mount,sign) in enumerate([('In','JigR07',-n),('Out','TALink',n)]):
            k=tag+side
            stud,nut,insert=[revised['AP'+t+k] for t in ['End','Nut','Ring']]
            boss=keep[mount+side]
            washer=[] if i else [revised['APFlatIn'+side]]
            chain=[keep['TAShaft'+side],stud,boss,*washer,nut]
            gaps=[round(a.distToShape(b)[0],5) for a,b in zip(chain,chain[1:])]
            assert max(gaps)<.001,gaps
            d=sign*Y
            def end(q):
                box=bounds_of(q)
                return sorted((sign*box.YMin,sign*box.YMax))
            # Probe the seating shoulder 12 mm off axis.
            ref=V(1552,0,74)
            face=stud.common(line(ref,ref+800*n*Y))
            shoulder=end(face)[1]
            lo,hi=end(nut)
            length=end(stud)[1]-shoulder
            after=end(stud)[1]-hi
            before=end(previous['TAEnd'+k])[1]-hi
            assert abs(before-(old[side]['stud_exposure_mm'][i]-14-(0 if i else 2.5)))<.001
            assert abs(hi-lo-14)<.001 and abs(length-26)<.001 and after>=2.99
            assert lo<end(insert)[0]<end(insert)[1]<hi
            checks=thread_check(stud,nut,V(1540,0,74)+lo*d,d)
            report[k]=dict(shoulder_abs_y=round(abs(shoulder),4),stud_length_mm=round(length,4),
                nut_abs_y=sorted(round(abs(t),4) for t in [lo,hi]),seat_gaps_mm=gaps,
                old_projection_past_nut_mm=round(before,4),projection_past_nut_mm=round(after,4),
                **checks)
            print(k,report[k],flush=True)
    assert save('PivotAssembly',['Mounts','Arms','AxlePivots'],
        lambda k,g:not k.startswith('TAEnd'))==52
    (dest/'axlepivots-check.json').write_text(json.dumps(dict(
        stacks=report,external_pairs=len(revised)*len(keep),common_mm3=pairs),indent=2)+'\n')

if __name__=='__main__':audit()
