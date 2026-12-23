"""Late manual regulator. Raised pose only. No load, travel or tooth engagement inferred."""
from blanks import *
def turn(x,z,pts,rad=0):
    return moved(spun(lathe(pts,rad),X,-90),V(x,0,z))
def sector():
    # A single large opening and curved relief below it, as on the late used scissor.
    angle=math.atan2(39,-117)
    def point(r,a):return V(430+r*cos(angle+a),709,446+r*sin(angle+a))
    pts=[point(12,-.9)]
    for i in range(31):
        for f,r in [(0,102),(.25,106),(.6,106),(.85,102)]:pts.append(point(r,-.84+(i+f)*1.68/31))
    pts.append(point(12,.9))
    q=Part.Face(Part.makePolygon(pts+[pts[0]])).extrude(4*Y)
    q=q.fuse(cyl(430,709,446,20,4,Y)).cut(cyl(430,706,446,8,11,Y))
    for r,a,d in [(69,-.03,20.5),(68,-1.09,28),(65,1.21,36)]:
        p=point(r,a);q=q.cut(cyl(p.x,706,p.z,d,10,Y))
    # Two small rivet seats remain part of this study.
    for r in [33,46]:
        v=point(r,-.07);q=q.cut(cyl(v.x,706,v.z,2.6,10,Y))
    return q
def roller(x,z,y):
    return turn(x,z,[(0,y),(5,y),(5,736.6),(8,736.6),(10,737.8),(10,738.8),(11,739.1),(11,743.9),
                (10,744.2),(10,745),(8.4,746),(3.5,746),(2.65,745.15),(2.65,742),(0,742)],
                [0,.45,.45,.5,.4,.15,.3,.3,.15,.4,.6,.2,.35,.4,0])
def build():
    old=originals('glazing')
    bridge=old['G21R']
    for f,r in [(.28,10),(.52,9),(.74,7)]:
        x=313+117*f;z=485-39*f
        bridge=bridge.fuse(lip_y(r+4,r,3,x,699,z,1))
    bridge=bridge.fuse(turn(313,485,[(10,691),(14,691),(16,695),(16,696),(10,696)],[0,1,1,0,0]))
    main=old['G23R'];aux=old['G24R']
    for f in [.13,.29,.71,.86]:
        x=430+500*f;z=446+76*f
        main=main.cut(cyl(x,711,z,2.15,8,Y)).cut(Part.makeCone(3.2,2.15,1.05,V(x,716,z),-Y))
    for f in [.18,.78]:
        x=530+300*f;z=522-76*f
        aux=aux.cut(cyl(x,715,z,2.1,8,Y)).cut(Part.makeCone(3.1,2.1,1,V(x,720,z),-Y))
    # Rolled rivet head, bearing shoulder and recessed staking well.
    pin=turn(680,484,[(0,710),(5,710),(6,711),(6,722),(10,722),(10,723.8),(8,725),(3,725),(2,724),(0,724)],
             [0,.4,.5,.3,.45,.9,1,.5,.45,0])
    hub=turn(430,446,[(0,685),(7,685),(8,686),(8,718),(12,718),(12,721),(10,722),(3,722),(2,720),(0,720)],
             [0,.4,.45,0,.5,.7,.9,.35,.55,0])
    # Wind a flat spiral as a single continuous ribbon. Its inner end joins the hub.
    def coil(i,offset):
        u=i*2*pi/64;r=7.3+3.45*i/64+offset
        return V(430+r*cos(u),687,446+r*sin(u))
    path=[coil(i,0) for i in range(257)]+[coil(i,1.7) for i in range(256,-1,-1)]
    hub=hub.fuse(Part.Face(Part.makePolygon(path+[path[0]])).extrude(5*Y))
    spindle=turn(313,485,[(2.5,659),(6.8,659),(7.5,660),(7.5,708.9),(14,708.9),(14,713),(7.5,713),
                         (7.5,715),(6.5,716),(0,716),(0,679),(2.5,679)])
    for i in range(16):
        spindle=spindle.cut(cyl(313+7.7*cos(i*pi/8),658,485+7.7*sin(i*pi/8),.72,15,Y))
    rollers=[roller(x,z,y) for x,z,y in [(530,522,717),(930,522,713),(830,446,717)]]
    guide=old['G31R'];sash=old['G32R']
    for x in [755,920]:
        guide=guide.fuse(lip_y(8,3.3,3.5,x,750,446,1))
    for x in [590,788,951]:
        sash=sash.cut(slab(42,11,5.4,541,12,x,764))
    crank=old['G33R']
    for y in [615,619,623,627,631,635]:
        crank=crank.cut(turn(276,410,[(12,y),(15,y),(15,y+1.55),(12,y+1.55)],[.52,0,0,.52]))
    crank=crank.cut(cyl(313,646,485,7,5,Y)).cut(cyl(276,610,410,6.8,3,Y))
    esc=turn(313,485,[(9,660),(13,660),(16,661.6),(21,661.6),(23,663),(23,665),(20,665),(20,663.6),
             (15,663.6),(13,662),(11,662),(11,666),(9,666)],[.3,.6,.55,.65,.9,.4,.35,.45,.6,.55,.4,.5,.25])
    parts=[bridge,sector(),main,aux,pin,hub,spindle,*rollers,guide,sash,crank,esc]
    out=[('G'+str(i),q,amount*Y,c) for i,(q,amount,c) in enumerate(zip(parts,[-80,0,45,94,144,132,-141,172,172,172,236,236,-221,-177],
          [steel,zinc,steel,alloy,zinc,dark,alloy,zinc,zinc,zinc,alloy,steel,rubber,zinc]),21)]
    hands('Regulator',out,{'pose':'Raised','tooth_count_study':31,'coil_turns_study':4,'scissor_span':500,'rise':76,
        'caution':'The spring is attached to the hub for illustration only. Pinion teeth, travel stops and preload unresolved.'})
if __name__=='__main__':build()
