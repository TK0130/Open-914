"""PET 701 operating linkage, developed straight for inspection.
Pin centres define the working lengths in this comparison only.
"""
from brake_controls import coil,split_ring
from assembly import check_fit
from bench import *

steel='#aab7bd'
zinc='#c59e5f'
dark='#3a4248'
rubber='#272c30'
def axial(q):
    return spun(q,Y,90)

def turned(profile):
    return axial(lathe(profile))

def eye():
    plate=slab(18,12,5.9,-2.2,4.4,3,0)
    plate=roll(plate,.38,2,2.2)
    stem=turned([(0,9),(3,9),(3.5,12),(3.5,20),(3.1,20.4),(3.1,22),(0,22)])
    return plate.fuse(stem).cut(cyl(0,0,-4,3.1,8)).removeSplitter()

def fork():
    # Formed fork, open toward +X. 5.4 mm slot accepts the 4.8 mm lever.
    plate=slab(24,12,5.9,-5.35,10.7,-6,0)
    plate=roll(plate,.6,2,5.35)
    tail=turned([(0,-32),(3.25,-32),(3.85,-31.4),(3.85,-20),
                 (4.8,-18.5),(4.8,-14),(0,-14)])
    relief=slab(23,5.4,2.65,-8,16,-.5,0)
    return trim(plate.fuse(tail),[spun(relief,X,90),cyl(0,0,-8,3.1,16)])

def bellows(n):
    # Revolved lip and constant gauge pleats, no clamping load.
    path=[(2.15,0),(4,0),(4,2.4),(3.65,3),(3.65,5)]
    for i in range(n):
        z=5+6*i
        path.extend([(7,z+2.3),(7,z+3.7),(3.65,z+6)])
    z=5+6*n
    path.extend([(5.6,z+2),(5.6,z+5),(4.65,z+5),(4.65,z+2.4),(2.75,z+.2)])
    for i in reversed(range(n)):
        z=5+6*i
        path.extend([(6,z+3.3),(6,z+2.7),(2.75,z-.2)])
    path.append((2.15,4.2))
    return axial(lathe(path,.18))

def clevis_hardware():
    pin=lathe([(0,-9.5),(2.55,-9.5),(3,-9.05),(3,-7.5),(2.4,-7.5),
               (2.4,-6.35),(3,-6.35),(3,5.5),(5,5.5),(5,7.2),(4.7,7.5),(0,7.5)])
    return fork(),pin,split_ring(2.43,5,-7.4,.95,295)

