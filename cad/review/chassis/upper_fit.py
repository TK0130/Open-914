"""Join the upper stampings with the 91-solid lower chassis. All coordinates in mm."""
from forms import *
from fit_center import read
def collect(groups):
    out=[]
    for g in groups:
        doc=read(g)
        for key,name,c,vs,fs,dr in json.loads((build/(g+'-review.json')).read_text()):
            if key not in index:
                assert key in ['F02N','R17NR','R17NL']
                index[key]={'name':name,'row':'S24' if key=='F02N' else 'P298-29','reference':'Kit subcomponent. No additional PET row.'}
            delta=V(*dr)
            if g=='Upper':delta+=370*Z
            if g.startswith('Posts'):delta+=(155 if g.endswith('R') else -155)*Y
            if g.startswith('Wheelhouse'):delta+=(250 if g.endswith('R') else -250)*Y
            if g=='Targa':delta+=164*Z
            out.append((key,doc[key],delta,c))
    assert len(set(k for k,*_ in out))==len(out)
    return out
if __name__=='__main__':
    a=collect(['Cowl','Screen','PostsR','PostsL','WheelhouseR','WheelhouseL','Targa'])
    assert {k for k,*_ in a}=={k for k in index if k.startswith('U')}
    export('Upper',a,{'coordinates':'Global frame, X aft, Y right, Z up','rake_deg':34,'roof_gap_mm':638})
    b=collect(['Chassis','Upper'])
    assert len(b)==118
    export('Body',b,{'coordinates':'Global frame, X aft, Y right, Z up','original_keys':115,'extra_solids':3,
        'limitations':'No weld, seam continuity, glass, closure motion or dimensional validation.'})
