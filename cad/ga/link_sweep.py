"""Bound the rotating rocker group across every angle between base and peak lift."""
from link_check import *
from math import hypot
def inspect(base=None,report='link-sweep.json'):
    if base is None:base={**get('InclinedFit'),**get('LinkGear')}
    result={}
    for h,s in [('R',1),('L',-1)]:
        for code,x,p,n in tracks(bank_x):
            tag=code+h
            pivot=datum+V(0,s*kin.pivot_y,kin.pivot_z)
            arm=Part.makeCompound([base['GALink'+stem+tag] for stem in ['Arm','Screw','Nut']])
            fixed=Part.makeCompound([base[k] for k in ('GASlopeHead'+h,'GAFormCover'+h,'GAFormCork'+h)]+
                [q for k,q in base.items() if k.endswith(h) and k.startswith(('GAGridNut','GAGridStud','GAGridWasher','GABenchStud','GABenchBlock'))])
            box=arm.optimalBoundingBox(False)
            speed=max(hypot(y-pivot.y,z-pivot.z) for y in (box.YMin,box.YMax) for z in (box.ZMin,box.ZMax))
            hi=kin.fitting(tag)[0]
            samples={};intervals=[]
            def gap(a):
                if a not in samples:
                    body=spun(arm,X,s*degrees(a),pivot)
                    d=body.distToShape(fixed)[0]
                    samples[a]=[d,volume(body,fixed) if d<1.e-5 else 0.]
                return samples[a][0]
            def span(a,b):
                mid=(a+b)/2
                d=gap(mid)
                lower=d-speed*(b-a)/2
                if lower>.001 or d<.001 or b-a<1.e-5:intervals.append([a,b,mid,d,lower])
                else:span(a,mid);span(mid,b)
            gap(0);gap(hi)
            span(0,hi)
            result[tag]=dict(radius_mm=speed,peak_rad=hi,
                samples=[[a,*v] for a,v in sorted(samples.items())],bounds=intervals,
                lower_mm=min(r[-1] for r in intervals))
            print(tag,len(samples),result[tag]['lower_mm'],min(samples.values()),flush=True)
    (dest/report).write_text(json.dumps(result,indent=2)+'\n')
if __name__=='__main__':inspect()
