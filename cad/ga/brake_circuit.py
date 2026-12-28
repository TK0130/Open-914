"""US PET 604-05 late 1974 bench routing. Coordinates are not body datums."""
from assembly import check_fit
from brake_fittings import *
import brake_regulator as regulator
import master_cylinder as master

feed='Brake tunnel line'
front='Front distribution'
rear='Rear distribution'
join=V(28,-166,-113)
elbow=V(28,-1370,-113)
master_origin=V(180,-1370,0)
sides=[(1,'L'),(-1,'R')]

def manifold():
    # Reuse the exact external master from 604-00, rotated into this study.
    add('HPMaster','17.46 mm master casting at outlets','P261-57',
        moved(spun(master.casting(),Z,90),master_origin),master.iron,-39*X,front)
    p=master_origin+master.outlets[0]*Y+26*X
    def put(k,label,row,q,col,d):
        add('HP'+k,label,'P264-'+row,aim(q,p,X),col,d,front)
    # 34 mm overall, 8 mm threaded end, 19 mm under head.
    bolt=lathe([(0,-8),(4.33,-8),(5,-7.33),(5,1),(5.99,1.36),
             (5.99,2.8),(5.28,3.34),(5.28,7.9),(5.99,8.44),(5.99,11.5),(0,11.5)])
    bolt=trim(bolt.fuse(flats(17,11,15,1)),[cyl(0,0,-10,1.675,32),
        cyl(-10,0,5.5,1.53,20,X),aim(socket(),26*Z,Z)])
    put('Banjo','Cross-drilled distribution bolt','05',bolt,turned,55*X)
    put('Seal10','10 mm inner sealing ring','12',ring(8,5.08,0,1),fiber,10*X)
    put('Seal12','12 mm outer sealing ring','21',ring(8.9,6.08,10,1),fiber,37*X)
    # +Z in the assembly is -X in the eye's local frame.
    boss=lathe([(0,5.7),(5.2,5.7),(6.7,10),(6.7,20),(6,20.7),(0,20.7)])
    q=lathe([(0,1),(8.75,1),(9.45,1.7),(9.45,9.3),(8.75,10),(0,10)])
    q=q.fuse(aim(boss,5.5*Z,-X).common(box(-24,-10,1,25,20,9)))
    # Build up the round side socket clear of both gasket land diameters.
    q=q.fuse(aim(cyl(0,0,10,6.7,10),5.5*Z,-X)).removeSplitter()
    q=q.common(box(-24,-14,.13,38,28,10.74))
    q=trim(q,[cyl(0,0,0,6.08,12),aim(socket(),V(-20.7,0,5.5),-X)])
    put('Eye','Radial distribution eye','04',q,plating,24*X+18*Z)

def tunnel():
    q=slab(14.6,14.6,1.2,-7.3,14.6)
    end=lathe([(0,4),(7.2,4),(7.2,13.5),(6.64,14.06),(0,14.06)])
    q=joined(q,[aim(end,O,d) for d in [X,Y]])
    q=trim(q,[aim(socket(),14.06*d,d) for d in [X,Y]])
    add('HPElbow','Right-angle tunnel connector','P265-03',moved(q,elbow),brass,-38*Y,feed)
    add('HPUnion','24 mm in-line connector','P265-10',aim(union(),join,Y),turned,32*Z,feed)
    pipe('Supply','Rear circuit from master','P264-62',feed,
        [(206,-1421,0),(272,-1421,0),(272,-1421,-113),(166,-1421,-113),
          (116,-1370,-113),elbow+14.06*X],-43*Z,deep=True)
    pipe('Tunnel','Centre tunnel pipe','P265-07',feed,[elbow+14.06*Y,
         (28,-1220,-113),(54,-1140,-113),(54,-465,-113),(28,-395,-113),join-12*Y],38*X)
    pipe('Inlet','Late regulator inlet','P265-17',feed,
        [regulator.inlet,(0,-19,-79),(-42,-19,-113),(-42,-72,-113),
         (28,-72,-113),join+12*Y],-40*Z,14)
    grom=lathe([(2.42,-8.5),(6.5,-8.5),(8,-6.2),(8,-5.45),(6.16,-5.45),
        (6.16,-.98),(8,-.98),(8,.98),(6.16,.98),(6.16,5.45),(8,5.45),
        (8,6.2),(6.5,8.5),(2.42,8.5)],.29).cut(box(-.14,1,-9,.28,9,18))
    band=ring(6.89,6.18,1.48,3.47).cut(box(-.36,3,0,.72,6,8))
    for i,y in enumerate([-115,-270],1):
        for k,label,q,col,row,d in [('Grommet','Split bulkhead sleeve',grom,rubber,'20',30*X),
                ('Band','Sleeve clamp',band,turned,'21',-30*X)]:
            add('HP'+k+str(i),label+' '+str(i),'P265-'+row,aim(q,V(28,y,-113),Y),col,d,feed)

