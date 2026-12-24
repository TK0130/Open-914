"""Minimum distances at the front brakes, straight ahead, cold display pose."""
from axial import *
master=here.parent/'master'
doc=App.openDocument(str(master/'Open914.FCStd'))
gear={r['key']:r['native'] for r in json.loads((master/'parts.json').read_text()) if r['base']}
result={}
for side in 'LR':
    for a,b in [('LiningIn','FrontDisc'),('LiningOut','FrontDisc'),('Splash','FrontDisc'),
                ('CaliperIn','FrontDisc'),('CaliperOut','FrontDisc'),('CaliperOut','SportF'),
                ('PadSpring','BackingIn'),('PadSpring','BackingOut')]:
        x,y=[doc.getObject(gear[k+side]).Shape for k in (a,b)]
        dist=x.distToShape(y)[0]
        print(a,b,side,dist,flush=True)
        assert dist>.001
        if a.startswith('Lining'):assert abs(dist-.25)<1e-4
        result[a+side+' '+b+side]=round(dist,5)
App.closeDocument(doc.Name)
(here/'clearance.json').write_text(json.dumps(result,indent=2)+'\n')
