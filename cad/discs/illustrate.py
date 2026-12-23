"""Generate display-only cuts from the native disc geometry."""
from rotors import *
from build_parts import mesh
build=cad.parent/'build'
def render(name,parts,cut=False):
    data=[]
    mask=box(0,-160,-10,160,160,125)
    for key,q in parts:
        s=q.cut(mask) if cut else q
        if not s.Solids:continue
        c='#c7a570' if 'Cage' in key or 'Screw' in key else '#384953' if 'Body' in key else '#c1ccd5' if 'Roller' in key else '#959eaa'
        data.append(mesh(key,s,c,0))
    (build/('axle-'+name+('-cut' if cut else '')+'.json')).write_text(json.dumps(data))
a=[('Front',front())]
render('Front',a)
render('Front',a+bearing_set('Inner')+bearing_set('Outer')+bearing_set('Seal40'),True)
b=[('Rear',rear(72.5))]
render('Rear',b+screws(72.5))
render('Rear',b,True)
render('Screw',[('Screw',screw())])
