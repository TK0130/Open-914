"""Extruded A-post channels and the three mating regions of the roof seal.
Local sections use the inclined U03 axes. PET 811-00 items 9 and 27.
"""
from surround import *
def origin(u):
    return V(u,rail_y(u)-1,rail_z(u)-9)
def channel():
    p=origin(150)
    # Return lips retain the foot below the screw land.
    profile2=[(-5.5,3.2),(-9.2,3.2),(-9.2,8.92),(9.2,8.92),(9.2,3.2),(5.5,3.2),
              (5.5,4.2),(8.2,4.2),(8.2,7.92),(-8.2,7.92),(-8.2,4.2),(-5.5,4.2)]
    q=profile([p+V(0,y,n) for y,n in profile2],[.22,1.3,1.45,1.45,1.3,.22,.22,.44,.5,.5,.44,.22],origin(659)-p)
    for u in (179,321,467,612):
        v=origin(u)
        q=q.cut(cyl(u,v.y,v.z+6,2.05,4)).cut(Part.makeCone(3.1,2,1,V(u,v.y,v.z+7.9)))
    return q
# Coordinates run around the exposed bulb and the head captured by the channel.
outer=[(-6,7.7),(-7.65,7.7),(-7.65,4.8),(-4.8,4.8),(-4.7,2.4),
       (-8,2.4),(-9.8,1.5),(-10,-3),(-9,-6),(-6,-7.5),(1,-7.5),
       (7,-7.15),(10,-6.85),(10,-6.65),(8,-5.5),(9,0),(11.7,1.9),
       (11.7,2.65),(8.6,2.4),(4.7,2.4),(4.8,4.8),(7.65,4.8),(7.65,7.7),(5,7.7)]
inner=[(-5,.6),(-7.6,.4),(-8,-2),(-7,-5),(-4,-5.9),(3,-5.9),
       (6.8,-5.7),(6.8,-2),(7,.45),(4,.6)]
def side(i,pts):
    return [origin(i)+V(0,y,z) for y,z in pts]
def rubber():
    sections=[86,126,325,506,623,652,666]
    return sweep([side(i,outer) for i in sections],[side(i,inner) for i in sections])
def corner(pts):
    # Transition through the molded upper corner. The tongue turns from
    # beneath the channel to the outside of the post, then above the header.
    pts3=[]
    rows=[(666,rail_y(666)-1,rail_z(666)-9,0,0,1,1),
          (675,rail_y(675)-1,rail_z(675)-9,0,0,1,1),
          (689,655,-31,0,11,.96,.94),(703,659.85,-27.6,4,32,.89,.87),
          (718,658.65,-22.8,14,63,.89,.83),(731,650.74,-15,28,94,.9,.79),
          (740,645.35,-8.6,44,125,.84,.7),(747.3,636,-2.2,59,144,.84,.69),
          (751.4,618,4.75,71,164,.77,.69),(752,596,7.8,85,178,.76,.66)]
    for y in [570,535,490,425,350,265,180,90,0]:
        r=(y/580)**2
        rows.append((760.1-9.3*r,y,13.9-7.2*r,90,180,.71,.66))
    for u,y,z,az,roll,w,h in rows:
        b,t=map(math.radians,[az,roll])
        radial=V(math.sin(b),math.cos(b),0)
        a=(math.cos(t)*radial+math.sin(t)*Z)*w
        d=(-math.sin(t)*radial+math.cos(t)*Z)*h
        pts3.append([V(u,y,z)+v*a+n*d for v,n in pts])
    return pts3
def mainseal():
    def both(pts):
        one=corner(pts)
        return one+[[mirror(p) for p in row] for row in one[-2::-1]]
    return sweep(both(outer),both(inner))
if __name__=='__main__':
    for k,fn in [('PostRail',channel),('G45',rubber)]:
        q=fn()
        for s in 'RL':store_part(k+s,q if s=='R' else q.mirror(O,Y))
    store_part('G38',mainseal())
