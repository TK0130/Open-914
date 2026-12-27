"""Verify both sides of the gasket and register the new parts at closed valves."""
from link_fit import *

def stack():
    base={k:q for k,q in get('LinkFit').items() if not k.startswith(('GASlopeHead','GAForm','GALinkArm'))}
    fresh={**get('RailBox'),**get('RailArms')}
    return base,fresh

def examine():
    base,fresh=stack()
    assert len(base)==206 and len(fresh)==14
    faces={}
    for h in 'LR':
        gasket=fresh['GARailCork'+h]
        head=fresh['GARailHead'+h]
        cover=fresh['GARailCover'+h]
        faces[h]=dict(casting=contact(gasket,head,308),pressing=contact(gasket,cover,312))
    print(faces,flush=True)
    tests=check(fresh,base)
    tests.update(check(get('RailArms'),get('RailBox')))
    print(len(tests),max(tests.values()),flush=True)
    (dest/'rail-fit.json').write_text(json.dumps(dict(support=faces,pairs_mm3=tests),indent=2)+'\n')
    assert max(tests.values())<.001
    save('RailFit',{**base,**fresh},[k.lower() for k in groups]+['linkgear','railbox','railarms'],'ga-rocker-housing')
if __name__=='__main__':examine()
