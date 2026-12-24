"""Opposed banks, split sump, deck stacks and three-stud head studies."""
from common import *

def barrels():
    wall=[(47,81),(49.4,81),(50,81.6),(50,base),(55,base),(55,114),(51,114)]
    for i in range(11):
        z=117+i*6.65
        wall.extend([(51,z),(65,z+.48),(65,z+2.28),(51,z+2.8)])
    wall.extend([(51,190),(52.5,190),(52.5,deck),(47,deck)])
    blank=along(lathe(wall)).common(box(-61.6,80,-70,123.2,130,140))
    barrel=trim(blank,[bore(x,106,z,6.9,90) for x in [-48,48] for z in [-39,39]])
    for i,x in enumerate([-62,62]):
        bank('Barrel'+'AB'[i],'Finned 94 mm cylinder '+'AB'[i],'P139-57',moved(barrel,X*x),iron,V(x*.4,320,0),'GA cylinders')
    for i,(x,z) in enumerate(studs):
        top=z>0
        length=172.5 if top else 221.5
        end=83+length
        stud=along(lathe([(0,83),(5.5,83),(6,83.5),(6,105),(4.7,107),(4.7,end-24),
                          (5,end-23),(5,end-.5),(4.5,end),(0,end)]))
        def fix(k,title,row,q,c,d):
            bank(k+str(i+1),title+' '+str(i+1),row,moved(q,V(x,0,z)),c,V(x*.3,d,z*.9),'GA cylinder hardware')
        fix('Stud',('Upper' if top else 'Lower')+' cylinder head stud','P079-36' if top else 'P079-47',stud,gun,170)
        fix('Washer','Head washer A10.5','P090-22',along(ring(10,5.25,end-14.4,1.9)),bright,480)
        nut=hexagon(17,end-12.4,10).cut(cyl(0,0,end-14,5.1,14))
        fix('Nut','M10 cylinder head nut','P090-30',along(nut),turned,520)

def heads():
    # Working from the two-register face toward the rocker gasket plane.
    head=card(194,0,0,304,154,36,13)
    bosses=[card(204,0,-4,265,112,24,64),card(260,0,-9,272,119,32,48)]
    for x in (-62,62):
        bosses.append(bore(x,205,0,54,62))
    for x,z in studs:
        bosses.append(bore(x,204,z,13,37 if z>0 else 86))
    # The pushrod tube entrances are below the rocker gallery.
    push=[-97,-48,48,97]
    for x in push:bosses.append(bore(x,205,-63,18,85))
    for i in range(8):
        bosses.append(card(210+i*6.5,0,-1,303-i*2,154-i*2,36,2.65))
    bosses.extend([slab(163,50,16,74,10,0,260),slab(160,44,15,37,39,0,260)])
    tools=[]
    for s in (-1,1):
        bosses.extend([slab(78,51,18,-89,41,86*s,250),
                       slab(83,55,21,-91,9,86*s,250)])
        # Valve bowls overlap the kidney-shaped pocket, then meet the
        # separate vertical inlet and underside exhaust drillings.
        x=62*s
        tools.extend([bore(x,190,0,52.65,13.2),card(203,x,0,88,64,31,12),
                      bore(40*s,210,3,21,18),bore(84*s,210,3,18,18),
                      bore(40*s,223,3,17.5,37),bore(84*s,223,3,15,34),
                      cyl(40*s,256,0,17.5,93),cyl(84*s,250,-98,15,104),
                      cyl(84*s,250,-96,19,10),bore(x,210,-19,7,66),
                      cyl(60*s,239,-95,4.15,23),cyl(108*s,261,-95,4.15,23)])
    tools.extend([cyl(x,y,56,4.15,36) for x,y in [(-65,249),(0,273),(65,249)]])
    head=joined(head,bosses).cut(card(268,0,-9,258,105,27,50))
    head=joined(head,[bore(x,267,z,12,23) for x,z in studs if z<0])
    # Counterbored upper row is accessible through the fin stack.
    tools.extend([bore(x,189,z,5.55,118) for x,z in studs])
    tools.extend([bore(x,241 if z>0 else 290,z,11.4,78) for x,z in studs])
    tools.extend([bore(x,190,-63,13,123) for x in push])
    head=joined(head,[axle(-141,282,-9,8.5,10),axle(131,282,-9,8.5,10)])
    head=head.cut(tuple(tools+[axle(-144,282,-9,2.65,18),axle(126,282,-9,2.65,18)]))
    bank('Head','2.0 three-stud cylinder head','P089-46',head,alloy,V(0,395,0),'GA heads')
    gasket=card(308.1,0,-9,272,119,32,2.9).cut(card(308,0,-9,258,105,27,4))
    bank('Cork','Rocker cover gasket','P090-53',gasket,'#ad8156',510*Y,'GA heads')
    # Thin pressed cover with a return lip and two raised stiffening lands.
    cover=roll(card(311.1,0,-9,269,116,32,32),13,1,343.1)
    cover=cover.cut(roll(card(310,0,-9,265,112,30,31.2),11,1,341.2))
    cover=joined(cover,[card(311.1,0,-9,277,124,34,1.7).cut(card(310,0,-9,266,113,31,4))]+
                 [roll(card(342,x,-9,15,82,7,5),4,1,347) for x in [-61,61]])
    bank('Cover','Pressed rocker box cover','P090-52',cover,gun,551*Y,'GA heads')
    path=[V(x,y,-9) for x,y in [(-129,282),(-147,282),(-147,334),(-131,350),(131,350),(147,334),(147,282),(129,282)]]
    # Round wire, tangent bends and short returns at the pivots.
    ends=[path[0]];edges=[]
    for a,b,c in zip(path,path[1:],path[2:]):
        u,w=unit(a-b),unit(c-b)
        h=u.getAngle(w)/2
        t=7/math.tan(h)
        start=b+t*u;end=b+t*w
        edges.extend([line(ends[-1],start),arc(start,b+unit(u+w)*7*(1/sin(h)-1),end)])
        ends.append(end)
    wire=Part.Wire(edges+[line(ends[-1],path[-1])])
    bail=wire.makePipeShell([Part.Wire([Part.makeCircle(2.45,path[0],X)])],True,False)
    bank('Bail','Spring wire cover retainer','P090-54',bail,turned,590*Y,'GA heads')
