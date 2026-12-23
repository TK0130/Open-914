"""914-4 sill fasteners, assembled envelopes. No screw threads or elastic deformation."""
from cover import *
zinc='#b7ac8a'
steel='#bdc4c7'
black='#282a2b'
def annulus(ri,ro,z,h):
    return cyl(0,0,z,ro,h).cut(cyl(0,0,z-.1,ri,h+.2))

def rivet():
    # Two-piece drive rivet. Four fingers below the grip and a shallow pin seat.
    sleeve=lathe([(1.28,132.8),(2.05,132.8),(2.95,137.8),(2.47,139.3),
                  (2.47,141.625),(4.8,141.625),(4.8,142.55),(3.2,143.3),
                  (1.88,143.3),(1.88,142.65),(1.28,142.65)],
                 [0,.17,.25,0,0,.14,.28,.35,0,0,0])
    for a in (0,90):sleeve=sleeve.cut(spun(box(-4,-.32,131,8,.64,7.8),Z,a))
    pin=cyl(0,0,133,1.23,9.7).fuse(cyl(0,0,142.65,1.8,.65))
    return sleeve,pin.removeSplitter()

def upper_end():
    # Clip wraps the 1 mm ledge from its inboard edge. Upper leaf carries a
    # separate rubber distance piece under the body-side attachment tab.
    clip=strip([V(-6,y,z) for y,z in [(8,156.55),(-15.4,156.55),(-15.4,158.45),(8,158.45)]],12*X,.7,.87)
    clip=clip.fuse(cyl(0,0,154.65,3.8,1.8)).cut(cyl(0,0,153,2.2,8)).cut(cyl(0,0,158,2.95,3))
    spacer=lathe([(2.4,158.8),(7.6,158.8),(7.6,160.3),(6.95,160.85),
                  (6.95,164),(7.6,164.55),(7.6,166),(2.4,166)],[0,.26,.2,.24,.24,.2,.26,0])
    flat=annulus(2.15,4.5,167,.8)
    screw=Part.makeCone(.45,2.1,3.7,V(0,0,148.8),Z).fuse(cyl(0,0,152.5,2.1,15.3))
    head=hexagon(7,168.1,2.95).common(Part.makeCone(8,3.43,2.95,V(0,0,168.1),Z))
    screw=screw.fuse(cyl(0,0,167.8,4.25,.35)).fuse(head)
    return [('Clip','Speed nut','P302-34',clip,steel,-34),
            ('Spacer','End spacer','P302-29',spacer,black,36),
            ('SmallFlat','4.3 mm washer','P302-30',flat,zinc,59),
            ('Tapping','4.2 x 19 hex tapping screw','P302-27',screw,zinc,89)]

def underside():
    flat=annulus(3.2,6,-3.35,1.6)
    tooth=annulus(3.2,5.5,-4.05,.7)
    for i in range(10):
        tooth=tooth.cut(spun(box(2.8,-.33,-4.5,1.55,.66,2),Z,i*36))
    # Curved slotted head under the two washers. Model the major diameter.
    screw=cyl(0,0,-4.05,3,11.45).fuse(Part.makeCone(3,2.45,.55,V(0,0,7.4),Z))
    head=cyl(0,0,-7.75,5.35,3.7)
    head=edge_round(head,2.05,lambda e:e.BoundBox.ZMax < -7.74)
    screw=screw.fuse(head).cut(box(-7,-.76,-8,14,1.52,2.3))
    return [('LargeFlat','6.4 mm washer','P302-37',flat,steel,-32),
            ('Tooth','Internal tooth lock washer','P302-41',tooth,zinc,-51),
            ('Lower','M6 x 12 oval screw','P302-35',screw,zinc,-82)]

def hardware():
    sleeve,pin=rivet()
    for i,(x,y) in enumerate(upper,1):
        for role,label,shape,col,dz in [('Rivet','Expansion sleeve',sleeve,black,34),('Drive','Drive pin',pin,'#515455',62)]:
            yield role+str(i),label+' '+str(i),'P302-26',moved(shape,V(x,y,0)),col,dz
    for name,points,items in [('end',ends,upper_end()),('lower',lower,underside())]:
        for i,(x,y) in enumerate(points,1):
            where=('front','rear')[i-1] if name=='end' else ('front','middle','rear')[i-1]
            for code,label,row,q,col,dz in items:
                yield code+str(i),label+' '+where,row,moved(q,V(x,y,0)),col,dz
if __name__=='__main__':
    records={}
    for code,label,row,q,col,dz in hardware():
        write(code,q)
        records[code]=[label,row,col,dz]
    (build/'sill-fasten.json').write_text(json.dumps(records,indent=1))
