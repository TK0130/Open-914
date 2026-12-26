"""Alternate GA plug bores and tin piercings. Preserve the installed masters."""
from front_comparison import *
from bench import save_study
from assembly import check_fit
from timing import align
from tin import covers
from front_systems import run,length_fit,path
import math

def axes(i,bank_x=-20):
    sign=-1 if i<3 else 1
    end=1 if i in (1,3) else -1
    a=math.radians(9)
    u=math.cos(a)/math.sqrt(2)
    return V(1558+bank_x*sign+end*70,sign*210,244),V(end*math.sin(a),sign*u,u)

seat=22.5
group='GA plug seating'
def holes(s,bank_x=-20):
    tools=[]
    for i in ([1,2] if s<0 else [3,4]):
        p,n=axes(i,bank_x)
        tools.append(Part.makeCylinder(13.6,90,p-datum+52*n,n))
    if s>0:tools.append(cyl(-128,118,90,16,80))
    return tools

def revise():
    covers(holes)
    vehicle=zipfile.ZipFile(dest/'InductionDrive.FCStd')
    for s,h in [(-1,'L'),(1,'R')]:
        q,row=parts.pop('GATin'+h)
        add('GASeatTin'+h,'Angled access cover '+h,row[1],q,row[2],V(*row[3]),group)
        q=unpack(vehicle,'GAHead'+h)
        for i in ([1,2] if s<0 else [3,4]):
            p,n=axes(i)
            # Nominal thread envelope and counterbore with a flat gasket land.
            q=trim(q,[Part.makeCylinder(7.05,seat+6,p-5*n,n),
                      Part.makeCylinder(14.5,94,p+seat*n,n)])
        add('GASeatHead'+h,'GA head with inclined plug seats '+h,'P089-46',q,alloy,156*s*Y,group)
    def route(w):
        return [V(1391,358,422),V(1391,188,422),V(1370,125,423),
                V(1391-w,18,455),V(1391-w,-182,492),V(1654,-182,492)]
    pts=length_fit(route,27,820,0,135)
    print('return',pts,path(pts,27).Length,flush=True)
    q=run(pts,27,3.5,6).cut(axle(1640,-182,492,4.53,15))
    add('GASeatReturn','820 mm return around cap spring','P153-43',q,rubber,114*Z,group)
if __name__=='__main__':
    revise()
    save_study('PlugSeats',.05,check_fit)
