"""Scuttle, plenum and front footwell panel. Local coordinates retain the earlier glass datums."""
from pans import *
slope=math.degrees(math.atan2(27,170))
length=math.hypot(170,27)
def cowl():
    s=strip([V(x,-739,z) for x,z in [(-14,-6),(-14,-17.4),(.6,-17.4),(.6,-.6),(length,-.6)]],1478*Y,1.2,3)
    p=[(-22,-690),(-22,690),(15,690),(63,717),(length+1,735),(length+1,-735),(63,-717),(15,-690)]
    s=s.common(profile([V(x,y,-24) for x,y in p],[0,0,48,52,0,0,52,48],36*Z))
    # Sixteen pressed openings. Each has a turned edge extending below the cowl.
    for i in range(16):
        y=(i-7.5)*19
        rim=loft([(99,13,6.4,-1.2,87,y),(97,11,5.4,-2.1,87,y),(96.6,10.6,5.2,-4.6,87,y)])
        die=loft([(99,13,6.4,.5,87,y),(95,9,4.4,-1.5,87,y),(94.6,8.6,4.2,-5,87,y)])
        s=s.fuse(rim).cut(die)
    for k in [-1,1]:
        # Turned wiper dishes are tapered into the upper skin. Small round washer apertures are separate.
        recess=lathe([(10,-10),(14,-10),(17,-8),(24,0),(27,0),(27,-1.2),(24.55,-1.2),
                      (17.7,-9.1),(14.5,-11.2),(10,-11.2)],[0,2,3,4,0,0,4.8,4,2,0])
        s=s.cut(cyl(104,k*182,-6,25.8,12)).fuse(moved(recess,V(104,k*182,0)))
        s=s.cut(cyl(87,332*k,-4,4.55,8))
        for y in [436,517,601,664]:s=s.cut(cyl(-7,k*y,-21,2.7,9))
    return s.removeSplitter()
def plenum():
    p=[(16,-1.2),(16,-31),(42,-77.6),(141,-77.6),(158,-32),(158,-1.2)]
    q=strip([V(x,-248,z) for x,z in p],496*Y,1.2,6)
    for k in [-1,1]:
        end=profile([V(x,k*246.8,z) for x,z in p],[0,5,6,6,5,0],1.2*k*Y)
        q=q.fuse(end)
        spout=lathe([(8,-94),(10,-94),(10,-82),(15,-78.2),(18,-78.2),(18,-77),(14.6,-77),(8.8,-81.5),(8.8,-92.8),(8,-92.8)],
                     [0,.5,3,4,0,0,3,4,.3,0])
        q=q.cut(cyl(87,209*k,-81,16.5,9)).fuse(moved(spout,V(87,209*k,0)))
    flange=loft([(80,318,21,-78.2,90),(73,311,18,-81,90),(70,308,16,-88,90)])
    cut=loft([(80,318,21,-76.5,90),(71,309,17,-80,90),(67,305,15,-89,90)])
    return q.fuse(flange).cut(cut).removeSplitter()
def footwell():
    # Main inclined sheet with stepped closure over the tunnel. Horizontal plenum shelf above it.
    q=strip([V(x,-614,z) for x,z in [(-231.27,.257),(-74.6,331),(-74.6,501.4),(25,501.4),(25,513)]],
                  1228*Y,1.2,7)
    for k in [-1,1]:
        q=q.cut(box(-255,426 if k==1 else -650,-21,202,224,352))
        for y,w in [(110,154),(329,164),(522,127)]:
            def field(i):return moved(spun(drawn(w-i,95-i,w-14-i,80-i,-i*1.2,8-i*1.2,13-i),V(1,1,1),120),V(-74,k*y,412))
            q=q.fuse(field(0)).cut(field(1))
        q=q.cut(slab(56,148,25,493,18,-18,k*356)).cut(cyl(-18,520*k,490,30,20))
        for y in (75,194,467):q=q.cut(cyl(-26,y*k,489,3.4,20))
    for y,r in [(-329,25),(115,17)]:q=q.cut(cyl(-112,y,409,r,80,X))
    for x,y,z,r in [(-138,-304,196,20),(-159,-228,154,9),(-123,238,227,16)]:
        n=unit(V(331,0,-156.8));q=q.cut(Part.makeCylinder(r,76,V(x,y,z)-n*38,n))
    return q.cut(profile([V(-260,y,z) for y,z in [(-126,-20),(-126,99),(126,99),(126,-20)]],[0,20,20,0],109*X))
if __name__=='__main__':
    def fit(s):return moved(spun(s,Y,-slope),V(-136,0,610))
    export('Cowl',[('U01',fit(cowl()),80*Z,steel),('U02',fit(plenum()),O,zinc),('U18',footwell(),-90*Z,dark)],
           {'slots':16,'pitch_mm':19,'wiper_spacing_mm':364,'vent_drain_bores_mm':16,'slope_degrees':slope})

