"""Late 914-4 fixed front brakes. Local +X forward, +Y up and +Z outboard
at the right wheel. Rotor midplane is Z=0. The left corner is reflected.
"""
from axial import *
origin=hub+643*Y
finish_col='#ad905b'
def brake(key,q,name,row,col,delta):
    save(key,orient(q,origin,Y,-X),name,row,col,delta,'Front calipers and shields',True)

def shield():
    # Pressed dish, two circumferential beads and return at the open perimeter.
    p=[(34,-23),(54,-23),(62,-17),(70,-17),(75,-13),(110,-13),
       (114,-15.5),(119,-15.5),(123,-13),(141,-13),(146,-10),(147,-6),
       (151,-6),(151,-5),(146.2,-5),(145,-9.3),(140.7,-12),(122.7,-12),
       (118.7,-14.5),(114.3,-14.5),(110.3,-12),(74.6,-12),(69.6,-16),
       (61.6,-16),(53.6,-22),(34,-22)]
    q=lathe(p,[0]+[1.6]*9+[1,.8,0,0,1.2,1.5]+[1.2]*9+[0])
    # PET 602-00 item 7. Reliefs at the caliper and the two folded edges.
    q=q.cut(slab(142,158,11,-31,34,123,0))
    for j in [-1,1]:
        q=q.cut(slab(75,51,9,-31,34,4,159*j))
        q=q.cut(slab(6,24,2.8,-28,19,16,97*j))
        q=q.cut(cyl(66,90*j,-29,4,30))
    for i,(x,y) in enumerate([(-44,0),(22,38),(22,-38)],1):
        q=q.cut(cyl(x,y,-32,4.35,26))
        bolt=cyl(x,y,-29.9,3.96,10).fuse(moved(hexagon(13,-19.9,5.4),V(x,y,0)))
        brake('ShieldBolt'+str(i),bolt,'M8 splash plate screw '+str(i),'P254-34',steel,[0,157,0])
        washer=ring(4.1,7.35,-22,-19.9).cut(box(-.5,3,-23,1,6,5))
        brake('ShieldLock'+str(i),moved(washer,V(x,y,0)),'B8 split washer '+str(i),'P254-40',iron,[0,112,0])
    brake('Splash',q,'Formed front brake splash plate','P254-24','#535e61',[0,77,0])

# Bolt locations straddle the pad window beyond the rotor's 140.5 mm radius.
ties=[(133,62),(133,-62),(151,43),(151,-43)]
pins=[(146,-22),(146,22)]
def half(inboard):
    # Cast shoulders, central barrel, pad window and bridges.
    side=[(94,0),(94,29),(101,50),(126,71),(145,71),(161,51),(161,0)]
    edge=side[1:-1]+[(x,-y) for x,y in side[-2:0:-1]]
    q=profile([V(x,y,0) for x,y in edge],8,31*Z)
    q=edge_round(q,3,lambda e:e.BoundBox.ZMin>30.99)
    q=q.cut(cyl(0,0,-1,142,10))
    q=q.cut(box(88,-32,-1,82,64,22.5))
    barrel=lathe([(0,22),(29,22),(29,30),(27,38),(22,42),(0,42)],[0,0,1,2.5,3,0])
    q=q.fuse(moved(barrel,V(119,0,0)))
    q=q.cut(cyl(119,0,20,21.1,18))
    # Annular piston-seal groove, separate from the bleeder cap.
    q=q.cut(cyl(119,0,24,23.3,3.5))
    for x,y in ties:q=q.cut(cyl(x,y,-2,4.18,37))
    for x,y in pins:q=q.cut(cyl(x,y,20,2.65,14))
    if inboard:
        for j in [-1,1]:
            lug=cyl(87,38*j,10,12,15).fuse(slab(29,23,5,10,15,98,38*j))
            q=q.fuse(lug).cut(cyl(87,j*38,8,6.25,22))
            q=q.cut(cyl(114,j*41,22,3.68,14))
        # Spot-face both mounting ears and carry the pad pocket through
        # the added lugs so the plate clears the casting at full depth.
        q=q.cut(box(65,-80,25,36,160,24)).cut(box(88,-32,-1,82,64,22))
        q=q.cut(cyl(119,0,35,5.1,12))
    return q.removeSplitter()

