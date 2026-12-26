"""Repeat the 720 degree timing and BRep interface tests using the forged sockets."""
from box_fit import *

def run():
    model,items=inputs()
    for k,q in kit().items():
        old=earlier(k)
        items[old]=q
        if old in model:model[old]=q
    validate(model,items,'box-check.json')
    observations={}
    for st,(_,offset,num) in cy.order.items():
        for kind in 'IE':
            tag=kind+st
            def at(key,t):
                name='GA'+key+tag
                return pose(name,model[name],offset+t)
            peak=sum(cy.spec[kind][:2])/2
            for label,t in [('base',0),('flank',peak-65),('peak',peak)]:
                arm=at('PathLever',t)
                for part in ('Valve','Retainer','Adjust','Locknut','Lock1','Lock2'):
                    target=at(part,t)
                    gap=arm.distToShape(target)[0]
                    v=volume(arm,target) if gap<.001 else 0.
                    observations[tag+' '+label+' '+part]=[round(gap,6),v]
                    if v>.001:print('interference',tag,label,part,v,flush=True)
    (dest/'box-train.json').write_text(json.dumps(observations,indent=2)+'\n')
    assert max(v[1] for v in observations.values())<.001
if __name__=='__main__':run()
