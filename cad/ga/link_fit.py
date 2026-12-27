"""Register the rocker hardware at zero cam rise and check previous parts."""
from inclined_fit import *
from link_gear import kin

def examine():
    parts=get('LinkGear')
    base=get('InclinedFit')
    assert len(base)==184 and len(parts)==36
    tests=check(parts,base)
    print(len(tests),max(tests.values()),flush=True)
    (dest/'link-fit.json').write_text(json.dumps(tests,indent=2)+'\n')
    assert max(tests.values())<.001
    save('LinkFit',{**base,**parts},[k.lower() for k in groups]+['linkgear'],'ga-rocker-linkage')
if __name__=='__main__':examine()
