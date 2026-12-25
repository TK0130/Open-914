"""PET 502-00 positions 20 to 29. Detached 1970-74 bench geometry in mm.
Y across the bar, X toward the central offset, Z toward the loose floor plates.
"""
from assembly import check_fit
from bench import *
import bearing_seats

mount_y=425
tip_x=-260
tip_y=400
ball_y=423
pitch=90
pad_pitch=54
bar_r=8

def route():
    # Half path from the cross tube to the forged tip. Keep a straight
    # seat at both supports. Rounded offsets and an obtuse return bend.
    vertices=[(36,270,92),(0,351,89),(0,564,33),(-205,400,69)]
    pts=[V(x,y,0) for x,y,r in vertices]
    pts=[V(36,0,0)]+pts+[V(-231,tip_y,0)]
    es=[]
    last=pts[0]
    for i,(_,_,r) in enumerate(vertices,1):
        p=pts[i]
        a,b=unit(pts[i-1]-p),unit(pts[i+1]-p)
        h=a.getAngle(b)/2
        t=r/math.tan(h)
        u,v=p+a*t,p+b*t
        assert (u-last).dot(a)<0
        es.extend([line(last,u),arc(u,p+unit(a+b)*r*(1/sin(h)-1),v)])
        last=v
    assert last.x>pts[-1].x
    es.append(line(last,pts[-1]))
    return Part.Wire(es)

def forged_end():
    # The flattened tab, neck and ball belong to the bar in this service study.
    tab=along(lathe([(0,-5),(10.8,-5),(11.5,-4.3),(11.5,4.3),(10.8,5),(0,5)],
                    [0,.2,.24,.24,.2,0]))
    sections=[]
    for x,ry,rz in [(3,4.5,10.5),(9,4.72,9.8),(16,6.6,8.1),(23,8,8),(29,8,8)]:
        # Ellipse in the YZ plane, with the same angular origin at every station.
        sections.append(Part.Wire([Part.Ellipse(V(x,0,rz),V(x,ry,0),V(x,0,0)).toShape()]))
    shank=Part.makeLoft(sections,True,False)
    shoulder=along(lathe([(0,4),(8.65,4),(8.65,5.65),(7.4,6.45),(7.4,7),(5.15,11.5),
                          (4.8,12),(4.8,16),(0,16)],[0,0,.24,.16,.2,.5,.3,.2,0]))
    stud=Part.makeSphere(9.5,V(0,23,0),Y).common(box(-11,12,-11,22,19.3,22))
    return moved(tab.fuse(shank).fuse(shoulder).fuse(stud).removeSplitter(),V(tip_x,tip_y,0))

def stabilizer():
    wire=route()
    circle=Part.Wire([Part.makeCircle(bar_r,V(36,0,0),Y)])
    half=wire.makePipeShell([circle],True,True)
    half=half.fuse(forged_end()).removeSplitter()
    return half.fuse(half.mirror(O,Y)).removeSplitter()

def link():
    # Steel eye rings with chamfers and flared weld lands on the stem.
    eye=along(lathe([(11.2,-6.15),(11.55,-6.5),(13.95,-6.5),(14.3,-6.15),
                     (14.3,6.15),(13.95,6.5),(11.55,6.5),(11.2,6.15)]))
    end=lathe([(0,11.8),(5.9,11.8),(5.9,13.25),(5.45,14.45),
               (4.45,15.7),(4.3,17.4),(4.3,pitch/2),(0,pitch/2)],
              [0,.2,.6,.6,.65,.35,0,0])
    half=eye.fuse(spun(end,X,180)).removeSplitter()
    return half.fuse(moved(spun(half,X,180),-pitch*Z)).removeSplitter()

def socket():
    # Ø26.8 outer lips, retained waist and Ø19.5 spherical pocket.
    blank=lathe([(0,-9.45),(12.85,-9.45),(13.4,-8.9),(13.4,-7.05),(12.85,-6.5),
                 (11.2,-6.5),(11.2,6.5),(12.85,6.5),(13.4,7.05),(13.4,8.9),
                 (12.85,9.45),(0,9.45)],[0,.2,.28,.28,.2,0,0,.2,.28,.28,.2,0])
    opening=lathe([(0,-11),(9.9,-11),(9.9,-9.45),(7.25,-7.9),
                   (7.25,7.9),(9.9,9.45),(9.9,11),(0,11)],[0,0,.32,.48,.48,.32,0,0])
    return along(blank.cut(opening.fuse(Part.makeSphere(9.75))).removeSplitter())

def d_bush():
    def form(y,w,r):
        a,b,c,d=[V(x,y,z) for x,z in [(-r,12),(-r,0),(r,0),(r,12)]]
        s=Part.Face(Part.Wire([line(a,b),arc(b,V(0,y,-r),c),line(c,d),line(d,a)])).extrude(w*Y)
        return edge_round(s,1.2,lambda e:e.BoundBox.YLength>w-.01 and e.BoundBox.ZMin>11)
    core=form(-15,30,14)
    lip=form(15,3.5,16)
    lip=edge_round(lip,.6,lambda e:e.BoundBox.YMin>18.49)
    q=core.fuse(lip).fuse(lip.mirror(O,Y)).removeSplitter()
    tool=along(lathe([(0,-21),(9,-21),(9,-18.5),(8,-17.5),(8,17.5),(9,18.5),(9,21),(0,21)]))
    return q.cut(tool).cut(box(-20,-21,3,20,42,.36)).removeSplitter()

