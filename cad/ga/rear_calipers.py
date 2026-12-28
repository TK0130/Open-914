"""Late 914-4 rear fixed caliper. Local X forward, Y up, Z outboard.
All stations reference the 72.5 mm rear rotor and the saved D30 trial.
"""
from assembly import check_fit
from bench import *

center=119.7
face=19.95
split=663.75
bore_center=center*X
mount=92
half_pitch=38.1
pins=[(145.65,17.9,True),(145.65,-17.9,False)]

def piston():
    # Pad-facing annular lands, dust lip groove, adjuster bore and inner
    # snap-ring recess. The late aftermarket cup has a closed working face.
    path=[(0,.76),(5,.76),(5.55,.28),(8.6,.28),(9.15,.78),(12.7,.78),
          (13.25,0),(15.5,0),(16,.5),(16,1.6),(14.15,1.6),(14.15,4.45),
          (16.5,4.45),(16.5,29.5),(16,30),(14.4,30),(13.85,29.45),
          (13.85,27.5),(14.6,27.5),(14.6,26.15),(13.85,26.15),(13.85,9),
          (12.6,7.75),(10,7.75),(10,6.2),(6.4,6.2),(6.4,5.05),(0,5.05)]
    return moved(lathe(path,[0]+[.14]*8+[.2,.32,.32,.18,.14,.16,.14,.14,.08,.08,
                        .08,.08,.6,.55,.25,.35,.25,.35,0]),face*Z)

def dust():
    # Static bellows section. The inner bead keys to the piston and the
    # outer skirt wraps the short projecting neck of the casting.
    return lathe([(14.15,21.75),(15.7,21.75),(16.9,22.7),(18.35,21.05),
        (20.1,21.05),(21.45,23.85),(21.45,26.15),(21.05,26.15),
        (21.05,27.85),(21.45,27.85),(21.45,29.1),(20.05,29.1),
        (20.05,24.7),(19.1,22.6),(17.55,24.22),(14.15,24.22)],
        [.2,.4,.48,.72,.76,1,.13,.12,.12,.13,.2,.16,.4,.42,.45,.16])

def spring_ring():
    # Wire seat left open between the two ends. No interference preload.
    hoop=Part.Face(Part.Wire([Part.makeCircle(.65,V(21.7,0,27),Y)]))
    return spun(hoop.revolve(O,Z,354),Z,93)

def seal():
    return lathe([(16.5,32.1),(18.75,32.1),(18.75,35.1),(16.5,35.1)],.13)

def shoulder(pts,r,z,h,rounding=0):
    q=profile([V(x,y,z) for x,y in pts],r,h*Z)
    return roll(q,rounding,2,z+h) if rounding else q

def mirror_pair(q):return [q,q.mirror(O,Y)]

