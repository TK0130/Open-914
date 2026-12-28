"""PET 604-05. Local +Z points out of a female end, zero at its lip."""
from bench import *
from front_systems import path,run

steel='#849785'
plating='#bba371'
lengths={}

def aim(q,p,d):
    rot=App.Rotation(Z,d)
    return moved(spun(q,rot.Axis,math.degrees(rot.Angle)) if rot.Angle else q,p)

def flats(af,z,h,c=.62):
    r=af*.59
    return hexagon(af,z,h).common(lathe([(0,z),(af*.49,z),(r,z+c),
                     (r,z+h-c),(af*.49,z+h),(0,z+h)]))

def socket(depth=17):
    # Smooth M10x1 envelope, conical seat. Depth and flare section are trials.
    return lathe([(0,-depth),(1.675,-depth),(1.675,-9.4),(3.4,-8.3),
        (5.04,-8.3),(5.04,-.55),(5.59,0),(5.59,1),(0,1)])

def union():
    a=lathe([(0,-12),(6.4,-12),(6.84,-11.55),(6.84,11.55),(6.4,12),(0,12)])
    q=a.fuse(flats(14,-4.25,8.5))
    return trim(q,[aim(socket(),s*12*Z,s*Z) for s in [-1,1]])

def nut(deep=False):
    nose=[(3.76,-7.1),(4,-6.86),(4,-5.88),(5,-5.36)] if deep else [(4.53,-7.1),(5,-6.63)]
    head=5.12 if deep else 3.
    a=lathe([(0,-7.1),*nose,(5,head-2.4),(4.55,head-1.94),
             (4.55,head-.8),(5,head-.4),(5,head+.5),(0,head+.5)])
    hole=lathe([(0,-8),(2.86,-8),(2.86,-7.1),(2.6,-6.84),(2.6,9.2),
                  (3,9.6),(3,11),(0,11)])
    return a.fuse(flats(11,head,9.6-head)).cut(hole).removeSplitter()

def pipe(k,label,row,group,pts,delta,r=18,deep=False):
    a=[V(*p) for p in pts]
    if deep:
        # At the existing ATE master the conical seat reaches R3.4 at
        # 12.904 below the face. Leave the threaded envelope above its step.
        a[0]=a[0]-unit(a[1]-a[0])*4.604
    q=run(a,r,1.675,2.375)
    lengths[k]=round(path(a,r).Length,5)
    # Form a continuous tube with two upset ends, including the undercut
    # at the nut shoulder. The two captive unions are distinct solids.
    lip=lathe([(1.675,-9.4),(3.4,-8.3),(3.68,-7.94),(3.68,-7.35),
           (3.43,-7.1),(2.51,-7.1),(2.375,-6.87),(2.375,0),(1.675,0)])
    for j,p,d in [('A',a[0],unit(a[1]-a[0])),('B',a[-1],unit(a[-2]-a[-1]))]:
        q=q.fuse(aim(lip,p,d)).removeSplitter()
        add('HP'+k+j,label+' - union '+j,row,aim(nut(deep and j=='A'),p,d),plating,delta+32*d,group)
    add('HP'+k,label,row,q,steel,delta,group)

def fork():
    # Blanked spring with raised toes, slotted throat and rolled back edge.
    q=strip([V(-11,y,z) for y,z in [(-15,-6.6),(-12,-7.46),(-8,-7.46),
               (6,-6.92),(11,-7.6),(13,-7.6),(13,-10.8)]],22*X,.94,1.32)
    q=trim(q,[cyl(0,0,-14,6.05,14),box(-6.05,-18,-14,12.1,18,14),
        box(-14,10,-13,6,7,7),box(8,10,-13,6,7,7)])
    return edge_round(q,.68,lambda e:e.Length<1.1 and e.CenterOfMass.y<-14)

def end():
    # Female end with wrench flats, a narrow clip groove and hose tail.
    blank=lathe([(0,-36),(2.19,-36),(2.44,-35.4),(2.44,-22),
       (5.25,-22),(6.2,-21.9),(6.2,-19),(6.68,-18.6),(6.68,-14),
       (7.7,-13),(8.55,-12.9),(8.55,-10.9),(7.28,-10.9),(7.28,-8.3),
       (5.85,-8.3),(5.85,-6),(7.06,-6),(7.06,-.6),(6.46,0),(0,0)])
    return blank.fuse(flats(14,-18.8,5.6)).cut(socket(37)).removeSplitter()

def ferrule():
    return lathe([(5.23,-22),(6.16,-22),(6.49,-22.76),(6.49,-24.75),
        (6.02,-25.32),(6.02,-27.12),(6.46,-27.61),(6.46,-29.42),
        (6.02,-29.86),(6.02,-31.54),(6.46,-32.02),(6.46,-34.1),
        (6,-34.55),(6,-36.4),(6.5,-36.91),(6.5,-39),(6.21,-39.4),
        (5.29,-39.4),(5.23,-38.65)],.14)

def hose(k,label,row,group,p,L,delta):
    # Dimension refers to fitting faces. The selected 90-degree pose has
    # a fixed bend radius. Solve both tangent legs including the metal tails.
    R=62.
    drop=R+70
    y=R+(L-70-pi*R/2)
    b=p-Z*drop+Y*y
    a=[p-22*Z,p-drop*Z,b-22*Y]
    assert abs(path(a,R).Length+44-L)<1e-6
    q=run(a,R,1.675,5.22)
    q=trim(q,[aim(cyl(0,0,-36.05,2.46,15),c,d) for c,d in [(p,Z),(b,Y)]])
    def put(name,txt,s,col,off=O,ref=row):
        add('HP'+k+name,label+' - '+txt,ref,s,col,delta+off,group)
    put('Flex','rubber hose',q,rubber)
    for j,c,d in [('A',p,Z),('B',b,Y)]:
        put('End'+j,'socket '+j,aim(end(),c,d),plating,35*d)
        put('Crimp'+j,'swaged ferrule '+j,aim(ferrule(),c,d),turned,18*d)
        put('Clip'+j,'retaining spring '+j,aim(fork(),c,d),'#c8b77b',
            36*X+20*d,'P264-40')
    return b
