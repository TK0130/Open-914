"""Second integration for trimmed body panels after the STEP boundary check."""
import sys,json
from pathlib import Path
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'rear'))
from mass import volume,build
report={}
for key in ('FitE01R','FitE01L','FitE02R','FitE02L'):
    tag='Skins-'+key
    row=json.loads((build/(tag+'.fit')).read_text())
    a,x,_=volume(tag,'-source')
    b,y,_=volume(tag,'-reopened')
    row.update(adaptive_delta_mm3=abs(a-b),centroid_delta_mm=x.Distance(y))
    print(key,row,flush=True)
    report[key]=row
(here/'skins-exchange.json').write_text(json.dumps(report,indent=2)+'\n')
assert all(r['edge_mm']<.001 and r['adaptive_delta_mm3']<.1 and r['centroid_delta_mm']<.001 for r in report.values())
