"""Compare actual tubes and relaxed rings against the four lower head fasteners per bank."""
from port_fit import *
from front_comparison import check

def inspect():
    refs=read_set(dest/'BoxFit.FCStd')
    data_out={}
    for s,h in ((1,'R'),(-1,'L')):
        for code,x,p,n in ways(bank_x):
            tag=code+h
            axis=V(s*n.x,s*n.y,n.z)
            fixed={k:q for k,q in refs.items() if k.endswith(h) and k.startswith(('GAStud','GAWasher','GANut'))}
            rows={}
            for distance in [0,65,75]:
                shapes={'GAPath'+stem+tag:moved(refs['GAPath'+stem+tag],distance*axis)
                        for stem in ('Tube','SealOuter','SealInner')}
                table=check(shapes,fixed)
                rows[distance]={k:v for k,v in table.items() if v>.001}
            data_out[tag]=dict(axis=list(axis),conflicts_mm3=rows)
            print(tag,rows,flush=True)
    (dest/'port-pull.json').write_text(json.dumps(data_out,indent=2)+'\n')
if __name__=='__main__':inspect()
