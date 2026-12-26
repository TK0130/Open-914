"""Export the oil service parts in vehicle coordinates for separate inspection."""
from assembly import App,dest,export_checked,check_fit
source=App.openDocument(str(dest/'GA20.FCStd'))
drive=App.newDocument('Lubrication')
for ob in source.Objects:
    if ob.StudyGroup in ['GA oil pump','GA oil filter','GA oil pressure','GA strainer','GA temperature sender']:
        item=drive.addObject('Part::Feature',ob.Name)
        item.Label=ob.Label
        item.Shape=ob.Shape.copy()
drive.recompute()
assert len(drive.Objects)==71
export_checked(dest/'Lubrication.step',drive.Objects,check_fit)
App.closeDocument(drive.Name)
App.closeDocument(source.Name)
