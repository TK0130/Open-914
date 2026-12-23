"""Run the OpenCascade boolean-operation geometry checks on the saved solids."""
from compile_panels import *
doc=App.openDocument(str(here/'Outer.FCStd'))
assert len(doc.Objects)==16
for ob in doc.Objects:
    q=check(ob.Shape,ob.Name)
    q.check(True)
    print(ob.Name,len(q.Faces),'BOP valid',flush=True)
App.closeDocument(doc.Name)
