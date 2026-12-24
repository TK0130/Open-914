"""Independently sample the lower joint cross where quadrature differs."""
from pathlib import Path
import json,runpy
here=Path(__file__).resolve().parent
compare=runpy.run_path(str(here.parent/'rear/surfaces.py'))['compare']
checks=json.loads((here/'exchange.json').read_text())
report={tag:compare(tag) for tag,r in checks.items() if r['adaptive_delta_mm3']>.1}
print(report)
(here/'surfaces.json').write_text(json.dumps(report,indent=2)+'\n')
