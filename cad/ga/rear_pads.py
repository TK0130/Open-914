"""PET 603-00. 914-4 D30 replacement trial, not a caliper specification.
Local X across the pad, Y radially outward, Z outboard on the right.
"""
from assembly import check_fit
from bench import *

foot=100.4
midplane=663.75
gap=.2
half=4.75+gap
pitch=17.9
pin_y=45.25
steel=4.7
lining=15-steel

def backing(keyed):
    # AP30 front elevation. Two round-shouldered ears and a recessed bridge.
    pts=[(-27.85,0),(27.85,0),(27.85,36.3),(26.65,37.7),
         (26.65,53),(10.15,53),(8.55,45.1),(-8.55,45.1),
         (-10.15,53),(-26.65,53),(-26.65,37.7),(-27.85,36.3)]
    q=profile([V(x,y,lining) for x,y in pts],
              [.9,.9,1.1,1.1,7.7,6.9,1.65,1.65,6.9,7.7,1.1,1.1],steel*Z)
    # Keep the equal punched openings in a comparison copy. The larger
    # circular clearance on the fitted set is an alternative replacement.
    small=slab(8,6.5,2.55,lining-1,steel+2,pitch,pin_y)
    large=cyl(-pitch,pin_y,lining-1,4.5,steel+2) if keyed else moved(small,-2*pitch*X)
    q=trim(q,[small,large])
    for z in (lining,15):q=roll(q,.18,2,z)
    return q

def block():
    # Arched outer boundary and radiused groove root from the two AP30 views.
    a,b,c,d=[V(x,y,0) for x,y in [(-27.1,.6),(27.1,.6),(27.1,35),(-27.1,35)]]
    q=Part.Face(Part.Wire([line(a,b),line(b,c),arc(c,V(0,38.55,0),d),line(d,a)])).extrude(lining*Z)
    q=edge_round(q,1.15,lambda e:e.BoundBox.ZLength>10)
    saw=box(-1.3,-1,-1,2.6,41,8.1).fuse(bore(0,-1,7.1,1.3,41)).removeSplitter()
    q=q.cut(saw)
    return roll(q,.22,2,0)

def pin(thick):
    # Replacement kit photograph. Two wide pad lands, a smaller central
    # span for the spring, and a transverse cotter hole on the inboard end.
    path=[(0,-40),(2.22,-40),(2.65,-39.57)]
    if thick:
        for z in (-20.8,10.4):
            path.extend([(2.65,z),(3.7,z),(4,z+.3),(4,z+10.1),(3.7,z+10.4),(2.65,z+10.4)])
    path.extend([(2.65,29.6),(4.05 if thick else 3.35,29.6),
                 (4.05 if thick else 3.35,39.55),(3.6 if thick else 2.9,40),(0,40)])
    q=lathe(path)
    q=edge_round(q,.14,lambda e: e.Length>16 and abs(e.CenterOfMass.z)<39)
    q=q.cut(bore(0,-5,-35.2,.85,10))
    return moved(q,V(-pitch if thick else pitch,pin_y,0))

def clip():
    # Single continuous wire. A rounded loop feeds the curved leg around
    # the shank while the straight leg passes through the cross drilling.
    p=lambda x,y:V(x,y,-35.2)
    a,b,c,d,e,f,g=[p(x,y) for x,y in [(0,-8),(0,6.3),(4.8,6.3),
                   (4.28,3.9),(4.28,-3.9),(4.8,-6.3),(4.8,-7.6)]]
    r=(.52**2+2.4**2)/(2*.52)
    t=math.atan(.52/2.4)
    u,v=4.8-r*(1-cos(t)),6.3-r*sin(t)
    path=Part.Wire([line(a,b),arc(b,p(2.4,8.7),c),
                    arc(c,p(u,v),d),arc(d,p(3.435,0),e),
                    arc(e,p(u,-v),f),line(f,g)])
    return path.makePipeShell([Part.Wire([Part.makeCircle(.6,a,Y)])],True,True)

def cross():
    # The lower leaf bears underneath the two pin shanks. The upper leaf
    # has two turned-up ends on the recessed edges of the backing plates.
    leaf=strip([V(x,y,-4.4) for x,y in [(-21,42.35),(-15,42.35),
        (-7,47),(7,47),(15,42.35),(21,42.35)]],8.8*Z,.5,2.2)
    saddle=strip([V(-4.7,y,z) for z,y in [(-20.7,46.55),(-19.4,45.35),(-16,45.35),
        (-10.6,48.75),(-6.6,47.5),(6.6,47.5),(10.6,48.75),
        (16,45.35),(19.4,45.35),(20.7,46.55)]],9.4*X,.5,1.4)
    hole=bore(0,44,0,1.53,6)
    rivet=along(lathe([(0,46.12),(1.98,46.12),(1.98,46.75),(1.5,46.75),
        (1.5,47.75),(2.32,47.75),(2.32,48.05),(1.3,48.85),(0,48.85)],
        [0,.3,.06,0,0,.06,.18,.7,0]))
    return leaf.cut(hole),saddle.cut(hole),rivet

def locate(q):
    return moved(spun(spun(q,Z,90),X,-90),station-foot*X+midplane*Y)

def populate():
    def put(k,label,row,q,color,d):
        for side,s in [('R',1),('L',-1)]:
            body=locate(q)
            add('RB'+k+side,label+' '+side,row,body if s>0 else body.mirror(O,Y),
                color,V(-d.y,s*d.z,-d.x),'Rear brake hardware')
    plate,pad=backing(True),block()
    for side,n in [('In',-1),('Out',1)]:
        for tag,label,q,col,shift in [('Plate','Keyed backing plate',plate,'#485161',48),
                                     ('Pad','D30 grooved lining',pad,'#998777',22)]:
            put(tag+side,label+' '+side,'P258-57',moved(q if n==1 else q.mirror(O,Z),half*n*Z),col,shift*n*Z)
    for tag,n,row in [('Heavy',-1,'P258-36'),('Slim',1,'P258-35')]:
        put(tag,tag+' retaining pin, trial',row,pin(n<0),'#c59849',n*24*X+86*Z)
        put('Clip'+tag,'Safety clip, '+tag+' pin','P259-01',moved(clip(),V(n*pitch,pin_y,0)),
            '#bfc8c8',n*25*X+35*Y-42*Z)
    for tag,q,h in zip(('Leaf','Saddle','Rivet'),cross(),(28,47,65)):
        put(tag,'Pad spring '+tag.lower(),'P258-48',q,'#e4b660' if tag!='Rivet' else '#997346',h*Y)
    # Comparator kept off the car. Do not include in the fitted count.
    add('RBEqual','AP30 equal-hole backing comparison','P258-57',locate(moved(backing(False),100*Z)),
        '#657788',Z*28,'Rear brake comparison')

if __name__=='__main__':
    populate()
    save_study('RearBrakes',.012,check_fit)
