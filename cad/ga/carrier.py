"""1973-on side-shift support. Local X is zero at the body-side bolt axes.
Use the seat study to register X and Y. Absolute Z is the vehicle floor datum.
"""
from assembly import check_fit
from common import *
from engine import motor
from firewall import firewall,length
from bench import save_study
bar_x=1493.
half_span=450.
pad_y=60.
paint='#554e46'
phosphate='#625d52'
seat_color='#709b99'
def item(k,label,row,q,c,d,group):
    add('Mount'+k,label,'P132-'+row if len(row)==2 else row,moved(q,bar_x*X),c,d,group)
def beam():
    # Pixel landmarks from the loose side-shift assembly. Register the
    # two outer eyes (73 and 747 in the 800 px photo) to the pocket pair.
    # The shift opening lies toward the driver's side.
    top=[(-450,51),(-235,46),(-178,57),(-144,76),(-113,72),(-88,32),
         (88,32),(165,40),(343,44),(450,55)]
    bottom=[(-450,26),(-231,18),(-175,6),(-140,-3),(-102,3),(97,3),
            (173,12),(369,16),(450,25)]
    web=yz(-3.3,top+bottom[::-1],[0]+[19]*(len(top)-2)+[0,0]+[19]*(len(bottom)-2)+[0],6.6)
    # Broad radiused flanges and a cored boss on the right.
    rails=[strip([V(-14,y,z) for y,z in edge],28*X,5,19) for edge in (top,bottom)]
    eyes=[cyl(0,s*half_span,18,16,54.5) for s in (-1,1)]
    seats=[cyl(0,s*pad_y,0,16,35) for s in (-1,1)]
    surround=[(-182,46),(-146,67),(-119,63),(-94,15),(-140,6),(-181,16)]
    aperture=[(-174,42),(-144,59),(-124,56),(-105,21),(-140,14),(-173,22)]
    boss=axle(-8,155,26,11,16)
    q=joined(web,rails+eyes+seats+[yz(-13,surround,10,26),boss])
    q=trim(q,[yz(-18,aperture,8,36),axle(-20,155,26,6.2,40)]+
           [cyl(0,s*half_span,10,5.5,70) for s in (-1,1)]+[cyl(0,s*pad_y,-6,4.4,48) for s in (-1,1)])
    item('Bar','Side-shift engine carrier with linkage window','19',q,paint,-64*Z,'Engine carrier')
def nut(af,ri,z,h):
    return hexagon(af,z,h).common(lathe([(ri,z),(af*.47,z),(af*.61,z+.95),
            (af*.61,z+h-.95),(af*.47,z+h),(ri,z+h)]))
def bolt(af,r,z,length,h):
    q=hexagon(af,z-h,h).common(lathe([(0,z-h),(.46*af,z-h),(.61*af,z-h+1.2),(.61*af,z),(0,z)]))
    return joined(q,[lathe([(0,z-.3),(r,z-.3),(r,z+length-.75),(r-.75,z+length),(0,z+length)])])
