"""1972–74 front cross panel in the revised lid frame. Millimetres."""
from assembly import check_fit
from bench import *
from release import register
from stations_fit import dx_f

paint='#b83d30'
zinc='#ad995f'
gray='#989a96'
# Half-pattern of the left/right averaged aperture centres in the supplier view.
centers=[0,90,181,280,391]
holes=[-y for y in centers[:0:-1]]+centers
studs=[('L',-38,-12),('R',46,-12),('Foot',2,-57)]
def yz(section,r,x):
    return outline([V(x,y,z) for y,z in section],r)
def aperture(y,z,r):
    return cyl(-1140,y,z,r,160,X)
def extrude(points,r,x,t):
    return Part.Face(yz(points,r,x)).extrude(t*X)
def side_slot(y,z,w,h):
    return moved(spun(slab(h,w,min(w,h)/2-.02,0,100),Y,90),V(-1120,y,z))

def drawn_field(base,contour,rad,depth):
    # Positive depth draws towards the trunk. Nested closed sections offset
    # the front and rear walls, leaving the centre as a thin, flat land.
    f=1 if depth>0 else -1
    face=-1080 if f>0 else -1081.2
    def die(inner):
        x0=face-1.2*f*inner
        path=[]
        for d,relief in [(-.6,0),(0,0),(2,.75),(abs(depth)-2,7.25),(abs(depth),8)]:
            path.append(yz(contour(relief+.43*inner),rad,x0+f*d))
        return Part.makeLoft(path,True,True)
    return base.fuse(die(0)).cut(die(1)).removeSplitter()

def pressing(lamp_trial=None):
    # PP340B and 91450203112B. Pair the end details about car centre.
    half=[(0,368),(372,368),(384,361),(398,368),(625,368),
          (625,200),(583,200),(547,136),(492,136),(460,128),(0,128)]
    pts=half[1:]+[(-y,z) for y,z in half[-2:0:-1]]
    pts.remove((0,128))
    web=extrude(pts,[5,4,4,4,4,7,5,10,6]*2,-1081.2,1.2)
    # Wide pressed pocket with shoulders at the outboard pair of holes.
    def ports(t):
        a=[(444-t,139+t),(444-t,195-t),(417-t,222-t),(347-t,222-t),
           (324-t,213-t),(285+t,213-t),(273+t,224-t)]
        return a+[(-y,z) for y,z in reversed(a)]
    web=drawn_field(web,ports,[5,17,14,8,5,5,5]*2,16)
    def rect(a,b,c,d):
        return lambda t:[(a+t,c+t),(b-t,c+t),(b-t,d-t),(a+t,d-t)]
    for n in (-1,1):
        a,b=sorted([n*291,n*342])
        web=drawn_field(web,rect(a,b,224,359),6,-11)
        a,b=sorted([n*461,n*511])
        web=drawn_field(web,rect(a,b,152,218),6,12)
    # The supplier face shows a shallow shield-shaped draw around the
    # lock access and three small piercings. Project the fastener axes
    # from the tilted saddle rather than copying the perspective in YZ.
    def shield(t):
        return [(-82+t,361-t),(51-t,361-t),(51-t,312+t),
                (-12,274+t),(-21,274+t),(-82+t,312+t)]
    web=drawn_field(web,shield,[6,6,7,5,5,7],-12)
    for key,y,z in studs:
        web=web.cut(register(cyl(-115,y,z,3.5,114,X)))
    # Ferrules pressed around the oil-cooler knockouts.
    for y in holes:
        shoulder=lathe([(20.9,0),(25.2,0),(25.2,.9),(24.2,1.3),(22.9,2.8),(20.9,2.8)],
                       [0,0,.25,.5,.5,.18])
        lip=moved(spun(shoulder,Y,-90),V(-1064.8,y,177))
        web=web.fuse(lip).cut(aperture(y,177,21))
    for n in (-1,1):
        for y,z,r in [(316,243,9.4),(486,182,6.5),(404,235,4.3),
                      (565,270,7),(565,338,7)]:
            web=web.cut(aperture(y*n,z,r))
        for y,z in [(226,195),(565,221)]:
            web=web.cut(side_slot(y*n,z,13,6.2))
    # Turn the bottom and end returns back into the luggage compartment.
    web=web.fuse(strip([V(x,-452,z) for x,z in [(-1080.6,132),(-1080.6,128),
                (-1059,128),(-1059,118)]],904*Y,1.2,3.2))
    for n in (-1,1):
        edge=strip([V(x,n*y,204) for x,y in [(-1080.6,620),(-1080.6,625),
                   (-1048,636),(-1033,636)]],161*Z,1.2,3)
        web=web.fuse(edge)
        for y in (() if lamp_trial else (429,504,573)):
            web=web.fuse(strip([V(x,y*n-26,z) for x,z in [(-1080.6,363),
                         (-1080.6,368),(-1063,368),(-1063,381)]],52*Y,1.2,3))
    if lamp_trial:web=lamp_trial(web)
    # Upper ledge follows the 9 mm plan crown of the existing trough.
    wires=[]
    for y in np.linspace(-363,363,9):
        x=-1215+dx_f+13-9*(1-(y/365)**2)+10
        section=strip([V(u,y,z) for u,z in [(-1080.6,364),(-1080.6,370),
                      (float(x)+.87,370),(float(x)+.87,383)]],Y,1.2,2.7)
        wires.append(min(section.Faces,key=lambda f:f.CenterOfMass.y).OuterWire)
    web=web.fuse(Part.makeLoft(wires,True,False,False,3))
    # Opening behind the catch and guide for the emergency access hole.
    web=web.cut(aperture(-19.5,338,6))
    # At the trough the diagonal offset of the end stations rescales
    # the inner wall to 365 mm half span. Retain a small assembly relief.
    # Carry the old F03 outer return angle onto the end panels. The bend
    # starts beyond the pressing for the last port, in the flat land.
    angle=math.degrees(math.atan(81/325))
    for n in (-1,1):
        edge=box(-1140,457 if n>0 else -857,0,250,400,500)
        end=web.common(edge)
        axis=V(-1076.6,n*457,0)
        # Swing the cut face around the inside radius and close the arc
        # with the actual section through the sheet.
        cut=Part.Face(web.slice(Y,n*457)[0])
        bend=cut.revolve(axis,-n*Z,angle)
        web=web.cut(edge).fuse(bend).fuse(spun(end,Z,-n*angle,axis))
    web=web.removeSplitter()
    add('NosePanel','Front cross panel with nine drawn ports','P297-07',
        web,paint,-82*X,'Nose pressing')