def shell(inner):
    # Distinct nose and lever-end casting. The pad opening and disc window
    # are left open between the two cheeks. Bolt stations are photographic.
    bridge=shoulder([(141.7,28.75),(158.2,28.75),(156.8,43),(150,61.5),
        (142.2,66),(126.5,64),(133.1,49)], [2,3,3,6,5,3,4],0,32.6,2.3)
    # Keep the inside of the bridges concentric to the wheel axis.
    bridge=bridge.cut(cyl(0,0,-1,142.7,36))
    web_base=25.75 if inner else 21.8
    web=shoulder([(104,27.1),(123,20.6),(142,21.5),(153,32.5),
        (151,56.5),(142,65),(114,51.2),(101,40)],
        [4,4,4,4,5,6,4,5],web_base,34.4-web_base,2.6)
    head=lathe([(0,24.7),(20.05,24.7),(20.05,29.45),(24.2,29.45),
          (24.2,45.7),(21.9,53.7),(18.3,56.5),(0,56.5)],
          [0,.2,0,.65,2,1.1,1.4,0])
    q=moved(head,bore_center)
    # Rounded casting spine and the paired guide bosses outside the pad slot.
    spine=loft([(54,66,8,29.55,122,0),(53,58,8,37,122,0),
                (39,45,9,51.5,119,0),(31,36,9,55.2,119,0)])
    nose=slab(18,54,5,21.4,11.6 if inner else 19.6,145,0)
    nose=roll(nose,1.55,2,33 if inner else 41)
    gusset=shoulder([(112,18.5),(137,15.5),(145,23),(146,49),
                     (132,52),(118,39)], [3,4,5,5,5,4],30,10,3)
    pieces=[spine,nose,*mirror_pair(bridge),*mirror_pair(web),*mirror_pair(gusset)]
    if inner:
        lug=shoulder([(79.8,30.8),(103,16.2),(123,24),(120,45.2),
                      (92,51.3),(79.8,46.4)], [7,5,5,5,9,6],25.75,16,1.4)
        pieces+=mirror_pair(lug)
        # Handbrake shaft housing. Leave its cross bore and adjuster
        # access open until the lever, cam and internal gear are measured.
        block=slab(42,44,7.2,41,35,119.7,0)
        pieces+=[roll(block,4,2,76),bore(119.7,-25.5,63,11.8,51)]
    else:
        pieces+=[moved(lathe([(0,53),(12,53),(11.8,57.2),(10.7,58.4),(0,58.4)],
                      [0,.6,.4,.35,0]),bore_center)]
    # Clear the boot skirt and wire at the mouth before adding the neck.
    # The pin clips sweep over the two recessed inner guide pads.
    ribs=joined(pieces[0],pieces[1:])
    ribs=ribs.cut(cyl(center,0,18,22.95,11.45))
    q=q.fuse(ribs).removeSplitter()
    if inner:
        slot=slab(27,17,1.8,33.45,30,150.1,19.9)
        q=trim(q,mirror_pair(slot))
    chamber=lathe([(0,18),(17.2,18),(17.2,24.7),(16.56,25.3),
        (16.56,32),(18.8,32),(18.8,35.2),(16.56,35.2),(16.56,50.65),
        (16,51.3),(0,51.3)],[0,0,0,.1,.06,.07,.07,.06,.24,.25,0])
    tools=[moved(chamber,bore_center)]
    if inner:
        tools.extend([bore(center,-30,63,7.2,60),bore(center,21,63,9.3,7),
                      cyl(center,0,50,5.6,14),cyl(center+11,0,49,5.1,31)])
    else:tools.extend([cyl(center,0,49,4.1,14),cyl(center,0,51,5.6,3)])
    for x,y,heavy in pins:
        tools.append(cyl(x,y,17,2.8 if inner or not heavy else 4.08,36))
        if not inner:tools.append(cyl(x,y,29.6,4.35 if heavy else 3.55,19))
    for n in (-1,1):
        if inner:
            tools.append(moved(lathe([(0,23),(7,23),(7,25.75),(6.2,26.55),
                (6.2,41.15),(6.8,41.75),(6.8,48),(0,48)]),V(mount,n*half_pitch,0)))
        for x,y in ((149,37),(138.8,55.6)):
            tools.extend([cyl(x,y*n,-1,3.65,48),cyl(x,y*n,30.2,6,18)])
        # Short transfer ports and square seal lands at the split face.
        tools.append(cyl(144.3,n*46.3,-1,1.55,25))
        if inner:tools.append(cyl(144.3,n*46.3,-1,3.8,2.45))
    return trim(q,tools)

def register(q):
    return moved(spun(q,V(0,1,1),180),station+split*Y)

def populate():
    def pair(key,title,ref,q,col,delta):
        for side,n,row in [('R',1,'P258-30'),('L',-1,'P258-27')]:
            a=register(q)
            add('RC'+key+side,title+' '+side,ref or row,a if n==1 else a.mirror(O,Y),
                col,V(-delta.x,n*delta.z,delta.y),'Rear caliper trial')
    for end,n in [('In',-1),('Out',1)]:
        def put(k,label,q,c,d,row=None):
            pair(k+end,label+' '+end,row,q if n==1 else q.mirror(O,Z),c,n*d*Z)
        put('Body','Rear caliper casting',shell(n<0),'#ba955b',117)
        put('Piston','33 x 30 piston',moved(piston(),bore_center),'#bac6cc',40)
        put('Seal','Square bore seal',moved(seal(),bore_center),'#464345',74)
        put('Boot','Piston dust boot',moved(dust(),bore_center),'#333b43',20,'P258-38')
        put('Ring','Dust boot retaining wire',moved(spring_ring(),bore_center),'#b5bcc1',54,'P258-40')
    for name,n in [('High',1),('Low',-1)]:
        loop=lathe([(1.75,-1.45),(3.7,-1.45),(3.7,0),(1.75,0)],.15)
        pair('Port'+name,'Half seal '+name,None,moved(loop,V(144.3,n*46.3,0)),
             '#373d42',n*25*Y)

if __name__=='__main__':
    populate()
    save_study('RearCalipers',.015,check_fit)
