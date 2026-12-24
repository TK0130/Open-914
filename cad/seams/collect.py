"""Collect round-trip and mesh checks for the 11 installed revisions."""
from pathlib import Path
import json

here=Path(__file__).resolve().parent
work=here.parents[1]/'build/seams'
report={}
for r in json.loads((here.parent/'master/parts.json').read_text()):
    if r['evidence']!='cad/seams/README.md':continue
    k=r['key']
    files={name:work/(name+'-'+k+'.json') for name in ('Seams','Open914')}
    files['mesh']=work/(k+'-mesh.json')
    report[k]={name:json.loads(f.read_text()) for name,f in files.items()}
    print(k,report[k]['mesh']['closed'],report[k]['Open914']['volume_delta_mm3'])
assert len(report)==11
(here/'checks.json').write_text(json.dumps(report,indent=2)+'\n')