def distribute():
    pipe('Left','Left front supply','P264-26',front,
        [(232,-1488,0),(294,-1488,0),(316,-1488,64),(399,-1488,64),
         (448,-1439,64),(448,-1439,0)],36*X)
    pipe('Right','Right front supply','P264-27',front,
        [(211.5,-1488,20.7),(211.5,-1488,103),(92,-1488,103),(-30,-1515,103),
         (-265,-1515,103),(-358,-1439,103),(-448,-1439,103),(-448,-1439,0)],45*Z)
    pipe('LateL','Left rear supply','P265-60',rear,
        [regulator.left,(0,-45,99),(265,-45,99),(364,92,99),(448,92,99),(448,92,0)],43*Z)
    pipe('LateR','Right rear supply','P266-03',rear,
        [regulator.right,(-106,-45,0),(-135,-45,72),(-284,-45,72),
         (-359,51,72),(-408,92,72),(-448,92,72),(-448,92,0)],-43*X)
    # Ten protective hose pieces, on straight lands, per position 13.
    sleeve=lathe([(2.42,-12),(4.1,-12),(4.45,-11.65),(4.45,11.65),
        (4.1,12),(2.42,12)],.13)
    for i,(p,d,group) in enumerate([((448,-1439,32),Z,front),((155,-1488,103),X,front),
            ((-92,-1515,103),X,front),((-208,-1515,103),X,front),((-448,-1439,53),Z,front),
            ((28,-1294,-113),Y,feed),((54,-1080,-113),Y,feed),((54,-862,-113),Y,feed),
            ((54,-672,-113),Y,feed),((54,-515,-113),Y,feed)],1):
        add('HPGuard'+str(i),'Protective tube '+str(i),'P264-61',
             aim(sleeve,V(*p),d),rubber,28*Z,group)
    # Section 31 is shown in projection only. Reproduce the waisted split
    # spool envelope, without assuming a body attachment hole or tab.
    clip=lathe([(2.44,-10),(4.6,-10),(5.5,-9),(5.5,-7),(4.35,-7),
           (4.35,-5),(5.5,-5),(5.5,5),(4.35,5),(4.35,7),(5.5,7),
           (5.5,9),(4.6,10),(2.44,10)],.25).cut(box(-.58,1,-11,1.16,6,22))
    for i,x in enumerate([74,206],1):
        add('HPPipeClip'+str(i),'Late pipe clip '+str(i),'P266-06',
             aim(clip,V(x,-45,99),X),gun,32*Y,rear)

def corners():
    for sign,side in sides:
        for is_front,y,L in [(True,-1439,340),(False,92,270)]:
            x=448*sign
            location=('Front ' if is_front else 'Rear ')+side
            group=location+' brake hose'
            k=('F' if is_front else 'R')+side
            b=hose(k,location,'P264-32' if is_front else 'P266-11',
                   group,V(x,y,0),L,sign*33*X)
            if is_front:
                pts=[b,b+52*Y,b+99*Y+75*Z,b+167*Y+96*Z,b+209*Y+96*Z+37*sign*X,
                     b+209*Y+40*Z+37*sign*X]
                row='P264-'+('51' if sign==1 else '57')
            else:
                pts=[b,b+66*Y,b+85*Y+88*Z,b+142*Y+88*Z+27*sign*X,
                     b+155*Y+26*Z+27*sign*X]
                row='P266-'+('12' if sign==1 else '13')
            pipe(k+'Arch',location+' caliper line',row,group,pts,sign*51*X+40*Y,21)

def populate():
    regulator.populate()
    manifold()
    tunnel()
    distribute()
    corners()

if __name__=='__main__':
    populate()
    save_study('BrakeCircuit',.021,check_fit,{k:.16 for k in parts})
    (dest/'brakecircuit-lengths.json').write_text(json.dumps(lengths,indent=2)+'\n')
