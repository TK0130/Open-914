"""Construction and STEP comparison routines for the 914 body."""
import FreeCAD as App
import Part, Import
v=App.Vector
X,Y,Z=v(1,0,0),v(0,1,0),v(0,0,1)
def poly(pts):
    pts=[v(*q) for q in pts]
    return Part.makePolygon(pts+[pts[0]])
def prism(pts,axis):
    return Part.Face(poly(pts)).extrude(axis)
def box(x,y,z,l,w,h):
    return Part.makeBox(l,w,h,v(x,y,z))
def cyl(x,y,z,r,l,axis=Z):
    return Part.makeCylinder(r,l,v(x,y,z),axis)
def rounded(x,y,z,l,w,h,r,axis=Z):
    a=box(x,y,z,l,w,h)
    return a.makeFillet(r,[e for e in a.Edges if abs(e.tangentAt(0).dot(axis))>.999])

def export_checked(path,objects):
    Import.export(objects,str(path))
    content=path.read_text()
    assert all(a.Label in content for a in objects)
    body=Part.read(str(path))
    # Compute each integral once. Re-evaluating it for every possible pair
    # makes verification of large crowned panels disproportionately expensive.
    remaining=[(q.CenterOfMass,q.Volume) for q in body.Solids]
    assert body.isValid() and len(remaining)==len(objects)
    errors=[]
    for a in objects:
        s=a.Shape.Solids[0]
        center,volume=s.CenterOfMass,s.Volume
        index=min(range(len(remaining)),key=lambda i:
                  (remaining[i][0]-center).Length+abs(remaining[i][1]-volume)*.001)
        point,size=remaining.pop(index)
        dv,dc=abs(volume-size),(center-point).Length
        if dv>.1 or dc>.001:errors.append((a.Name,dv,dc))
    print(path.name,len(objects),"solids. Deviations over limits:",errors,flush=True)
    assert not errors and not remaining
