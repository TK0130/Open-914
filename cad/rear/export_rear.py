"""Save the replacement panels and the complete closed set, followed by STEP checks."""
from check import changed,out
from export_set import save
import sys
parts=changed()
for label,keys in [('QuarterR',['E02R']),('QuarterL',['E02L']),('Deck',['E08','E09']),('RearPad',['B06']),('RearSet',list(parts))]:
    if len(sys.argv)==1 or label in sys.argv[1:]:
        save(label,{k:parts[k] for k in keys},out)
