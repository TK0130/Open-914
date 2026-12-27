"""Distance bounds to each installed spring for an entire rocker stroke."""
from clip_set import *
from math import degrees,hypot

def inspect():
    base={**get('RailFit'),**get('ClipSet')}
    out={}
    for h,s in [('R',1),('L',-1)]:
        spring=base['GAClipSpring'+h]
        for code,x,p,n in tracks(bank_x):
            tag=code+h
            pivot=datum+V(0,s*318,-64)
            arm=Part.makeCompound([base[prefix+tag] for prefix in ['GARailArm','GALinkScrew','GALinkNut']])
            rod=base['GASlopePush'+tag]
            box=arm.optimalBoundingBox(False)
            peak=kin.fitting(tag)[0]
            assert peak<.29 and abs(p.y+260*n.y-318)<12
            radius=max(hypot(y-pivot.y,z-pivot.z) for y in (box.YMin,box.YMax) for z in (box.ZMin,box.ZMax))
            # Cup speed <= sqrt(12^2+27^2) per radian. Projected rod reach >250.
            # |dz| < 20, |d(rod angle)| < 20/250, |d(follower travel)| < 33.
            # Even at radius 266 the rod speed is below 55 mm/rad.
            def distance(a,kind):
                if kind=='arm':q=spun(arm,X,s*degrees(a),pivot)
                else:
                    rise,b=kin.rod(tag,a)
                    q=moved(spun(rod,X,s*degrees(b),datum+V(0,50*s,-98)),s*rise*Y)
                return q.distToShape(spring)[0]
            result={}
            for kind,speed in [('arm',radius),('rod',55.)]:
                intervals=[]
                def span(a,b):
                    m=(a+b)/2
                    d=distance(m,kind)
                    lower=d-speed*(b-a)/2
                    if lower>.001 or d<.001 or b-a<1.e-5:intervals.append([a,b,d,lower])
                    else:span(a,m);span(m,b)
                span(0,peak)
                result[kind]=dict(speed=speed,intervals=intervals,lower_mm=min(t[3] for t in intervals))
                print(tag,kind,len(intervals),result[kind]['lower_mm'],flush=True)
            out[tag]=result
    (dest/'clip-sweep.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':inspect()
