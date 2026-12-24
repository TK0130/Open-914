"""Recheck independent rail section, existing attachment contacts and wheel solids."""
from tub_check import *
from rear_sections import inspect,slice_at,trace

def audit():
    fit=read_set(dest/'Returns.FCStd')
    fit.update(read_set(dest/'Arches.FCStd'))
    report={'upper_mount':inspect(fit['FitR12R']),'pairs_mm3':{},'joints_mm':{},'sections':{}}
    for s in 'RL':
        for key,neighbours in [('R06',['TubC06','RegSeat','R10','R11','FitU15','FitR07','FitR08']),
                              ('R07',['RegSeat']),('R08',['FitU15']),('R12',['R02','R03','FitU15']),
                              ('R13',['R02','FitU15','R17']),('R14',['R10','FitU15'])]:
            k='Fit'+key+s
            q=fit[k]
            for other in neighbours:
                j=other if other in ('R02','R03') else other+s
                a=fit[j] if j in fit else shape(j)
                if q.optimalBoundingBox(False).intersect(a.optimalBoundingBox(False)):
                    v=sum(abs(u.Volume) for u in q.common(a).Solids)
                    report['pairs_mm3'][k+' '+j]=round(v,5)
                    if v>.001:print('conflict',k,j,v,flush=True)
                if other in ('FitR07','FitR08','TubC06','RegSeat','R17'):
                    gap=q.distToShape(a)[0]
                    print('joint',k,j,gap,flush=True)
                    report['joints_mm'][k+' '+j]=round(gap,5)
    web=fit['FitR06R']
    y=slice_at(web,400).YMax
    cuts={'rail':trace(web)}
    for m in [0,10,30,50]:
        q=spun(shape('RubberRR'),X,m/60,V(1940,691.5,150))
        report['sections'][str(m)]=round(slice_at(q,400).YMin-y,5)
        if m in [0,30]:cuts['tire'+str(m)]=trace(q)
    (stage/'returns-cuts.json').write_text(json.dumps(cuts))
    (dest/'returns-joints.json').write_text(json.dumps(report,indent=2)+'\n')
    print(report['sections'])
    assert min(report['sections'].values())>7 and max(report['pairs_mm3'].values())<.001

if __name__=='__main__':audit()
