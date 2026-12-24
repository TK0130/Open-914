"""Validate a concave spherical socket independently of sphere seam integration."""
from math import pi
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import TopAbs_FACE, TopAbs_EDGE, TopAbs_REVERSED
from OCP.GeomAbs import GeomAbs_Sphere, GeomAbs_Circle
from OCP.BRepAdaptor import BRepAdaptor_Surface, BRepAdaptor_Curve
from OCP.TopoDS import TopoDS, TopoDS_Compound
from OCP.BRep import BRep_Tool, BRep_Builder
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeEdge, BRepBuilderAPI_MakeWire, BRepBuilderAPI_MakeFace
from OCP.gp import gp_Ax2, gp_Circ, gp_Dir, gp_Pnt, gp_Vec
from OCP.GProp import GProp_GProps
from OCP.BRepGProp import BRepGProp

def explore(q,kind):
    ex=TopExp_Explorer(q,kind)
    while ex.More():
        yield ex.Current()
        ex.Next()

def socket_mass(q):
    # For integration only, close the socket with a disk at its circular rim.
    # Recover the cap volume and first moment directly from each solid's own
    # spherical surface and 3D edge. Keep all other trimmed faces unchanged.
    shape=TopoDS_Compound()
    builder=BRep_Builder()
    builder.MakeCompound(shape)
    cups=[]
    for sub in explore(q,TopAbs_FACE):
        f=TopoDS.Face(sub)
        s=BRepAdaptor_Surface(f)
        if s.GetType()==GeomAbs_Sphere and f.Orientation()==TopAbs_REVERSED:
            cups.append((s.Sphere(),f))
        else:
            builder.Add(shape,f)
    (sphere,face),=cups
    center=sphere.Location()
    radius=sphere.Radius()
    rims=[]
    for edge in explore(face,TopAbs_EDGE):
        e=TopoDS.Edge(edge)
        if BRep_Tool.Degenerated_s(e):continue
        a=BRepAdaptor_Curve(e)
        assert a.GetType()==GeomAbs_Circle
        if BRep_Tool.IsClosed_s(e,face):continue
        assert abs(a.LastParameter()-a.FirstParameter()-2*pi)<1e-8
        rims.append(a.Circle())
    rim,=rims
    p=rim.Location()
    depth=p.Distance(center)
    axis=gp_Dir(gp_Vec(center,p))
    assert abs(abs(axis.Dot(rim.Axis().Direction()))-1)<1e-8
    assert abs(radius*radius-rim.Radius()**2-depth**2)<1e-7
    assert abs(radius-5.13)<1e-7 and abs(depth-.5)<1e-7
    # A major cap includes the sphere centre. Check the actual trim extends
    # past the equator by testing its area against the major cap formula.
    height=radius+depth
    area=GProp_GProps()
    BRepGProp.SurfaceProperties_s(face,area,1e-9,False)
    assert abs(area.Mass()/(2*pi*radius*height)-1)<.0002
    disk=gp_Circ(gp_Ax2(p,axis),rim.Radius())
    loop=BRepBuilderAPI_MakeWire(BRepBuilderAPI_MakeEdge(disk).Edge()).Wire()
    lid=BRepBuilderAPI_MakeFace(loop,True).Face()
    assert BRepAdaptor_Surface(lid).Plane().Axis().Direction().Dot(axis)>.999999
    builder.Add(shape,lid)
    g=GProp_GProps()
    err=BRepGProp.VolumeProperties_s(shape,g,1e-10,False,False)
    cap=pi*height**2*(3*radius-height)/3
    distance=3*(2*radius-height)**2/(4*(3*radius-height))
    cap_center=center.Translated(gp_Vec(axis).Multiplied(-distance))
    total=g.Mass()-cap
    assert total>0 and err>=0
    moment=[(u*g.Mass()-v*cap)/total for u,v in zip(g.CentreOfMass().Coord(),cap_center.Coord())]
    return total,gp_Pnt(*moment),err