def plugs():
    # Recessed dish and paired flexible lips straddling the swaged edge.
    p=lathe([(0,-4),(18.2,-4),(19.6,-5.5),(23.2,-5.5),(24.2,-4),
             (24.2,-2.85),(20.75,-2.85),(20.75,1.32),(23.1,1.32),
             (23.1,2.4),(21.8,4.7),(19.5,4.7),(18.6,1),(0,1)],
            [0,.8,.8,.7,.8,.4,.3,.22,.42,.55,.8,.65,.8,0])
    for i,y in enumerate(holes,1):
        q=moved(spun(p,Y,90),V(-1065.2,y,177))
        add('NoseCap'+str(i),'Oil cooler aperture plug '+str(i),'P298-61',q,
             '#393b3b',-152*X,'Nose plugs')

def saddle():
    # A single drawn saddle transfers the three ear lands to the rear face
    # of the panel. The two end planes have different rakes. Use matching
    # edges around both profiles so the throat cannot twist across the die.
    def rim(d):
        return [(-87+d,366-d),(57-d,366-d),(57-d,316+d),
                (-4-d,278+d),(-36+d,278+d),(-87+d,316+d)]
    def seat(d):
        return [(-54+d,-1-d),(62-d,-1-d),(62-d,-47+d),
                (13-d,-75+d),(-17+d,-75+d),(-54+d,-47+d)]
    def form(d):
        return Part.makeLoft([yz(rim(d),[4,4,7,7,7,7],-1080),
            register(yz(seat(d),[4,4,7,7,7,7],-.85-d))],True,True)
    wall=form(0).cut(form(1.2))
    flange=extrude(rim(-9),[6,6,9,9,9,9],-1080,1.2)
    flange=flange.cut(extrude(rim(3),[4,4,7,7,7,7],-1081,4))
    flange=flange.cut(box(-1090,-150,366,120,300,25))
    wall=wall.fuse(flange)
    # Leave the top open to the striker and the manual catch.
    opening=extrude([(-32.6,35),(40.6,35),(40.6,-46.5),(-32.6,-46.5)],
                    [0,0,1.5,1.5],-102,116)
    wall=wall.cut(register(opening))
    for key,y,z in studs:
        # Flat lands follow the measured offsets in ReleaseCase.
        face=-.85 if key=='Foot' else -.8
        boss=cyl(-7.6,y,z,5.4,7.6+face,X)
        wall=wall.fuse(register(boss)).cut(register(cyl(-10,y,z,3.13,12,X)))
    add('NoseSeat','Drawn lower lock saddle with three captive bosses','P297-07',
        wall.removeSplitter(),paint,-36*X,'Lock saddle')

def fittings():
    # PET 803-00, items 13–15. Use the single socket-drive option.
    washer=lathe([(3.2,0),(6,0),(6,1.6),(3.2,1.6)],.1)
    ring=lathe([(3.1,1.6),(5.85,1.6),(5.85,3.2),(3.1,3.2)],.12).cut(box(0,-.44,1,8,.88,3))
    screw=lathe([(0,-8.8),(2.45,-8.8),(3,-8.25),(3,3.2),(5.85,3.2),(5.85,4.85),
                 (5.45,5.85),(4.3,6.55),(2.9,6.9),(0,6.9)],
                [0,.08,.12,0,.18,.5,.45,.5,.45,0])
    screw=screw.cut(hexagon(4,4.45,4))
    for key,y,z in studs:
        def mount(q):return register(moved(spun(q,Y,90),V(.85 if key=='Foot' else .9,y,z)))
        for k,name,row,part,c,gap in [
                ('Flat','6.4 mm plain washer','46',washer,gray,57),
                ('Ring','A6 split lock ring','42',ring,gray,83),
                ('Bolt','M6 x 12 lower lock screw','40',screw,zinc,115)]:
            add('Nose'+k+key,name+' '+key,'P314-'+row,mount(part),c,gap*X,'Lock screws')


if __name__=='__main__':
    saddle()
    fittings()
    pressing()
    plugs()
    save_study('NosePanel',.065,check_fit)
