"""Native side sections at the first sampled cowl penetrations."""
from tub_check import *

def sections():
    q=read_set(dest/'HoodFit.FCStd',{'U01','HingeArmL','FitE05'})
    motion=data(dest/'hood-motion.json')
    axis=V(*motion['axis'])
    output=[]
    for k,angle in [('HingeArmL',62),('FitE05',76)]:
        def rotate(a):return spun(q[k],Y,a,axis)
        s=rotate(angle)
        clash=s.common(q['U01'])
        center=max(clash.Solids,key=lambda p:abs(p.Volume)).CenterOfMass
        print(k,center,flush=True)
        paths={}
        for key,solid in [('cowl',q['U01']),('earlier',rotate(angle-2)),('later',s),('contact',clash)]:
            cut=solid.slice(Y,center.y)
            assert cut and all(w.isClosed() for w in cut),key
            paths[key]=[[[round(p.x,5),round(p.z,5)] for p in w.discretize(Deflection=.003)] for w in cut]
        output.append(dict(part=k,angle=angle,center=list(center),paths=paths))
    (stage/'opening-sections.json').write_text(json.dumps(output))
if __name__=='__main__':sections()
