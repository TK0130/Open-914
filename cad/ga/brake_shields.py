"""PET 603-00 positions 3–6. X forward, Y up, local Z is absolute lateral station."""
from assembly import check_fit
from bench import *
from bearing_seats import receiver

centers=[V(46,56,0),V(46,-56,0),V(-72.5,0,0)]

def shield():
    # Pressed 1 mm sheet with an outboard rolled edge beyond the 282 mm disc.
    section=[(65,651),(87,651),(94,653.4),(133,653.4),(138,652),
             (146,652),(146,661),(145,661),(145,653),(138.15,653),
             (133.15,654.4),(93.85,654.4),(86.85,652),(65,652)]
    wire=outline([V(r,0,z) for r,z in section],
            [0,4,5,5,4,2.5,.24,.24,1.5,4,5,5,4,0])
    a=spun(Part.Face(wire).revolve(O,Z,276),Z,42)
    # Oblong draws along the inner land. Match the punch to the die,
    # leaving material under each pocket and preserving the three flat seats.
    def draw(width,length,z,h,r):
        q=slab(width,length,width/2-.1,z,h,75,0)
        return roll(q,r,2,z+h)
    top=draw(11,23,651.5,2.3,1.95)
    tool=draw(9,21,649,3.8,.95)
    angles=[75,93,111,129,147,164,196,213,231,249,267,285]
    a=joined(a,orbit(top,angles))
    return trim(a,orbit(tool,angles)+[moved(cyl(0,0,649,4.4,7),p) for p in centers])

def backing():
    # Strap behind the forward pair. Formed waist passes over the ear web.
    a=profile([V(x,y,652) for x,y in [(37,65),(54,65),(55,51),(52,43),
           (68,14),(66,7),(66,-7),(68,-14),(52,-43),(55,-51),
           (54,-65),(37,-65),(37,-51),(40,-43),(54,-14),(55,-7),
           (55,7),(54,14),(40,43),(37,51)]],
           [6,6]+[5]*8+[6,6]+[5]*8,1.6*Z)
    a=trim(a,[moved(cyl(0,0,650,4.4,6),p) for p in centers[:2]])
    # Relief for the bearing carrier neck.
    return a.cut(cyl(0,0,650,54.5,6))

def carrier():
    # The original wheel-end model stopped at the brake ears. Add three
    # cast fastening bosses and blind receiver holes on its outboard face.
    a=spun(receiver(),Z,180)
    for p in centers:
        wing=slab(p.Length-50+10.5,21,10,639,12,(p.Length+60.5)/2)
        wing=roll(wing,1.6,2,639)
        a=a.fuse(spun(wing,Z,math.degrees(math.atan2(p.y,p.x)))).removeSplitter()
    tap=lathe([(0,640.5),(4.06,642.6),(4.06,650.5),(4.56,651),(4.56,653),(0,653)])
    return trim(a,[moved(tap,p) for p in centers])

def bolt():
    h=hexagon(13,0,5.3).common(Part.makeCone(6.3+5.3*sqrt(3),6.3,5.3))
    return h.fuse(lathe([(0,0),(4,0),(4,-9.3),(3.3,-10),(0,-10)]))

def populate():
    def put(k,label,ref,q,c,d):
        a=moved(spun(q,V(0,1,1),180),station)
        for side,n in [('R',1),('L',-1)]:
            row=ref or ('P242-05' if n==1 else 'P242-02')
            add('BS'+k+side,label+' '+side,row,a if n==1 else spun(a,X,180,station) if k=='Carrier' else a.mirror(O,Y),
                c,n*d*Y,'Rear brake shield')
    put('Plate','Formed rear disc shield','P258-10',shield(),'#626b70',42)
    put('Strap','Shield retaining bar','P258-12',backing(),'#98998e',70)
    put('Carrier','Bearing carrier with shield bosses',None,carrier(),'#565d61',-65)
    screw=bolt()
    lock=Part.Face(outline([V(r,0,z) for r,z in [(4.2,0),(7.5,0),(7.5,2),(4.2,2)]],.09)).revolve(O,Z,354)
    for i,p in enumerate(centers,1):
        seat=p+(653.6 if i<3 else 652)*Z
        put('Lock'+str(i),'B8 shield washer '+str(i),'P258-15',moved(lock,seat),'#bd995c',92)
        put('Bolt'+str(i),'M8 x 10 shield screw '+str(i),'P258-13',moved(screw,seat+2*Z),'#abb6b8',118)

if __name__=='__main__':
    populate()
    save_study('BrakeShields',.024,check_fit,{k:.18 for k in parts})
