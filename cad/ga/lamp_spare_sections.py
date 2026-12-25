"""Extract longitudinal sections from the saved alternative CAD studies."""
from tub_check import *
def cut(s,y):
    return [[[round(p.x,4),round(p.z,4)] for p in w.discretize(Deflection=.05)] for w in s.slice(Y,y)]
def inspect():
    s=read_set(dest/'SpareFit.FCStd')
    p=read_set(dest/'LampFit.FCStd')
    q=read_set(dest/'FrontBayFit.FCStd')
    m=data(dest/'lamp-motion.json')
    spare={k:cut(v,0) for k,v in {**s,'F04':q['F04'],'LiftNose':p['LiftNose']}.items()}
    fixed={k:cut(p[k],522) for k in ['LiftNose','LiftWellR','F05R','BrowR','TroughStepR']}
    lamp=[]
    for i in [0,15,30]:
        row=m['poses'][i]
        solids={k:cut(spun(p[k],Y,row['angle'],V(*m['axis'])),522)
                for k,g in m['moving'].items() if g=='pod' and k.endswith('R')}
        lamp.append(dict(angle=row['angle'],solids=solids))
    (build/'ga/lamp-spare-sections.json').write_text(json.dumps(dict(spare=spare,fixed=fixed,lamp=lamp,
            pivot=m['axis'],previous=cut(q['NosePanel'],522))))
if __name__=='__main__':inspect()
