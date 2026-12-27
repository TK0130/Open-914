"""Trace exterior sightlines through the glazing using the actual tessellated parts in Blender."""
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from pathlib import Path
import json
import numpy as np

here=Path(__file__).resolve().parent
build=here.parents[1]/'build'
def mesh(key):
    source=build/('master-mesh' if key=='G01' else 'cabin')/(key+'.npz')
    with np.load(source) as m:
        return BVHTree.FromPolygons(m['v'].tolist(),m['f'].tolist(),all_triangles=True)
glass=mesh('G01')
hood=mesh('CrashPad')
cases={k:mesh(k+'Can') for k in ['Combi','Tach','Speed']}
centres=[(-498,640),(-378,660),(-258,640)]
rays=[]
for eye_y in [-1050,-675,-378,-75,300]:
    for eye_z in [1010,1310,1610]:
        eye=Vector((-830,eye_y,eye_z))
        counts={}
        for (name,case),(y,z) in zip(cases.items(),centres):
            passed=blocked=0
            for dy in range(-77,78,3):
                for dz in range(-84,85,3):
                    ray=(Vector((145,y+dy,z+dz))-eye).normalized()
                    hit=case.ray_cast(eye,ray)[3]
                    if hit is None or glass.ray_cast(eye,ray,hit)[0] is None:continue
                    passed+=1
                    if hood.ray_cast(eye,ray,hit)[0] is not None:blocked+=1
            counts[name]=[passed,blocked]
        rays.append(dict(eye_mm=list(eye),through_glass_and_blocked=counts))
        print(eye_y,eye_z,counts,flush=True)
assert all(a==b and a>0 for ray in rays for a,b in ray['through_glass_and_blocked'].values())
(here/'sightlines.json').write_text(json.dumps(rays,indent=2)+'\n')
