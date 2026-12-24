"""Wheel/body intersection audit on the revised body skins and the original test neighbourhood."""
from tub_check import *

def audit():
    fit=read_set(dest/'Returns.FCStd')
    fit.update(read_set(dest/'Skins.FCStd'))
    def get(k):return fit[k] if k in fit else shape(k)
    @lru_cache(None)
    def extent(k):return get(k).optimalBoundingBox(False)
    fit.update(read_set(dest/'Arches.FCStd'))
    results={}
    for angle in (0,30,50,10):
        checks={}
        for s,sign in [('R',1),('L',-1)]:
            for part in ('Sport','Rubber'):
                key=part+'R'+s
                q=spun(shape(key),X,sign*angle/60,V(1940,sign*691.5,150))
                b=q.optimalBoundingBox(False)
                for k in ['R02','R15','R16']+[p+s for p in ('FitR06','FitR07','FitR08','R10','R11',
                     'FitR12','FitR13','FitR14','FitU14','FitU15','U16','FitE02','B11')]:
                    if not b.intersect(extent(k)):continue
                    vol=sum(abs(u.Volume) for u in q.common(get(k)).Solids)
                    checks[key+' '+k]=round(vol,6)
                    print(-angle,key,k,vol,flush=True)
        results[str(-angle)]=checks
        (stage/'static-progress.json').write_text(json.dumps(results,indent=2))
    (dest/'static-wheels.json').write_text(json.dumps(results,indent=2)+'\n')
    assert all(max(r.values())<.001 for r in results.values())

if __name__=='__main__':audit()
