"""Audit the review against the pre-review occurrence manifests. Run after register.py."""
from pathlib import Path
from collections import Counter
import json
import re
from urllib.parse import unquote

base=Path(__file__).resolve().parent
cad=base.parents[1]
def read(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))

original={r['key']:r for f in cad.glob('*manifest.json') for r in read(f)}
assembled=read(base/'Vehicle'/'check.json')
parts={r['key']:r for r in assembled['parts']}
inventory=read(base/'coverage.json')
covered={r['key'] for r in inventory}
assert covered==set(original) and len(covered)==len(inventory)==294
assert set(parts)==covered|{'F02N','R17NL','R17NR'} and len(assembled['parts'])==297
assert assembled['checks']['overlaps_above_0_01_mm3']==0
groups={p.parent.name:read(p)['parts'] for p in base.glob('*/check.json')}
assert set(groups)=={g for r in inventory for g in r['groups']}
assert len(set(p['source_group'] for p in parts.values()))==49
checked=set()
for group,rows in groups.items():
    assert len(rows)==len({r['key'] for r in rows})
    for ext in ('.step','.FCStd'):
        assert (base/group/(group+ext)).stat().st_size>1000
    for row in rows:
        assert row['volume_mm3']>0 and min(row['size_mm'])>0
        checked.add((row['key'],group))
for r in inventory:
    k=r['key'];prior=original[k];new=parts[k]
    assert 'Vehicle' in r['groups'] and r['state']!='Queued'
    assert all((k,g) in checked for g in r['groups'])
    assert r['row']==prior['row']==new['row']
    if k!='R15':
        # A geometry change is required for this pass. Its magnitude is not a measure of accuracy.
        assert abs(prior['volume_mm3']-new['volume_mm3'])>.1,k
for name in re.findall(r'\]\(([^)]+)\)',(base/'README.md').read_text(encoding='utf-8-sig')):
    if not name.startswith('http'):assert (base/unquote(name.split('#')[0])).is_file(),name
print(len(groups),'review groups,',len(parts),'assembled solids and',len(original),'original occurrences.')
print(Counter(r['state'] for r in inventory))

