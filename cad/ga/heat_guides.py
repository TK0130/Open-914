"""PET 202-15. Bench pair of handed heater branches and inspection covers."""
from front_comparison import *
from bench import save_study
from carrier import nut
from core import panel
from assembly import check_fit

# No installed pose. Coordinates are referenced to the fan-side face.
depth=42.
run_x=130.5
pitch=71.
spacing_y=83.
steel='#9a9b94'
def branch(sign):
    # Pressed halves joined on horizontal seam, a short offset toward the
    # exchanger and an upturned socket for the separate J-pipe.
    stations=[(-23,0,89),(-20,0,91),(21,0,91),(37,3,84),(58,12,75),
              (79,17,70),(96,14,64),(115,7,56),(run_x,7,56)]
    def blank(t):
        wires=[spun(rect(w-2*t,depth-2*t,9-t,x,sign*y,0),V(1,1,1),120)
               for x,y,w in stations]
        return Part.makeLoft(wires,True,True)
    core=blank(1.1)
    shell=blank(0).cut(core)
    # Shell is open at both ends of the loft. Close the nose below the fan.
    nose=panel(-24.1,0,0,89,depth,9,1.1)
    shell=shell.fuse(nose)
    lands=[]
    for edge in (-1,1):
        line=[(x,sign*y+edge*(w/2-.35)) for x,y,w in stations]
        shape=line+[(x,y+edge*4.1) for x,y in line[::-1]]
        lands.append(prism([(x,y,-1.05) for x,y in shape],2.1*Z))
    # Opening from the fan above and a separate service opening below.
    top=slab(48,93,6,20,2)
    foot=slab(45,88,6,-22.2,2)
    shell=joined(shell,lands+[top,foot])
    tools=[slab(30,57,3,-28,56)]
    for y in [-pitch/2,pitch/2]:
        tools.append(cyl(0,y,-26,3.35,52))
    # The upstand and rolled edge are outside the branch. Remove core
    # a second time to leave no shelf across the passage.
    sock=lathe([(27.65,6),(28.9,6),(28.9,33),(30,34.1),(30,36),
                (28.9,37),(28.9,40),(27.65,40)],.34)
    p=V(69,sign*14,0)
    shell=shell.fuse(moved(sock,p)).cut(core)
    tools.append(moved(cyl(0,0,0,27.65,45),p))
    # Raised bosses at the rounded wall have a conical seat for the screw head.
    for y in [-pitch/2,pitch/2]:
        shell=shell.fuse(cyl(0,y,-21,6.3,3))
        tools.append(Part.makeCone(3,5.6,1.4,V(0,y,-19.4)))
    return trim(shell,tools)

def lid():
    # Local seating plane Z=0. Twin bent edge returns and two captive nuts.
    flange=slab(40,87,6,0,1)
    # Narrow the long sides at the ears, retain the rounded stamping.
    for s in (-1,1):
        for a in (-1,1):
            flange=flange.cut(slab(13,19,4,-1,3,s*22.3,a*38.45))
    dome=roll(slab(32,58,6,-14,14.5),5,2,-14)
    inner=roll(slab(30,56,5,-13,18),4,2,-13)
    q=flange.fuse(dome).cut(inner)
    for s in (-1,1):
        lip=spun(xz(-25,[(16,.05),(20,.05),(21.5,-1.5),(21.5,-3.8),
                    (20.5,-3.8),(20.5,-2),(19.55,-.95),(16,-.95)],
                    [0,.45,.48,.14,.14,.33,.45,0],50),Z,90*(1-s))
        q=q.fuse(lip)
        q=q.fuse(moved(nut(10,3.08,-5,5),s*pitch/2*Y))
        q=q.cut(cyl(0,s*pitch/2,-6,3.08,10))
    return q.removeSplitter()

def gasket():
    q=slab(39,86,5,1,1).cut(slab(29.7,56.2,2.4,0,3))
    return trim(q,[cyl(0,s*pitch/2,0,3.4,3) for s in (-1,1)])

def screw():
    # Slot across the raised oval crown. PET item 19 AM6 x 12.
    q=lathe([(0,-8.1),(3.5,-8.1),(5.6,-7.15),(5.6,-6.4),(3,-5),
             (3,6.45),(2.45,7),(0,7)],[0,1.3,.38,.19,0,.14,.11,0])
    return q.cut(box(-7,-.82,-9,14,1.64,2.7))

if __name__=='__main__':
    for s,h in [(-1,'L'),(1,'R')]:
        d=spacing_y*s*Y
        def add_side(k,name,row,q,c,offset):
            add('Guide'+k+h,name+' '+h,row,moved(q,d),c,offset+s*33*Y,'Heater branch '+h)
        add_side('Duct','Lower fan and heater branch','P169-14' if s<0 else 'P169-15',branch(s),steel,25*Z)
        # Screw heads face the fan aperture, nuts face the underside.
        add_side('Lid','Heater inspection cover','P168-36' if s<0 else 'P168-26',
                 moved(lid(),-24.2*Z),turned,-44*Z)
        add_side('Seal','Inspection cover gasket','P168-49' if s<0 else 'P168-46',
                 moved(gasket(),-24.2*Z),'#849ca2',-20*Z)
        for i,sgn in enumerate([-1,1],1):
            add_side('Screw'+str(i),'Oval M6 x 12 screw '+str(i),'P168-52',
                     moved(spun(screw(),X,180),V(0,sgn*pitch/2,-24.4)),bright,-66*Z)
    save_study('HeatGuides',.055,check_fit)
