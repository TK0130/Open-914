"""PET 501-00 trailing arm comparison. Right side coordinates in mm.
Local X aft from the pivot, Z above it. Y is absolute from vehicle centre.
"""
from assembly import check_fit
from bench import *
from returns_fit import pivot_x
from shim_kit import local,picks

origin=V(pivot_x,0,74)
ax=1940-pivot_x
rise=150-origin.z
ends=(420,736)
mid=sum(ends)/2
# The initial 620 outer face crossed both tire and rim. Carry the same
# arm section inboard, leaving the wheel carrier on its original axis.
inset=38
def turned_y(x,z,section,r=0):
    return moved(along(lathe(section,r)),V(x,0,z))
def tube(solid=False):
    # Necked ends, taper into the large centre barrel and two bushing seats.
    a=[(19.2,430),(21,430),(22,431),(22,478),(29,502),
       (29,654),(22,678),(22,725),(21,726),(19.2,726),
       (19,725.8),(19,675),(25.8,652),(25.8,504),(19,481),(19,430.2)]
    if solid:return turned_y(0,0,[(0,430),*a[1:9],(0,726)],[0,0,.5,8,8,8,8,.5,0,0])
    return turned_y(0,0,a,[0,0,.5,8,8,8,8,.5,0,0,0,7,7,7,7,0])

def pivot():
    # Hollow shaft with separate weld-in ends. The end pilots and wall
    # are inferred. The minor relief does not model the thread flanks.
    barrel=turned_y(0,0,[(10.5,428),(13,428),(14,429),(14,727),(13,728),(10.5,728)])
    end=turned_y(0,0,[(0,399),(6,399),(7,400),(7,417.7),(6.55,418.2),(6.55,420),
                       (13.2,420),(14,420.8),(14,427.3),(13.3,428),(10.45,428),
                       (10.45,440),(9.9,440.6),(0,440.6)],
                      [0,0,0,.09,.12,.26,.22,.18,.08,0,.04,.12,0,0])
    bush=turned_y(0,0,[(14.12,422),(19.5,422),(25.8,424.2),(26,428.4),
                        (25.2,430),(19,430),(19,477),(17.8,478.2),
                        (14.45,478.2),(14.12,477.7)],
                      [.3,1.4,1.1,.6,.6,0,.35,.28,.15,.12])
    return barrel,end,bush

holes=[(ax,rise,52),(ax-116,rise-27,16),(ax+105,rise-40,20)]
def weldment():
    # Two pressed halves and a raised perimeter seam. Front saddle is
    # cut through the shell after hollowing so both lips meet the tube.
    def skin(t):
        pts=[(0,-24+t),(173,-18+t),(400,8+t),(526-t,10+t),
             (538-t,42-t),(438,145-t),(375,146-t),(0,25-t)]
        s=xz(548+t,pts,[0,210,190,18-t,19-t,49-t,72-t,0],72-2*t)
        return roll(roll(s,7-t,1,548+t),7-t,1,620-t)
    blank=skin(0)
    hollow=blank.cut(skin(2.4))
    rim=xz(582.5,[(0,-25.8),(173,-19.8),(400,6.2),(527.3,8.2),
           (540.1,42.4),(438.9,146.8),(374.8,147.8),(0,26.8)],
           [0,210,190,19.8,20.8,50.8,73.8,0],3)
    rim=roll(roll(rim,1.25,1,582.5),1.25,1,585.5)
    saddle=bore(0,500,0,29,200)
    shell=hollow.fuse(rim.cut(blank)).cut(saddle).removeSplitter()
    shell=trim(shell,[bore(x,520,z,r,130) for x,z,r in holes])
    halves=[shell.common(box(-10,y,-50,600,60,250)) for y in [524,584]]
    return [moved(q,-inset*Y) for q in halves]

def eyes():
    # Through sleeves and outer-ring carrier share the 97 mm throat.
    sleeve=turned_y(ax,rise,[(49.5,541-inset),(51.3,541-inset),(52,541.7-inset),
                          (52,621.5-inset),(53,624.5-inset),(53,627.5-inset),(52,630.5-inset),(52,628),
                          (49.5,628),(48.5,627),(48.5,542-inset)],[0,.28,.3,.7,.6,.6,.7,0,0,.15,.22])
    def eye(i,a,b,r):
        x,z,R=holes[i]
        return turned_y(x,z,[(r+.85,a),(R+1.3,a),(R+2,a+.7),(R+2,548),(R,548),
                      (R,620),(R+2,620),(R+2,b-.7),(R+1.3,b),(r+.85,b),
                      (r,b-.85),(r,a+.85)],[0,.2,.2,.2,0,0,0,.3,.2,0,.22,.22])
    return sleeve,moved(eye(1,544,624,12.5),-inset*Y),moved(eye(2,542,626,9.65),-inset*Y)

def wing():
    # Swept brace spreading the load into the outboard pivot barrel.
    # The straight return lies against the outboard pressing.
    p=lambda x,y:V(x,y,0)
    w=Part.Wire([line(p(0,620),p(241,620)),arc(p(241,620),p(112,641),p(0,698)),
                 line(p(0,698),p(0,620))])
    base=Part.Face(w).extrude(2.8*Z)
    # Bend setback and return length are estimates.
    cap=strip([V(0,621.3,17),V(0,621.3,1.4),V(0,627,1.4)],X*159,2.6,3)
    return moved(base.fuse(cap).removeSplitter(),-inset*Y).cut(tube(True))

