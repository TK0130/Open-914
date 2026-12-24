"""Check installed clearance against nearby body panels on both sides.
Trim interfaces coincide by construction. See checkgrid.py for their audit.
"""
from audit import *
parts=read_doc(folder/'Bucket.FCStd')
b={}
shell=read_doc(folder.parent/'review/chassis/Vehicle/Vehicle.FCStd')
for sign,side in [(-1,'L'),(1,'R')]:
    for k,q in parts.items():
        p=at(q,563,sign*364,187)
        bb=p.optimalBoundingBox(False)
        for key,s in shell.items():
            if bb.intersect(s.BoundBox) and bb.intersect(s.optimalBoundingBox(False)):
                print(k,side,key,flush=True);compare(p,s,k+side+' '+key,b)
assert b and max(b.values())<.01
(folder/'seat-checks.json').write_text(json.dumps(b,indent=2)+'\n')
print(len(b),'seat-to-body comparisons',flush=True)
