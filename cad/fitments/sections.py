"""Compare transverse seat sections in the aligned scan frame.

Use the centre strip to avoid torn edges. For each station, compare the
median visible scan position with the analytical centre of the cover panel.
"""
from seats import *
from sample import align
x,y,z=align().T
skin=surface('cover')
curve=skin.uIso(9)
p=np.array([list(curve.value(float(t))) for t in np.linspace(0,skin.bounds()[-1],5001)])
report={}
for name,axis,other,a,b,steps in [
        ('base',x,z,0,2,range(30,421,30)),('back',z,x,2,0,range(35,666,35))]:
    path=p[p[:,0]<432] if name=='base' else p[p[:,2]>30]
    assert np.all(np.diff(path[:,a])>0)
    rows=[]
    for u in steps:
        near=(abs(y)<25)&(abs(axis-u)<6)
        # Several lower sections contain the inner trim and the rear surface
        # as well. Separate clusters in the scan, without using CAD as a filter.
        vals=np.sort(other[near & ((other>-33) if name=='base' else (other>390))])
        bands=[chunk for chunk in np.split(vals,np.flatnonzero(np.diff(vals)>7)+1) if len(chunk)>=10]
        visible=bands[-1] if name=='base' else bands[0]
        ref=np.median(visible)
        design=np.interp(u,path[:,a],path[:,b])
        rows.append([u,int(len(visible)),round(float(ref),2),round(float(design),2),round(float(design-ref),2)])
    abs_error=np.abs(np.asarray(rows)[:,-1])
    report[name]=dict(stations=rows,median_abs_mm=round(float(np.median(abs_error)),3),max_abs_mm=float(max(abs_error)))
    print(name,len(rows),np.median(abs_error),max(abs_error))
(folder/'seat-sections.json').write_text(json.dumps(report,indent=1)+'\n')