def inboard(s,side):
    group='Engine isolators'
    def here(k,label,row,q,c,d):
        item(k+side,label+' '+side,row,moved(q,s*pad_y*Y),c,d,group)
    # Stepped rubber perimeter and unequal studs from two AASE views.
    # Do not infer the internal bond or compliance from this exterior.
    mount=lathe([(0,-9),(3.3,-9),(4,-8.3),(4,35),(20.5,35),(21.5,36),(21.5,38),
         (22,38.8),(22,48.7),(21.4,49.4),(22,50.1),(22,61.2),(21.5,62),
         (21.5,64),(20.5,65),(4,65),(4,82.3),(3.3,83),(0,83)],
         [0,0,0,0,.5,.5,.25,.38,.3,.18,.3,.38,.25,.5,.5,0,0,0,0])
    here('Rubber','Bonded engine isolator and asymmetric studs','06',mount,rubber,15*Z)
    here('Lower','Lower M8 isolator nut','16',nut(13,4.1,-7,7),phosphate,-100*Z)
    # Triangular folded support, two vertical case holes and a gusset
    # at the outer edge. The case interface remains a plane hypothesis.
    bracket=strip([V(x,-17,z) for x,z in [(-17,67.5),(19.5,67.5),(19.5,135)]],34*Y,5,6)
    brace=xz(14,[(-14,69),(19,69),(19,129),(14,129),(-14,76)],2,3)
    bracket=joined(bracket,[brace])
    bracket=trim(bracket,[cyl(0,0,60,4.4,14)]+[axle(6,0,z,4.4,22) for z in (92,121)])
    if s<0:bracket=bracket.mirror(O,Y)
    here('Bracket','Crankcase support plate','02' if s<0 else '04',bracket,mag,V(36,0,76))
    here('Spring','B8 spring washer','14',ring(7.5,4.1,70,1.9).cut(box(-.5,0,69,1,9,4)),turned,106*Z)
    here('Upper','Upper M8 isolator nut','12',nut(13,4.1,71.9,6.5),bright,132*Z)
    for i,z in enumerate((92,121),1):
        here('CaseBolt'+str(i),'M8 x 20 case bolt '+str(i),'09',axis_x(bolt(13,4,17,20,5.4),0,0,z),
             turned,V(-58,0,76))
def outboard(s,side):
    group='Carrier ends'
    def here(k,label,row,q,c,d):
        item(k+side,label+' '+side,row,moved(q,s*half_span*Y),c,d,group)
    # The seat inherited two 7 mm holes, inconsistent with the PET M8
    # screws. Open these in the comparison copy only.
    pocket=moved(motor(),-bar_x*X-half_span*Y)
    pocket=trim(pocket,[cyl(x,-1,76,4.35,23) for x in (-35,35)])
    here('Seat','Trial engine carrier pocket','P294-27' if s<0 else 'P294-30',
         pocket if s>0 else pocket.mirror(O,Y),seat_color,155*Z)
    # Offset landing across the 52 mm opening with rolled transitions.
    base=strip([V(x,-11,z) for x,z in [(-42,88.5),(-22,88.5),(-15,74.5),(15,74.5),
               (22,88.5),(42,88.5)]],22*Y,4,4.3)
    base=trim(base,[cyl(0,0,69,5.5,13)]+[cyl(x,-s,83,4.35,12) for x in (-35,35)])
    here('Base','Offset solid outer base','22',base,iron,60*Z)
    here('Pin','M10 x 85 carrier bolt','36',bolt(17,5,18,85,6.4),turned,-162*Z)
    here('Ring','10.5 carrier washer','40',ring(10,5.25,76.5,2),bright,94*Z)
    here('Nut','Self-locking M10 carrier nut','48',nut(17,5.08,78.5,10),turned,122*Z)
    for i,x in enumerate((-35,35),1):
        def pair(k,label,row,q,c,d):
            here(k+str(i),label+' '+str(i),row,moved(q,V(x,-s,0)),c,V(0,0,d))
        pair('Fix','M8 x 20 base bolt','51',radial(spun(bolt(13,4,-90.5,20,5.3),X,180),30),turned,203)
        # Relief on the inner edge clears the pressed lip of the pocket.
        pad=slab(14,20,2,81.5,2.5).cut(cyl(0,0,80,4.4,6))
        relief=lathe([(0,81.85),(29.6,81.85),(34.4,84),(34.4,86),(0,86)])
        pair('Pad','Base retaining plate','57',pad.cut(moved(relief,V(-x,s,0))),gold,-55)
        pair('Lock','Base lock nut','59',radial(nut(13,4.1,73.5,8),30),iron,-89)
def carrier():
    beam()
    panel_trial=moved(spun(firewall(True),V(1,1,1),120),(length+1.2)*X)
    add('MountWall','Two-stage lower firewall pressing','P297-53',panel_trial,
        '#769da7',-180*X,'Firewall trial')
    for s,key in [(-1,'L'),(1,'R')]:
        inboard(s,key)
        outboard(s,key)
if __name__=='__main__':
    carrier()
    save_study('Carrier',.03,check_fit)