def corner():
    for sense,key,label in [(-1,'In','Inboard'),(1,'Out','Outboard')]:
        def place(q):return q if sense==1 else q.mirror(O,Z)
        def add(k,q,n,r,c,u):
            brake(k+key,place(q),label+' '+n,r,c,[0,sense*u,0])
        add('Caliper',half(sense<0),'caliper casting',('P254-54','P254-58'),finish_col,296)
        piston=lathe([(0,37.7),(20,37.7),(21,36.7),(21,23),(20,22),(20,20.75),
                      (16,20.75),(16,33.5),(0,33.5)],[0,.5,.5,.5,.4,.2,.25,1.2,0])
        add('Piston',moved(piston,V(119,0,0)),'42 mm cup piston','P255-22',steel,207)
        add('BoreSeal',moved(ring(21.02,23.25,24.08,27.42),V(119,0,0)),
            'piston seal','P256-26',rubber,237)
        # The stamped pad ears are part of the backing plate. The two
        # friction surfaces sit 0.25 mm off the displayed solid rotor.
        pad=slab(56.6,61.8,3.2,15.75,5,123.8,0)
        pad=pad.cut(slab(18,27,5,14,9,156,0))
        for x,y in pins:pad=pad.cut(cyl(x,y,13,3.15,11))
        add('Backing',pad,'brake pad backing plate','P256-16','#50575b',133)
        block=profile([V(x,y,5.75) for x,y in [(97,-24),(101,-29),(132,-29),(138,-21),
                       (138,21),(132,29),(101,29),(97,24)]],2,10*Z)
        block=block.cut(box(94,-1.1,5,47,2.2,8))
        add('Lining',block,'friction material','P256-16','#403c37',88)
    for j,(x,y) in enumerate(pins,1):
        q=lathe([(0,-35),(3.8,-35),(3.8,-31),(2.5,-31),(2.5,32),(2,34),(0,34)])
        brake('PadPin'+str(j),moved(q,V(x,y,0)),'Pad retaining pin '+str(j),'P255-29',steel,[-85,-182,0])
    spring=strip([V(x,y,-5) for x,y in [(142,-26),(143,-21),(143,-16),(145.4,-7),
                    (145.4,7),(143,16),(143,21),(142,26)]],10*Z,.65,1.6)
    spring=spring.fuse(slab(1,12,.4,-15.7,31.4,145.4,0))
    brake('PadSpring',spring,'Pad expansion spring','P255-51','#b0a585',[-161,0,0])
    for i,(x,y) in enumerate(ties,1):
        q=cyl(x,y,-31,3.95,57).fuse(moved(hexagon(13,-36.5,5.5),V(x,y,0)))
        brake('BridgeBolt'+str(i),q,'Caliper through bolt '+str(i),'P255-03' if i<3 else 'P255-11',iron,[-33,-379,0])
    for j in [-1,1]:
        end='Top' if j==1 else 'Bottom'
        q=lathe([(0,-24),(3.55,-24),(3.55,-38),(2.5,-40),(3.25,-42),(3.25,-44),(0,-44)])
        q=q.fuse(hexagon(8,-37,6)).cut(cyl(0,0,-47,1.1,22))
        brake('Bleeder'+end,moved(q,V(114,41*j,0)),end+' bleeder screw','P255-35',steel,[0,-349,j*39])
        cap=lathe([(0,-47),(4.3,-47),(5,-46),(5,-37.5),(3.7,-37.5),(3.7,-44.5),(0,-44.5)])
        brake('BleedCap'+end,moved(cap,V(114,41*j,0)),end+' bleeder dust cap','P255-38',rubber,[0,-394,j*39])
        bolt=cyl(87,38*j,-48,5.93,30).fuse(moved(hexagon(19,-55.5,7.5),V(87,38*j,0)))
        brake('CaliperBolt'+end,bolt,end+' M12 caliper bolt','P255-59',steel,[0,-414,0])
    link=slab(17,96,8,-48,1,87,0)
    for j in [-1,1]:link=link.cut(cyl(87,j*38,-50,6.25,6))
    brake('BoltLock',link,'Paired caliper tab washer','P255-56',zinc,[0,-315,0])
if __name__=='__main__':
    shield()
    corner()
    finish('calipers')
