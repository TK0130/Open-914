"""R04 center details. All tooling profiles and hinge dimensions are estimates, in mm."""
from body_tools import *

def draw_drain(pan,x,y,r,t):
    # Replace flat annulus with a pressed step and an upturned lip.
    def ring(profile):
        face=Part.Face(poly([(x+rho,y,z) for rho,z in profile]))
        return face.revolve(v(x,y,0),Z,360)
    pan=pan.cut(cyl(x,y,-2*t,r+14,4*t))
    return pan.fuse(ring([(r,7),(r+t,7),(r+t,3.5),(r+8,3.5),(r+13,0),
                          (r+15,0),(r+15,-t),(r+12.6,-t),(r+7.6,3.5-t),(r,3.5-t)]))

def covers(put,tunnel,start,end,z):
    for key,x,l,w,ref,where in [('C11',start+100,126,94,'P292-01','front'),
                                ('C12',end-118,158,102,'P291-61','rear')]:
        lid=rounded(x-l/2-13,-w/2-12,z,l+26,w+24,1.1,23)
        lid=lid.fuse(rounded(x-l/2+7,-w/2+6,z+1.1,l-14,w-12,4,19))
        lid=lid.cut(rounded(x-l/2+8.1,-w/2+7.1,z-1,l-16.2,w-14.2,5,18))
        for yy in [-15,15]:
            lid=lid.fuse(rounded(x-l/2+22,yy-5,z+5.1,l-44,10,3,4.8))
            lid=lid.cut(rounded(x-l/2+23,yy-4,z+3,l-46,8,4,3.8))
        for xx in [x-l/2-5,x+l/2+5]:
            for yy in [-w*.29,w*.29]:
                lid=lid.cut(cyl(xx,yy,z-2,2.8,6))
                tunnel=tunnel.cut(cyl(xx,yy,z-3,2.1,6))
        put(key,where.title()+" tunnel access lid",ref,"PET 801-05 "+where,lid,"#e9b968")
    return tunnel

def outer(sill,x0,y,g):
    for xx in [x0+a for a in (95,195,380,480,580,680,780,980,1080,1180)]:
        sill=sill.fuse(rounded(xx-14,y-g-7,24,28,7,105,12,Y))
        sill=sill.cut(rounded(xx-14+g,y-7,24+g,28-2*g,10,105-2*g,12-g,Y))
    for xx in [x0+284,x0+872]:
        sill=sill.cut(cyl(xx,y-5,82,16,9,Y))
    return sill

def threshold(x0,end,y,h):
    # Bent outer lip, short upstand and clip line on the lower ledge.
    points=[(-111,0),(1,0),(7,-5),(22,-5),(22,-21),(20.8,-21),
            (20.8,-6.2),(6.5,-6.2),(.5,-1.2),(-111,-1.2)]
    a=prism([(x0+30,y+yy,h+1.2+z) for yy,z in points],X*(end-x0-55))
    # Lower step must be outboard of the rail.
    for xx in [x0+90,x0+325,x0+560,x0+795,x0+1030,end-80]:
        a=a.cut(cyl(xx,y+12,h-12,3.2,16))
    for yy in [y-87,y-47]:
        a=a.fuse(rounded(x0+95,yy-8,h+1.2,end-x0-195,16,4,7.8))
        a=a.cut(rounded(x0+96.2,yy-6.8,h-1,end-x0-197.4,13.6,5,6.6))
    return a

def seats(put,x,t):
    for side,sign in [('L',-1),('R',1)]:
        for lane,dy in [('I',220),('O',470)]:
            y=sign*dy
            def save(n,name,pid,rd,shape,color):
                put('C'+str(n)+side+lane,name+' '+side+' '+lane,pid,rd,shape,color)
            strip=[(-29,0),(-14,0),(-10,-7),(10,-7),(14,0),(29,0),(29,-1.3),
                   (14.8,-1.3),(10.8,-8.3),(-10.8,-8.3),(-14.8,-1.3),(-29,-1.3)]
            brace=prism([(x-463,y+a,z-t) for a,z in strip],X*530)
            for xx in [x-411,x-241,x-71]:
                brace=brace.cut(cyl(xx,y,-t-12,5,9))
            save(13,'Seat floor reinforcement','S05','PP341',brace,'#598b93')
            hat=[(-24,0),(-15,0),(-11,10.5),(11,10.5),(15,0),(24,0),(24,1.5),
                 (16,1.5),(12,12),(-12,12),(-16,1.5),(-24,1.5)]
            base=prism([(x+a,y-34,z) for a,z in hat],68*Y)
            for xx in [x-20,x+20]:
                for yy in [y-24,y+24]:
                    base=base.cut(cyl(xx,yy,-1,2.6,5))
            save(14,'Hinge saddle','S03','PP313',base,'#447d8d')
            fixed=rounded(x-2,y-26,12,31,52,4,3).cut(box(x-4,y-13,11,17,26,7))
            for yy in [y-25,y+13]:
                fixed=fixed.fuse(cyl(x,yy,22,8,12,Y))
            bore=cyl(x,y-30,22,3.6,60,Y)
            fixed=fixed.cut(bore)
            for yy in [y-18,y+18]:
                fixed=fixed.cut(cyl(x+20,yy,10,3.2,9))
            leaf=rounded(x-63,y-12,16,64,24,5,5).fuse(cyl(x,y-12,22,8,24,Y)).cut(bore)
            for xx in [x-50,x-24]:
                leaf=leaf.cut(cyl(xx,y,14,3.2,9)).cut(cyl(xx,y,19,5.2,5))
            pin=cyl(x,y-26,22,3.4,54,Y).fuse(cyl(x,y-29,22,5.6,3,Y))
            pin=pin.cut(cyl(x,y+26.5,16,1,12))
            for angle in [0,15,30]:
                sample=leaf.copy()
                sample.rotate(v(x,y,22),Y,angle)
                assert all(sample.common(other).Volume<.01 for other in [fixed,base,pin])
            for n,name,item,color in [(15,'Hinge fork',fixed,'#aa643d'),
                                      (16,'Hinge leaf',leaf,'#efb55b'),(17,'Hinge pin',pin,'#385469')]:
                save(n,name,'S04','PP347',item,color)
