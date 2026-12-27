"""Section-based Type 4 valve and cup axes. All lengths in millimetres."""
from grid_heads import *
from timing import ways,shaft_y,follower_train,cam_z
from valves import face_plane
from math import radians,tan,cos
inclination=12.5
face_z=-4.
# Resolve a nominal 35 mm perpendicular lever at the previous shaft station.
pivot_z=round(face_z-(shaft_y-face_plane)*tan(radians(inclination))-35/cos(radians(inclination)))
ball_z=pivot_z-27
rail_shift=-30.

def tracks(offset):
    yield from ways(offset,ball_z)

def paths(side,offset):
    for _,_,p,n in tracks(offset):
        yield V(side*(p.x+offset),side*p.y,p.z),V(side*n.x,side*n.y,n.z)

def seat_axis(s):
    return datum+V(0,s*face_plane,face_z)

def incline(q,s):
    return spun(moved(q,(face_z-3)*Z),X,-s*inclination,seat_axis(s))

if __name__=='__main__':
    follower_train(bank_x,ball_z)
    for key in list(parts):
        q,(name,row,color,d,_)=parts.pop(key)
        if key.startswith('GATappet'):continue
        add('GASlope'+key[2:],name,row,q,color,V(*d),'GA inclined pushrods')
    save_study('InclinedTubes',.04,check_fit,{k:.22 for k in parts})
    parts.clear()
    crankcase(socket,bank_x,half_pitch,grid,paths)
    for s,h in [(1,'R'),(-1,'L')]:
        q,(_,row,color,d,_)=parts.pop('GACase'+h)
        add('GASlopeCase'+h,'Crankcase with revised tube axes '+h,row,case_land(q,s),
            color,V(*d),'GA inclined case')
    save_study('InclinedCase',.045,check_fit)
