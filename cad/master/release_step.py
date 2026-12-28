"""Rebuild the two public STEP downloads from the viewer's installed selection.

Run node cad/master/step-inventory.cjs first. Run this file in FreeCAD Python
once per variant. Use --check in a fresh process to reopen the result.
"""
from pathlib import Path
import sys, json, zipfile, argparse, hashlib, re
from collections import Counter
import FreeCAD as App
import Part, Import

root=Path(__file__).resolve().parents[2]
out=root/'build'
here=root/'cad/master'
parts=json.loads((out/'step-installed.json').read_text(encoding='utf8'))
assert len(parts)==len({p['key'] for p in parts})==1782
names={'complete':'Open914-complete','roller':'Open914-without-drivetrain'}

def remove(p):
    k,g=p['key'],p['group']
    if g=='Registered carrier':
        return not re.fullmatch(r'Reg(Seat|Base|Fix[12]|Pad[12]|Lock[12])[LR]',k)
    if g=='Rear fuel plumbing':return k!='RouteShelf'
    if g=='Transmission mounts':return k.startswith(('HangBolt','HangWasher','HangCup','HangBase','HangNut'))
    return (g.startswith(('GA ','D-Jet ','Registered Heat exchanger ','Registered GA ','Registered Exhaust ',
                          'Heat exchanger ','Air path ')) or
            g in {'Clutch','Transaxle','Gearbox outputs','Half-shafts','Registered crankcase',
                  'Engine bar details','Side shift linkage','Socket trial','Rear fuel pump','Pump strap fittings',
                  'Fuel hose clips','Filter and return branch','Auxiliary heater blower','Heater supply',
                  'Heater valves and ducts'})

def selection(variant):
    rows=[p for p in parts if variant=='complete' or not remove(p)]
    keys={r['key'] for r in rows}
    assert {'HeatTunnel','HeatWall','R02','RouteShelf','RegUpper','RegSeatL','RegSeatR',
            'HangSaddleL','HangSaddleR','RearHubR','RearStubL','SportFR','RubberRL','DashStrip'}<=keys
    assert all((k in keys)==(variant=='complete') for k in
               ['HalfShaftL','HalfShaftR','SupportBar'])
    assert {r['group'] for r in rows}.isdisjoint({'Transaxle','Half-shafts','Clutch'})==(variant=='roller')
    return rows

def generate(variant):
    rows=selection(variant)
    master={o['key']:o['native'] for o in json.loads((here/'parts.json').read_text(encoding='utf8')) if o['base']}
    doc=App.newDocument('Open914')
    used=Counter()
    with zipfile.ZipFile(here/'Open914.FCStd') as body, zipfile.ZipFile(root/'cad/ga/InductionDrive.FCStd') as drive, \
         zipfile.ZipFile(root/'cad/ga/DashSeal.FCStd') as dash:
        for r in rows:
            k=r['key']
            file=k+'.Shape.brp'
            if file in drive.NameToInfo:z=drive
            elif k=='DashStrip':z=dash
            else:z=body;file=master[k]+'.Shape.brp'
            used[Path(z.filename).stem]+=1
            # The registered assembly already has its seat and cabin shifts.
            q=Part.Shape()
            q.importBrepFromString(z.read(file).decode('ascii'))
            assert len(q.Solids)==1 and not q.isNull(),k
            o=doc.addObject('Part::Feature',k)
            o.Label=k+'  '+r['name']
            o.Shape=q
    doc.recompute()
    assert len(doc.Objects)==len(rows)
    print(variant,len(rows),used,flush=True)
    Import.export(doc.Objects,str(out/(names[variant]+'.step')))
    App.closeDocument(doc.Name)

def audit(variant):
    file=out/(names[variant]+'.step')
    rows=selection(variant)
    data=file.read_bytes()
    assert data.startswith(b'ISO-10303-21;') and data.rstrip().endswith(b'END-ISO-10303-21;')
    labels=re.findall(rb" = PRODUCT\(\s*'([A-Za-z0-9_]+)  ",data)
    assert Counter(k.decode() for k in labels)==Counter(r['key'] for r in rows),(len(labels),len(rows))
    digest=hashlib.sha256(data).hexdigest()
    del data
    assembly=Part.read(str(file))
    count=len(assembly.Solids)
    assert count==len(rows),count
    bb=assembly.optimalBoundingBox(False)
    report=dict(file=file.name,sha256=digest,bytes=file.stat().st_size,solids=count,
                span_mm=[round(x,3) for x in (bb.XLength,bb.YLength,bb.ZLength)],
                sources=dict(Counter(p['group'] for p in rows)),
                omitted=[p['key'] for p in parts if variant=='roller' and remove(p)])
    (out/(names[variant]+'.json')).write_text(json.dumps(report,indent=2)+'\n')
    print(file.name,count,digest,report['span_mm'],flush=True)

if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('variant',choices=names)
    cli.add_argument('--check',action='store_true')
    args=cli.parse_args()
    (audit if args.check else generate)(args.variant)
