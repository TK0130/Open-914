from audit import *
parts=read_doc(folder/'Bucket.FCStd')
b={}
for i,(k,q) in enumerate(parts.items()):
    for key,p in list(parts.items())[:i]:
        compare(q,p,k+' '+key,b)
print('internal',b,flush=True)
shell=read_doc(folder.parent/'review/chassis/Vehicle/Vehicle.FCStd')
for k,q in parts.items():
    p=at(q,563,-364,187)
    bb=p.optimalBoundingBox(False)
    for key,s in shell.items():
        if bb.intersect(s.BoundBox) and bb.intersect(s.optimalBoundingBox(False)):
            print(k,key,flush=True);compare(p,s,k+' '+key,b)
(folder/'seat-checks.json').write_text(json.dumps(b,indent=2)+'\n')
