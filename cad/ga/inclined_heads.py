"""Rebuild the gallery, tube entrances, spring platforms and inclined valve drillings."""
# Include the trim curves on the surfaces as well as the 3D edges. Rebuilding
# the UV curves at import changes the integrated volume of these angled ports.
import FreeCAD as App
prefs=App.ParamGet('User parameter:BaseApp/Preferences/Mod/Part/General')
original=prefs.GetInt('WriteSurfaceCurveMode',-1)
try:
    prefs.SetInt('WriteSurfaceCurveMode',1)
    import Part
finally:
    if original<0:prefs.RemInt('WriteSurfaceCurveMode')
    else:prefs.SetInt('WriteSurfaceCurveMode',original)
from inclined_axes import *
from port_heads import guides
from valves import types,spring_base
from pressed_box import rim

def landing(profile_at=rim,shift=rail_shift,band=8,station=301):
    # Preserve the 280 x 110 gasket and corner radii. The lower return
    # rises behind the seal. Do not run a cutter across the sealing face.
    def form(inner):
        def profile(y,z,width,height,r):
            return outline([V(x*width,y,z+h*height) for x,h in
                           [(-1,-1),(1,-1),(1,1),(-1,1)]],r)
        d=band if inner else 0
        start=268 if inner else 260
        wires=[profile(y,-48,136-d,70-d,27-d) for y in (start,286)]
        wires.extend(moved(profile_at(y,d),Z*shift) for y in (station,313 if inner else 308))
        return Part.makeLoft(wires,True,True)
    return form(False),form(True)

def machine(q):
    # Form the bosses before drilling the intersecting port and seat surfaces.
    q=supports(q,pivot_z)
    pads=[];tools=[]
    def cut(x,y,r,l):
        return spun(bore(x,y,face_z,r,l),X,-inclination,V(0,face_plane,face_z))
    for k,(u,_,_,_,_,seat,throat) in types.items():
        for x in (u,-u):
            pads.append(cut(x,260,18.3,spring_base-260))
            radius=guides[k][0]/2+.05
            tools.extend([cut(x,204,seat/2+.06,18.1),cut(x,220,throat,35),
                          cut(x,230,radius,51),cut(x,spring_base,17.6,50)])
            tools.append(spun(Part.makeCone(radius,radius+.45,.45,V(x,spring_base-.45,face_z),Y),
                              X,-inclination,V(0,face_plane,face_z)))
    return joined(q,pads).cut(tuple(tools))

def pads(q):
    # End the seal register within the gallery. A through cutter here
    # would notch the continuous cork land on the lower return.
    return q

if __name__=='__main__':
    # Leave a small step at the angled throat to avoid a tangent port intersection.
    heads(bank_x,half_pitch,landing,grid,pads,machine,tracks,14.85,neck=False)
    q=drill(parts['GAHeadL'][0],-1)
    parts.clear()
    for h,s in [('L',-1),('R',1)]:
        add('GASlopeHead'+h,'Inclined valve head and lower pedestals '+h,'P089-46',
            q if s<0 else spun(q,Z,180,datum),alloy,V(0,s*235,0),'GA inclined heads')
    save_study('InclinedHeads',.038,check_fit)
