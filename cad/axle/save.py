"""Assemble reviewed stages without discarding any product occurrence."""
from axial import *
from body_tools import export_checked
import shutil
data={}
for name in ['corner','arms','steering','column','calipers']:
    stage=json.loads((build/('ax-'+name+'.json')).read_text())
    assert not set(stage)&set(data)
    data.update(stage)
doc=App.newDocument('FrontAxle')
for k,(label,row,col,offset,group) in data.items():
    ob=doc.addObject('Part::Feature',k)
    ob.Shape=verify(getpart(k),k)
    ob.Label=k+'  '+label
    for prop,value in [('Tracker',row),('DisplayColor',col),('StudyGroup',group),('Evidence','Unmeasured. See cad/axle/README.md')]:
        ob.addProperty('App::PropertyString',prop,'Open914')
        setattr(ob,prop,value)
doc.recompute()
tmp=build/'AxleSet.FCStd'
doc.saveAs(str(tmp))
out=here/'FrontAxle.FCStd'
shutil.copyfile(tmp,out)
(here/'parts.json').write_text(json.dumps(data,indent=1)+'\n')
print('Saved',len(data),'solids',flush=True)
from exchange import check_fit
export_checked(here/'FrontAxle.step',doc.Objects,check_fit)
App.closeDocument(doc.Name)
check=read_doc(out)
assert set(check)==set(data)
for k,q in check.items():verify(q,k)
print('Reopened',len(check),'solids',flush=True)
