"""Regenerate the original shell meshes for the comparison plates."""
import FreeCAD, MeshPart
import numpy as np
from assembly import read, work, seam_keys

car = read('Vehicle')
previous = work/'previous'
previous.mkdir(exist_ok=True)
for key in sorted(seam_keys):
    mesh = MeshPart.meshFromShape(Shape=car[key], LinearDeflection=.20,
                                  AngularDeflection=.235, Relative=False)
    vertices, faces = mesh.Topology
    np.savez(previous/(key+'.npz'), v=np.asarray(vertices,dtype='float64'),
             f=np.array(faces,dtype=np.int32))
