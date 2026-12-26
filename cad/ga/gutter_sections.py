"""Take true transverse and longitudinal cuts from the saved comparison."""
from tub_check import *
def cuts():
    pieces=read_set(dest/'GutterFit.FCStd',{'TroughSideR','SealSideR','FitE05','U01','SealCowl','F04','TankDivider'})
    out={}
    for name,axis,pos,keys in [('side',X,-560,['FitE05','TroughSideR','SealSideR']),
            ('rear',Y,0,['FitE05','U01','SealCowl','F04','TankDivider'])]:
        out[name]={}
        for k in keys:
            wires=pieces[k].slice(axis,pos)
            assert wires,k
            out[name][k]=[[[round(p.y if axis==X else p.x,4),round(p.z,4)]
                           for p in w.discretize(Deflection=.006)] for w in wires]
            print(k,len(wires),flush=True)
    (stage/'gutter-sections.json').write_text(json.dumps(out))
if __name__=='__main__':cuts()
