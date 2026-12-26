"""Small STEP with adjacent intake and exhaust groups in installed coordinates."""
from common import *
source=App.openDocument(str(dest/'GA20.FCStd'))
pair=App.newDocument('ValvePair')
for ob in source.Objects:
    if ob.StudyGroup=='GA valve gear' and ob.Name.endswith('AR'):
        item=pair.addObject('Part::Feature',ob.Name)
        item.Label=ob.Label
        item.Shape=ob.Shape.copy()
pair.recompute()
assert len(pair.Objects)==14
export_checked(dest/'ValvePair.step',pair.Objects)
App.closeDocument(pair.Name)
App.closeDocument(source.Name)
