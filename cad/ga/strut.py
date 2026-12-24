"""One 914-4 rear spring and its seating hardware. PET 502-00.
The local zero is the lower ground face of the unloaded spring.
"""
from assembly import check_fit
from common import *
from bench import save_study
height,mean_diameter,wire,turns,active=471.,95.,9.6,11.5,10.
# Locate only the upper bearing stack at the provisional R12R tower.
register=V(2075,558,578.8-521.7)
def spring():
    # Preserve winding count with a smooth lead change near either end.
    # Dead length, grind and transition shape are estimates.
    tail=(turns-active)/2
    low=10.25
    land=.85
    high=(height-2*land-2*tail*low)/active
    def ramp(t):
        a=.22
        if t<=-a:return 0
        if t>=a:return t
        return (t+a)**2/(4*a)
    def point(t):
        z=land+low*t+(high-low)*(ramp(t-tail)-ramp(t-turns+tail))
        return V(mean_diameter/2*cos(2*pi*t),mean_diameter/2*sin(2*pi*t),z)
    axis=Part.BSplineCurve()
    axis.interpolate([point(i/36) for i in range(int(turns*36)+1)])
    edge=axis.toShape()
    ring=Part.Wire([Part.makeCircle(wire/2,point(0),edge.tangentAt(edge.FirstParameter))])
    raw=Part.Wire([edge]).makePipeShell([ring],True,True)
    return raw.common(box(-58,-58,0,116,116,height))

def build_stack():
    def emit(k,title,n,q,color,offset):
        add('Strut'+k,title,'P245-'+str(n),moved(q,register),color,offset*Z,
            'Rear spring' if n in (22,38) else 'Rear damper mount')
    def spun_profile(p,radii):
        return lathe(p,[radii.get(i,0) for i in range(len(p))])
    emit('Coil','Rear coil spring, one of pair, free length',38,spring(),'#414c52',-85)
    lower=spun_profile([(23,-18),(29,-18),(40,-2.3),(54,-2.3),(60,1),(61,6),
                         (58.7,6),(57.9,2.5),(53.4,0),(38.8,0),(27.8,-15.7),(23,-15.7)],
                        {1:3.4,2:3,3:4,4:3,7:1.5,8:2,9:4,10:2})
    for a in (0,120,240):
        lower=lower.cut(spun(cyl(35,0,-17,2.35,22),Z,a))
    emit('Cup','Lower spring seat, Boge',22,lower,oxide,-170)
    upper=spun_profile([(6.4,500),(23,500),(33,492),(39,473.2),(54,473.2),
                         (61,469.5),(60,467.5),(53.5,471),(37.4,471),
                         (31.1,490.7),(22.2,497.8),(6.4,497.8)],
                        {1:6,2:8,3:3,4:6,7:3,8:4,9:5.8,10:4})
    emit('Hat','Dished upper spring seat',41,upper,iron,15)
    stop=spun_profile([(8.4,441),(21,441),(24,446),(24,454),(21,457),(24,460),(24,468),
                       (20,472),(22.5,476),(17,497.8),(10.8,497.8),(8.4,495.4)],
                      {1:2,2:2,3:2,4:1.45,5:2,6:2,7:2,8:2.8,9:2.1,10:1.8,11:1})
    emit('Stop','Rear damper compression buffer',34,stop,'#c9955c',-44)
    emit('StopDisc','Bump stop backing washer',33,lathe([(8.1,438.6),(21.5,438.6),(21.5,441),(8.1,441)],.28),turned,-63)
    emit('SeatDisc','Upper seat load washer',43,lathe([(6.3,500),(22,500),(22,502.2),(6.3,502.2)],.22),turned,33)
    bush=spun_profile([(6.1,502.2),(17,502.2),(17,504.7),(9,504.7),(9,538.6),
                        (8.4,539.2),(6.3,539.2),(5.25,538.15),(5.25,503.05)],{1:.5,2:.4,3:.5})
    emit('Sleeve','Flanged threaded sleeve M12 x 1.5',44,bush,gold,49)
    inside=spun_profile([(9.25,504.7),(18,504.7),(22.6,507),(26,517),(26,521.7),
                         (14.4,521.7),(14.4,522.68),(9.25,522.68)],
                        {0:.35,1:2,2:2.4,3:2.6,4:1,5:.25,6:.24})
    outside=spun_profile([(9.25,523.05),(14.4,523.05),(14.4,523.9),(25,523.9),
                          (25,528),(20.4,537.4),(18,539.2),(9.25,539.2)],
                         {1:.22,2:.25,3:.8,4:3,5:2,6:2.8,7:.4})
    emit('Lower','Lower articulated ring',45,inside,rubber,72)
    emit('Upper','Upper articulated ring',46,outside,'#34383b',105)
    disc=spun_profile([(6.4,539.2),(20,539.2),(23.5,537.4),(24.6,539.6),(20.6,541.7),(6.4,541.7)],
                      {1:2,4:3})
    emit('TopDisc','Dished top washer',48,disc,turned,128)
    nut=hexagon(19,541.7,11.5).common(lathe([(0,541.7),(9,541.7),(11.1,542.95),
       (11.1,551.6),(8.9,553.2),(0,553.2)]))
    nut=nut.fuse(lathe([(0,552.5),(8.9,552.5),(8.7,555.4),(7.8,556.2),(0,556.2)],[0,.45,.4,.3,0]))
    nut=nut.cut(lathe([(0,541),(7,541),(5.25,542.75),(5.25,555.3),(6.5,556.55),(0,556.55)]))
    emit('Nut','Upper locking nut M12 x 1.5, thread envelope',50,nut,gold,150)
    cover=spun_profile([(0,574),(7.8,572),(17,565),(27.8,543),(28.7,531.5),
                       (32,531.5),(33,530),(33,526.2),(32,523.9),(27.2,523.9),
                       (27.2,529),(26,529),(25.45,542),(15,563),(6.7,570),(0,571.8)],
                      {1:6,2:10,3:8,4:3,5:1,6:1.2,7:1.2,8:.6,9:.5,10:.35,11:.42,12:7,13:8,14:5})
    emit('Cap','Domed rear strut dust cap',53,cover,'#292d30',192)
if __name__=='__main__':
    build_stack()
    save_study('Strut',.025,check_fit)
