"""Independent trials of a partial withdrawal. No interpolation through failed positions."""
from link_check import *
from math import radians
# Distance along tube, rotation about engine X, pivot station along the original line.
trials=[(0,0,0),(15,.7,42),(19,1,40),(22,5,182),(26,7,188.5),
        (30,7,188.5),(40,7,188.5),(70,5,190),(104,4,190)]
def examine(base=None,report='link-service.json'):
    if base is None:base=get('InclinedFit')
    code,x,p,n=next(row for row in tracks(bank_x) if row[0]=='IA')
    origin=datum+bank_x*X+p
    out=[]
    for d,a,t in trials:
        pivot=origin+n*t
        c=cos(radians(a));s=sin(radians(a))
        y=pivot.y;z=pivot.z-datum.z
        row=dict(mm=d,deg=a,station=t,shift=list(n*d),
                 joint=[c,s,(y-d*n.y)*(1-c)+(z-d*n.z)*s,(z-d*n.z)*(1-c)-(y-d*n.y)*s],
                 checks={},hits=[])
        for stem in ('Tube','SealOuter','SealInner'):
            key='GASlope'+stem+'IAR'
            part=spun(moved(base[key],n*d),X,a,pivot)
            for k,q in base.items():
                if not k.endswith('R') or not k.startswith(('GASlopeCase','GASlopeHead','GAGrid')):continue
                if not q.BoundBox.intersect(part.BoundBox):continue
                gap=part.distToShape(q)[0]
                overlap=volume(part,q) if gap<.0001 else 0.
                row['checks'][key+' / '+k]=[round(gap,6),overlap]
                if overlap>1.e-5 and key not in row['hits']:row['hits'].append(key)
        print(d,row['hits'],min(row['checks'].values()),flush=True)
        out.append(row)
        (stage/'link-poses.json').write_text(json.dumps(out,indent=2))
    (dest/report).write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':examine()