def bow():
    # Pressed arch, two reverse bends and rounded bolt tabs.
    def v(x,z):return V(x,-15,z)
    a,b,c,d,e,f,g,h,i,j=[v(x,z) for x,z in [
        (-39,12),(-19,12),(-14,7),(-14,0),(14,0),(14,7),(19,12),(39,12),(39,10),(19,10)]]
    k,l,m,n,p,q=[v(x,z) for x,z in [(16,7),(16,0),(-16,0),(-16,7),(-19,10),(-39,10)]]
    u=math.sqrt(.5)
    loop=[line(a,b),arc(b,v(-19+5*u,7+5*u),c),line(c,d),arc(d,v(0,-14),e),line(e,f),
          arc(f,v(19-5*u,7+5*u),g),line(g,h),line(h,i),line(i,j),arc(j,v(19-3*u,7+3*u),k),
          line(k,l),arc(l,v(0,-16),m),line(m,n),arc(n,v(-19+3*u,7+3*u),p),line(p,q),line(q,a)]
    s=Part.Face(Part.Wire(loop)).extrude(30*Y)
    for n in [-1,1]:
        s=s.common(cyl(5*n,0,-25,32.5,49).fuse(box(-80 if n==1 else 0,-30,-25,80,60,49)))
        s=s.cut(cyl(n*pad_pitch/2,0,8,4.5,6))
    return edge_round(s.removeSplitter(),.28,lambda e:e.BoundBox.ZLength>1.9 and abs(e.CenterOfMass.x)>30)

def plate():
    # 914 Limited early mount. The two captive nut envelopes belong to this weldment.
    s=strip([V(x,-16,z) for x,z in [(-41,13.5),(43,13.5),(43,34.5),(74,34.5)]],32*Y,3,4)
    s=edge_round(s,9,lambda e:e.BoundBox.ZLength>2.99 and
                 (e.CenterOfMass.x<-40 or e.CenterOfMass.x>73))
    nut=hexagon(13,15,6.5).common(Part.makeCone(6.2,17,6.5,V(0,0,21.5),-Z))
    for x in (-pad_pitch/2,pad_pitch/2):
        s=s.fuse(moved(nut,x*X)).cut(cyl(x,0,11,4.1,12))
    return s.removeSplitter()

def doubler():
    # Five plug-weld openings. Slanted end reverses across the bench.
    s=profile([V(x,y,37) for x,y in [(14,-18),(78,-18),(66,18),(14,18)]],.85,1.5*Z)
    for x,y in [(20,-12),(20,12),(41,0),(70,-12),(61,12)]:s=s.cut(cyl(x,y,36,2.6,4))
    return s.removeSplitter()

def populate():
    add('SwayBar','16 mm rear stabilizer with ball ends','P245-60',stabilizer(),'#455560',O,'Rear stabilizer')
    rod,bush,block,strap,base,reinforce=link(),socket(),d_bush(),bow(),plate(),doubler()
    screw=moved(spun(moved(bearing_seats.bolt(16),-(bearing_seats.face_z+4)*Z),X,180),8*Z)
    lock=moved(bearing_seats.washer(),(6-bearing_seats.face_z)*Z)
    for hand,n in [('R',1),('L',-1)]:
        def put(key,title,row,q,loc,color,off,group='Sway supports'):
            add('Sway'+key+hand,title+' '+hand,row,moved(q,loc),color,off,group)
        p=V(tip_x,n*ball_y,0)
        put('Link','Rear drop link','P245-62',rod,p,'#917643',65*n*Y,'Sway links')
        for tag,z,dy in [('Top',0,33),('Foot',-pitch,100)]:
            put(tag,'Articulated socket '+tag,'P246-02',bush,p+z*Z,'#efe3b0',dy*n*Y,'Sway links')
        a=V(0,n*mount_y,0)
        put('Block','16 mm split mounting bush','P246-04',block,a,'#313839',-18*Z)
        put('Bow','Formed mounting strap','P246-06',strap,a,'#b89a5b',-48*Z)
        put('Base','Early stepped mount with captive nut envelopes','P246-15',base,a,'#85959e',34*Z)
        put('Patch','Early reinforcement plate','P246-17',reinforce if n==1 else reinforce.mirror(O,Y),a,'#a6afb3',67*Z)
        for i,x in enumerate([-pad_pitch/2,pad_pitch/2],1):
            put('Bolt'+str(i),'M8 x 16 support screw '+str(i),'P246-09',screw,a+x*X,'#ceb674',-93*Z)
            put('Lock'+str(i),'B8 split ring '+str(i),'P246-13',lock,a+x*X,'#73684b',-69*Z)

if __name__=='__main__':
    populate()
    save_study('RearSway',.026,check_fit)
