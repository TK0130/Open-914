"""PET 501-00. Local Z increases outboard from the vehicle centre plane."""
from assembly import check_fit
from bench import *

face_z=698.25
pitch_mm=65.
centres=[V(u*pitch_mm/2,v*pitch_mm/2,0) for u,v in [(-1,-1),(1,-1),(1,1),(-1,1)]]

def pressing():
    # Four shallow crowns, tangent corner blends and two nested draw radii.
    def blank(inset,z,h):
        a=49-inset
        r=203-inset
        q=box(-50,-50,z,100,100,h)
        for v in (X,Y,-X,-Y):
            q=q.common(Part.makeCylinder(r,h+2,(a-r)*v+(z-1)*Z))
        q=q.removeSplitter()
        q=edge_round(q,13-inset,lambda e:e.BoundBox.ZLength>h-.01)
        return roll(q,3.6-inset,2,z)
    pan=blank(0,0,8.2).cut(blank(2,2,9)).cut(cyl(0,0,-1,35,11))
    # Return around the centre opening, with the reverse face on the race.
    lip=lathe([(31,0),(36,0),(36,2),(33,2),(33,6.5),(31,6.5)],
              [3.3,0,0,1.3,.18,.18])
    q=pan.fuse(lip).removeSplitter()
    hole=lathe([(0,-1),(4.5,-1),(4.5,1.8),(4.7,2),(4.7,4),(0,4)])
    return moved(trim(q,[moved(hole,p) for p in centres]),face_z*Z)

def bolt(length=15):
    assert length in (15,16)
    head=hexagon(13,-5.3,4.95).common(Part.makeCone(6.25,6.25+4.95*sqrt(3),4.95,V(0,0,-5.3)))
    shank=lathe([(0,-.35),(6.2,-.35),(6.1,0),(4,0),(4,18),(0,18)],
                [0,.07,.07,.22,0,0])
    path=Part.Wire(Part.makeHelix(1.25,13.75,3.2332))
    tooth=outline([V(x,0,z) for x,z in [(3.2332,-.1042),(4.0833,-.595),
                                            (4.0833,.595),(3.2332,.1042)]],[.11,0,0,.11])
    tool=path.makePipeShell([tooth],True,True)
    blank=shank.cut(moved(tool,(length-13.5)*Z))
    print('thread removal',shank.Volume-blank.Volume,flush=True)
    assert shank.Volume-blank.Volume>90
    tip=blank.common(lathe([(0,-1),(10,-1),(10,length-6.8),(3.2,length),(0,length)]))
    return moved(spun(head.fuse(tip).removeSplitter(),X,180),(face_z+4)*Z)

def washer():
    # Compressed B8 comparison section, with a 6 degree split.
    section=outline([V(x,0,z) for x,z in [(4.15,0),(7.25,0),(7.25,2),(4.15,2)]],.1)
    return moved(Part.Face(section).revolve(O,Z,354),(face_z+2)*Z)

def ears():
    # Brake mounting pad. The concave relief between the two ears follows
    # the stripped arm photo. Axial offset from disc is still a trial.
    a=38.1
    z=638
    def p(x,y):return V(x,y,z)
    es=[arc(p(-92,-a+12),p(-77,0),p(-92,a-12)),
        arc(p(-92,a-12),p(-104,a),p(-92,a+12)),
        line(p(-92,a+12),p(-62,42)),line(p(-62,42),p(-32,34)),
        line(p(-32,34),p(-32,-34)),line(p(-32,-34),p(-62,-42)),
        line(p(-62,-42),p(-92,-a-12)),
        arc(p(-92,-a-12),p(-104,-a),p(-92,-a+12))]
    pad=Part.Face(Part.Wire(es)).extrude(12*Z)
    pad=edge_round(pad,3,lambda e:e.BoundBox.ZLength>11.9 and e.CenterOfMass.x<-89)
    pad=pad.makeChamfer(.75,[e for e in pad.Edges if e.BoundBox.ZLength<.001])
    drill=lathe([(0,637),(7,637),(7,638),(6.4,638.6),(6.4,649.4),(7,650),(7,651),(0,651)])
    return trim(pad,[moved(drill,V(-92,s*a,0)) for s in (-1,1)])

def receiver():
    # Partial wishbone casting. The throat clears the stub, then steps
    # down to an annular abutment against the bearing outer ring only.
    shell=lathe([(0,628),(52,628),(52,636),(54,637),(54,651),(49,653),
            (47,657),(46.5,667),(47.8,668),(47.8,671),(43,675),
            (42.5,698.25),(0,698.25)],[0,.9,.8,1,1.4,1.5,2,.55,.5,.8,1,.4,0])
    pad=lathe([(0,671),(3,671),(9.2,682),(9.2,697.65),(8.6,698.25),(0,698.25)],
              [0,1.5,2,.25,.2,0])
    shell=joined(shell,[moved(pad,p) for p in centres])
    shell=shell.fuse(ears()).removeSplitter()
    inside=lathe([(0,627),(49.5,627),(49.5,628),(48.5,629),(48.5,648),
          (33,656),(33,661.25),(37.5,661.25),(37.5,697.65),(38.1,698.25),
          (38.1,700),(0,700)],[0,0,0,.55,1.8,1.3,.2,.2,0,0,0,0])
    # Major diameter clearance envelope and blind drill point. No thread fit.
    tap=lathe([(0,680),(4.03,682.4),(4.03,697.55),(4.73,698.25),(4.73,700),(0,700)])
    return trim(shell.cut(inside),[moved(tap,p) for p in centres])

def populate():
    q=receiver()
    for s,hand,row in [(1,'R','05'),(-1,'L','02')]:
        add('WESeat'+hand,'Trailing arm bearing carrier and brake ears only '+hand,'P242-'+row,
            moved(spun(q,X,-90*s),station),'#565d61',-s*82*Y,'Bearing carriers')
    wheelpart('WEPlate','Rear bearing retainer','P242-31',pressing(),'#393f48',64*Z,'Bearing retainers')
    screw,lock=bolt(),washer()
    for i,p in enumerate(centres,1):
        wheelpart('WERing'+str(i),'B8 split lock ring '+str(i),'P242-38',moved(lock,p),'#ac9871',95*Z,'Bearing hardware')
        wheelpart('WEFix'+str(i),'M8 x 15 bearing retainer screw '+str(i),'P242-34',moved(screw,p),'#c9b384',137*Z,'Bearing hardware')

if __name__=='__main__':
    populate()
    save_study('WheelEnds',.025,check_fit)
