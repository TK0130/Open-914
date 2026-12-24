"""Export the valve drive in vehicle coordinates for separate inspection."""
from assembly import App,dest,export_checked,check_fit
source=App.openDocument(str(dest/'GA20.FCStd'))
drive=App.newDocument('ValveDrive')
for ob in source.Objects:
    if ob.StudyGroup in ('GA camshaft','GA pushrods','GA rockers'):
        item=drive.addObject('Part::Feature',ob.Name)
        item.Label=ob.Label
        item.Shape=ob.Shape.copy()
drive.recompute()
assert len(drive.Objects)==126
export_checked(dest/'ValveDrive.step',drive.Objects,check_fit)
App.closeDocument(drive.Name)
App.closeDocument(source.Name)
