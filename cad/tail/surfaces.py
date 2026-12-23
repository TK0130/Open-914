"""Compare trimmed guard and rubber pad faces in both import directions."""
import json
import runpy
from pathlib import Path
here=Path(__file__).resolve().parent
compare=runpy.run_path(str(here.parent/'rear'/'surfaces.py'))['compare']
checks=json.loads((here/'exchange.json').read_text())
report={tag:compare(tag) for tag,row in checks.items() if row['adaptive_delta_mm3']>.1}
(here/'surfaces.json').write_text(json.dumps(report,indent=2)+'\n')
print(report)
