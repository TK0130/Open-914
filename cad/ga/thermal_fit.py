"""Build a separate GA comparison, retaining all previous parts outside the new interfaces."""
from thermal_ports import *
from itertools import combinations

def assembly():
    heads={k:q for k,q in get('PivotFit').items() if not k.startswith('GAPivotHead')}
    fixed={k:q for k,q in context().items() if not k.startswith(('GAOffsetHX','HXLower','HXElbow','HXSeal','HXEar'))}
    service=get('EngineServices')
    fixed.update({k:service[k] for k in ('HeatBoxL','HeatBoxR')})
    new={**get('PortJoints'),**get('HeatShell')}
    assert (len(heads),len(fixed),len(new))==(222,16,20)
    return heads,fixed,new

def inspect():
    heads,fixed,new=assembly()
    case={**heads,**fixed,**new}
    print('Assembly',len(case),flush=True)
    refs=[k.lower() for k in groups]+['linkgear','railbox','railarms','clipset','pivotbox','portjoints','heatshell']
    support={}
    for h in 'RL':
        for a in 'AB':
            tag=a+h
            pipe=new['GAThermPipe'+tag]
            ring=new['GAThermSeal'+tag]
            head=new['GAThermHead'+h]
            def seat(q,z):
                face=next(f for f in ring.Faces if f.BoundBox.ZLength<.001 and abs(f.CenterOfMass.z-z)<.001)
                return sum(face.common(f).Area for f in q.Faces if f.BoundBox.ZLength<.001 and abs(f.CenterOfMass.z-z)<.001 and f.BoundBox.intersect(face.BoundBox))
            support[tag]=dict(head_mm2=seat(head,120),pipe_mm2=seat(pipe,118),size_mm=[round(getattr(ring.optimalBoundingBox(False),k+'Length'),4) for k in 'XYZ'])
            print(tag,support[tag],flush=True)
    # Every cross-group pair involving a new shape, and the complete seated fixture
    # vs the retained service components. Intra-study checks are in the two fit reports.
    boxes={k:q.optimalBoundingBox(False) for k,q in case.items()}
    checks={}
    for k,l in combinations([*new,*fixed,*heads],2):
        if k in heads:break
        if k in fixed and l in fixed:continue
        if not boxes[k].intersect(boxes[l]):continue
        v=volume(case[k],case[l])
        checks[k+' '+l]=v
        if v>.001:print('clash',k,l,v,flush=True)
        if len(checks)%25==0:print('checked',len(checks),flush=True)
    conflicts={k:v for k,v in checks.items() if v>.001}
    print('pairs',len(checks),'conflicts',len(conflicts),flush=True)
    result=dict(kept=list(fixed),seats=support,pairs_mm3=checks,conflicts_mm3=conflicts)
    (dest/'thermal-fit.json').write_text(json.dumps(result,indent=2)+'\n')
    save('ThermalFit',case,refs+sources,'ga-exhaust-joints')
if __name__=='__main__':inspect()