def populate():
    def put(k,name,row,q,c,d):
        add('PK'+k,name,'P277-'+str(row),q,c,d,'Parking brake cables')
    # Equalizer with three pivots, folded rear wall and a spring hanger.
    half=slab(14,43,5.8,2.5,2,0,0)
    yoke=joined(half,[half.mirror(O,Z),slab(2.4,15,1,-3,6,7.5,0)])
    yoke=trim(yoke,[cyl(0,y,-6,3.1,12) for y in (-15,0,15)])
    put('Yoke','Twin cable equalizer',49,yoke,zinc,-30*Z)
    short=eye()
    put('Pull','Forward cable, estimated eye spacing',47,
        joined(spun(short,Z,180),[axial(cyl(0,0,-146,1.7,124)),moved(spun(short,X,90),-168*X)]),steel,-44*X)
    # Headed eccentric pivot and external lock. Offset is a section estimate.
    def pivot():
        pin=lathe([(0,-6.8),(2.62,-6.8),(3,-6.42),(3,-5.8),(2.4,-5.8),(2.4,-4.65),
                   (3,-4.65),(3,4.6),(4.45,4.6),(4.45,6),(4,6.45),(0,6.45)])
        return pin.cut(box(-5,-.55,5.75,10,1.1,1))
    for k,row,off in [('Link',50,0),('Front',48,168)]:
        def place(q):return moved(spun(q,X,90),-off*X) if off else q
        put(k+'Pin','Pull pivot '+k,row,place(pivot()),steel,-23*Y if off else 32*Z)
        put(k+'Lock','External lock '+k,51,place(split_ring(2.42,5,-5.7,.9,298)),dark,25*Y if off else -43*Z)
    tab=slab(15,12,2,4.5,1.1,3.5,0).cut(cyl(0,0,4,4.8,3))
    tab=tab.fuse(box(9.8,-4,5.45,1.2,8,7)).cut(axial(moved(cyl(0,0,9,1.45,4),-9*X)))
    put('Tab','Return spring clip',52,tab,steel,51*Z)
    # Return the leading hook through the tab hole. The other hook is free
    # for inspection until the body-side anchor is measured.
    from front_systems import path
    start=V(16,0,7.5)
    end=start+25.35*X
    t=V(1.95/(2*pi),3.9,0).normalize()
    lead=[V(10.6,0,14.2),V(7,0,14.2),V(7,0,9),V(13,0,9),V(13,-3,9),start-3*t,start]
    tail=[end,end+3*t,V(45,3,9),V(45,0,9),V(51,0,9),V(51,0,14.2),V(47,0,14.2)]
    def hook(pts):
        disk=Part.Wire([Part.makeCircle(.64,pts[0],pts[1]-pts[0])])
        return path(pts,1.19).makePipeShell([disk],True,False)
    winding=moved(axial(coil(3.9,.64,1.95,13,0)),V(16,0,11.4))
    put('Return','Equalizer spring with formed hooks',53,joined(winding,[hook(lead),hook(tail)]),zinc,45*Z)
    for side,n,length,row in [('L',-1,910,54),('R',1,1770,55)]:
        def cable(k,label,q,c,d,ref=row):
            put(k+side,label+' '+side,ref,moved(q,15*n*Y),c,d+12*n*Y)
        cable('Eye','Front cable eye',eye(),steel,16*Z)
        cable('Pin','Equalizer eye pin',pivot(),zinc,32*Z)
        cable('Lock','Eye pin lock',split_ring(2.42,5,-5.7,.9,298),dark,-42*Z,51)
        cable('Wire','Inner cable '+str(length)+' mm trial',axial(cyl(0,0,22,1.7,length-54)),steel,15*Z)
        cable('Bellows','Forward bellows',moved(bellows(6),49*X),rubber,35*Z,59)
        front=turned([(1.95,92.8),(4,92.8),(4,96),(5,97),(5,133),(8,133),
             (8,136),(6.2,136),(6.2,146),(7,147),(7,151),(1.95,151)])
        cable('Ferrule','Forward adjusting ferrule',front,steel,-25*Z)
        for i,x in enumerate((119,126)):
            nut=hexagon(17,x,6.9).cut(cyl(0,0,x-1,5.05,9))
            cable('Nut'+str(i+1),'Cable jam nut '+str(i+1),axial(nut),zinc,-36*Z-16*(2-i)*X)
        cable('Sheath','Flexible outer casing',axial(ring(5,2.05,151,length-276)),dark,-14*Z)
        tail=turned([(1.95,-125),(6.3,-125),(6.3,-115),(6.9,-114),(6.9,-110),
                (5.5,-110),(5.5,-102),(8,-102),(8,-99),(4,-99),(4,-92.8),(1.95,-92.8)])
        cable('Tail','Rear housing stop',moved(tail,length*X),steel,-25*Z)
        cable('Boot','Rear sleeve',moved(spun(bellows(4),Z,180),(length-61)*X),rubber,32*Z,58)
        jaw,pin,clip=clevis_hardware()
        cable('Fork','Caliper clevis',moved(jaw,length*X),zinc,24*X)
        cable('Bolt','A6 x 15 x 12 clevis pin',moved(pin,length*X),steel,30*Z,56)
        cable('Clip','KL clevis lock',moved(clip,length*X),dark,-30*Z,60)

if __name__=='__main__':
    populate()
    save_study('ParkingCables',.025,check_fit,{k:.18 for k in parts})