def clips():
    # Folded brake hose and cable stays. Hole stations are photo estimates.
    out=[]
    for x,y,w,h,r in [(36,562,24,23,3.7),(145,550,32,32,7.3),(37,605,22,20,3.1)]:
        # Each foot follows the straight lower run of the stamping.
        tab=strip([V(-17,0,1),V(0,0,1),V(0,0,h+2)],Y*w,2,3)
        tab=tab.cut(axle(-3,w/2,h-7,r,6))
        tab=spun(tab,X,180)
        out.append(moved(spun(tab,Y,-math.degrees(math.atan2(6,173))),V(x,y+w/2-inset,-24+6*x/173)))
    return out

def mount(front_rib=31):
    # Correspondence hypothesis A, B and C in the shim report. Three
    # slots in the bracket, circular holes in the stepped retaining plate.
    abc=[local(*picks[k]) for k in ('toe','top','large')]
    sites=[(36+p.x,710-p.y) for p in abc]
    def plan(pts,rad,z,h):return profile([V(x,y,z) for x,y in pts],rad,Z*h)
    platform=plan([(-64,718),(-59,690),(7,627),(48,625),(61,680),
                   (50,742),(-37,742)], [19,15,17,16,19,10,15],39,6)
    # Return at the pivot with two swept side webs.
    cheek=xz(736,[(-54,45),(55,45),(39,9),(18,-19),(-14,-21),(-37,0)],
             [6,6,20,16,17,15],6)
    q=platform.fuse(cheek)
    for s in [-1,1]:
        rib=profile([V((front_rib if s<0 else 31)*s,y,z) for y,z in [(706,40),(738,40),(738,7),(730,12)]],
                    [2,0,2,5],s*3.2*X)
        q=q.fuse(rib)
    q=q.fuse(bore(0,736,0,16.5,9)).cut(bore(0,730,0,7.6,22)).removeSplitter()
    # Central step and matching joggled pressure plate.
    plate=plan([(-59,721),(-54,691),(0,682),(6,632),(36,629),(49,695),
                 (16,700),(-5,718)], [12,11,8,12,12,12,7,7],25,14)
    step=strip([V(x,610,z) for x,z in [(-70,37.5),(-23,37.5),(-15,32.5),
               (4,32.5),(12,37.5),(60,37.5)]],125*Y,3,4)
    plate=plate.common(step)
    bead=strip([V(x,665,z) for x,z in [(-25,42),(-15,36),(4,36),(14,42)]],56*Y,4,5)
    q=q.fuse(bead).removeSplitter().cut(step).removeSplitter()
    q=trim(q,[slab(20,12,3.4,30,25,x,y) for x,y in sites])
    plate=trim(plate,[cyl(x,y,20,5.6,30) for x,y in sites])
    return q,plate

def populate():
    barrel,stub,bush=pivot()
    base,plate=mount()
    def pair(key,name,q,c,off,group='Arm structure',ids=('05','02')):
        for h,s,row in [('R',1,ids[0]),('L',-1,ids[1])]:
            add('TA'+key+h,name+' '+h,'P242-'+row,moved(q if s==1 else q.mirror(O,Y),origin),
                c,V(off.x,s*off.y,off.z),group)
    pair('Tube','Swaged pivot tube',tube(),'#4c565b',-60*X,'Arm pivot')
    pair('Shaft','Hollow pivot shaft',barrel,turned,-125*X,'Arm pivot')
    for tag,s in [('In',-1),('Out',1)]:
        for k,n,q,col,d in [('End','Pivot shaft end, M14 x 1.5 envelope',stub,bright,136),
                             ('Bush','Flanged rubber pivot bushing',bush,rubber,76)]:
            pair(k+tag,n+' '+tag,q if s<0 else spun(q,X,180,mid*Y),col,-125*X+s*d*Y,'Arm pivot')
    for k,n,q,col,d in zip(('Inner','Outer'),('Inboard pressing','Outboard pressing'),
                           weldment(),('#657075','#515d62'),(-115,106)):
        pair(k,n,q,col,d*Y)
    for k,n,q,off in zip(('Throat','Passage','Eye'),('CV access sleeve','Forward pass-through sleeve',
                       'Lower shock mounting sleeve'),eyes(),[90*Z,-75*Z,-90*Z]):
        pair(k,n,q,iron,off)
    pair('Brace','Scalloped pivot reinforcement',wing(),'#555e63',145*Y)
    for i,q in enumerate(clips(),1):pair('Stay'+str(i),'Folded line stay '+str(i),q,gun,-56*Z)
    pair('Link','Outer pivot carrier',base,'#3c494e',128*Y,'Arm mounts',('14','13'))
    pair('Plate','Stepped clamping plate',plate,'#98876b',128*Y-80*Z,'Arm mounts',('16','15'))

if __name__=='__main__':
    populate()
    save_study('Arms',.034,check_fit)
