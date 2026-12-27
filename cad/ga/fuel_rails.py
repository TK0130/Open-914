"""D-Jet distributors from PET 117-10. Local bench frame, no engine placement."""
from ga_exhaust import sweep
from bench import save_study
from common import *
from forms import lathe,hexagon
from timing import align

group='D-Jet fuel distributors'
# The 7 x 2.5 hose is catalogued. Tube wall, upset and bend dimensions
# are estimated. Keep injector takeoff spacing independently editable.
spacing=pitch
outer,inner,bend=4.,3.,19.

def end_form():
    # Beaded open tube mouth, measured backwards from the free end.
    return lathe([(4,-5),(4.48,-4.35),(4.48,-3.5),
                  (4,-1.95),(4,-.35),(3.65,0),(3,0),(3,-5)],
                 [.2,.32,.38,.4,.15,.13,0,0])

def distributor(hand):
    # On both sides one end rises, the other turns toward the engine.
    c=-hand*49*Y
    up=c-98*X+42*Z
    inward=c+98*X+hand*40*Y
    points=[up,c-98*X,c+98*X,inward]
    skin=sweep(points,outer,bend)
    tools=[sweep([up+Z,*points[1:-1],inward+hand*Y],inner,bend)]
    for p,v in [(up,Z),(inward,hand*Y)]:
        skin=skin.cut(Part.makeCylinder(5,2,p-1.85*v,v))
        skin=skin.fuse(align(end_form(),p,v))
    for x in (-spacing/2,spacing/2):
        p=c+x*X
        skin=skin.fuse(Part.makeCylinder(outer,19,p,-Z))
        skin=skin.fuse(align(end_form(),p-21*Z,-Z))
        tools.append(Part.makeCylinder(inner,23,p,-Z))
    if hand==1:
        boss=lathe([(0,0),(4.4,0),(4.4,5),(3.95,5.6),(3.95,22),
                    (4.35,22.5),(4.35,24),(4.05,24.3),(0,24.3)])
        skin=skin.fuse(moved(boss,c))
        tools.append(Part.makeCylinder(2.06,26,c,Z))
    q=trim(skin,tools).removeSplitter()
    # Every passage must communicate with the main bore.
    for tool in tools:
        assert sum(abs(s.Volume) for s in q.common(tool).Solids)<.001
    return q

if __name__=='__main__':
    for sign,side,row in [(1,'L','P122-62'),(-1,'R','P123-05')]:
        add('DJetRail'+side,'Fuel distributor '+side,row,distributor(sign),'#c2ab7d',
            -sign*Y*40,group)
    # PET item 31 supplies the seal with the plug. Thread represented by
    # a nominal major diameter, and the copper ring remains selectable.
    at=-49*Y+25.3*Z
    head=hexagon(7,.12,2.68).common(lathe([(0,.12),(4.3,.12),(4.3,2.22),(3.28,2.8),(0,2.8)]))
    plug=head.fuse(lathe([(0,-8),(1.56,-8),(2,-7.56),(2,-.2),(2.2,0),(3.19,0),(3.19,.22),(0,.22)])).removeSplitter()
    seal=lathe([(2.23,-1),(3.95,-1),(3.95,0),(2.23,0)],.08)
    add('DJetPlug','M4 x 8 fuel pressure test plug','P123-01',moved(plug,at),bright,48*Z-40*Y,group)
    add('DJetSeal','Test plug sealing ring','P123-01',moved(seal,at),fiber,22*Z-40*Y,group)
    save_study('FuelRails',.016)
