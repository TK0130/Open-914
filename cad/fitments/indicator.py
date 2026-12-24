"""Reconstruct the amber cap around the existing oval foot and 162 mm fastener pitch."""
from common914 import *
def crown(drop):
    # Quadratic surface. Outer apex 20.6 mm above the ramp, 7.8 mm of fall.
    b=Part.BezierSurface()
    b.increase(2,2)
    for i,x in enumerate((-104,0,104)):
        for j,y in enumerate((-41,0,41)):
            z=20.6-drop-7.8*((1 if x else -1)*(104/92)**2+(1 if y else -1)*(41/32.5)**2)
            b.setPole(i+1,j+1,V(x,y,z))
    return b.toShape().extrude(-34*Z)
def oval(rx,ry,z):return Part.Wire([Part.Ellipse(V(0,0,z),rx,ry).toShape()])
def build_lens():
    shell=Part.makeLoft([oval(92,32.5,5),oval(91.5,32,10.8),oval(89.5,30,13.7),oval(85,26,16.2),
                         oval(80,22,22)],True,True)
    outer=crown(0)
    q=shell.common(outer)
    inner=crown(2.7)
    void=Part.makeLoft([oval(88.8,29.2,4),oval(88,28.6,10),oval(84,25,14),oval(78,21,21)],True,True).common(inner)
    # Long prisms and the transverse divider are molded on the inside.
    strips=[]
    for i in range(-6,7):
        y=i*3.15;reach=68*math.sqrt(1-(y/22)**2)
        strips.append(box(-reach,y-.76,5,2*reach,1.52,18))
    flutes=Part.makeCompound(strips).common(inner.cut(crown(3.65)))
    q=q.cut(void.cut(flutes))
    q=q.fuse(box(-34,-18,7,1.4,36,14).common(inner.cut(crown(4.05))))
    for x in [-81,81]:
        q=q.fuse(cyl(x,0,5,5.2,8).common(outer))
        q=q.cut(cyl(x,0,4,2.3,22)).cut(cyl(x,0,10.4,4.12,12))
        q=q.cut(Part.makeCone(2.3,3.55,1.25,V(x,0,9.15)))
    return verify(q.removeSplitter(),'lens')
if __name__=='__main__':
    q=build_lens()
    # Seat on the existing 53-degree ramp in the master, including packer allowance.
    q=moved(spun(moved(q,.24*Z),Y,-53),V(-1147,755,477))
    put('L15R',q);put('L15L',q.mirror(O,Y))
