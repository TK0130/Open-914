"""Compare both banks with the earlier release and withdrawal poses, without rescaling."""
from thermal_fit import *
from service_flex import poses,flexure,hinge
import link_sweep

def fixture():
    heads,fixed,new=assembly()
    return ({**heads,**{k:q for k,q in new.items() if k.startswith('GAThermHead')}},
            {**fixed,**{k:q for k,q in new.items() if not k.startswith('GAThermHead')}})

def release():
    base,ext=fixture()
    result={}
    wire={lift:flexure(lift)[0] for lift in set(d for a,d in poses)}
    for h,s in [('L',-1),('R',1)]:
        fixed={**ext,**{k:base[k] for k in ('GAThermHead'+h,'GARailCork'+h,'GARailCover'+h)}}
        fixed={k:q for k,q in fixed.items() if k.endswith(h)}
        bounds={k:q.optimalBoundingBox(False) for k,q in fixed.items()}
        rows=[]
        for a,d in poses:
            q=moved(wire[d],bank_x*X)
            pivot=datum+V(s*bank_x,s*282,hinge)
            trial_wire=spun(moved(q if s>0 else spun(q,Z,180),datum),X,-s*a,pivot)
            box=trial_wire.optimalBoundingBox(False)
            tests={k:volume(trial_wire,p) for k,p in fixed.items() if box.intersect(bounds[k])}
            hits=[k for k,v in tests.items() if v>.001]
            rows.append(dict(deg=a,lift_mm=d,checks_mm3=tests,hits=hits))
            print(h,a,hits,flush=True)
        result[h]=rows
    (dest/'thermal-release.json').write_text(json.dumps(result,indent=2)+'\n')

def rocker():
    base,_=fixture()
    # Translate study keys to the earlier continuous rocker travel checker.
    aliases={k.replace('GAThermHead','GASlopeHead').replace('GARailArm','GALinkArm')
             .replace('GARail','GAForm').replace('GAClipBlock','GABenchBlock'):q for k,q in base.items()}
    assert len(aliases)==len(base)
    link_sweep.inspect(aliases,'thermal-stroke.json')

def withdrawal(tags):
    base,ext=fixture()
    for tag in tags:
        report=trial(tag,base,ext)
        s=1 if tag[-1]=='R' else -1
        p=next(p for code,x,p,n in tracks(bank_x) if code==tag[:2])
        pivot=datum+V(s*(bank_x+p.x),s*p.y,p.z)
        tubes={k:q for k,q in base.items() if k.endswith(tag) and k.startswith(('GASlopeTube','GASlopeSeal'))}
        fixed={k:q for k,q in {**base,**ext}.items() if k in report['obstacles']}
        assert len(tubes)==3 and len(fixed)==82
        bounds={k:q.optimalBoundingBox(False) for k,q in fixed.items()}
        # Where the interval envelope is positive or excluded by the expanded
        # box, the pair is separated. Confirm uncertain pairs on exact solids.
        candidates={k for step in report['stages'] for j,k,l,u,speed,d,b in step['checks'] if b<=0}
        candidates.update(k for k in fixed if k.startswith(('GAThermHead','GAThermEar','GAThermElbow')))
        report['witness']=[]
        for i in [0,8,16,24,32,40,48,56,64,68,72]:
            pt=report['samples'][i]
            tests={}
            for k,q in tubes.items():
                part=moved(spun(q,X,pt['deg'],pivot),V(*pt['shift']))
                box=part.optimalBoundingBox(False)
                for j in sorted(candidates):
                    if box.intersect(bounds[j]):tests[k+' '+j]=volume(part,fixed[j])
            hits=sorted({key for pair,v in tests.items() if v>.001 for key in pair.split()})
            report['witness'].append(dict(sample=i,checks_mm3=tests,hits=hits))
            print(tag,i,hits,flush=True)
        (dest/('thermal-'+tag+'.json')).write_text(json.dumps(report,separators=(',',':'))+'\n')
if __name__=='__main__':
    if sys.argv[1:]==['bail']:release()
    elif sys.argv[1:]==['rocker']:rocker()
    else:withdrawal(sys.argv[1:] or [k+h for h in 'RL' for k,_,_,_ in tracks(bank_x)])
