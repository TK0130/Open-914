"""914-4 Boge damper exteriors, loose pair. Eye centres at Z0, all lengths in mm."""
from assembly import check_fit
from bench import *

eye_width=32.
shoulder=460. # display pose only, not an extended or compressed limit
body_radius=22.25
seat_z=86.
def turned_part(points,fillets):
    return lathe(points,[fillets.get(i,0) for i in range(len(points))])

def barrel():
    # Closed exterior with rod-guide pocket. Leave the internals unsectioned.
    r=body_radius
    p=[(0,12),(13,12),(20.6,21),(r,25),(r,285),(22,287),(22,292),
       (21.3,293),(21.3,295),(18.6,295),(18.6,290),(8.15,290),(8.15,251),(0,251)]
    shell=turned_part(p,{1:3,2:5,3:4,4:1,6:.6,8:.5,10:.45})
    # Saddle the formed bottom on the eye barrel. Keep a narrow weld relief.
    shell=shell.cut(cyl(-35,0,0,20.05,70,X))
    # Two opposed spring pan support lugs indicated at the foot of PET item 1.
    lug=lathe([(21.8,seat_z-10),(25.8,seat_z-5),(25.8,seat_z),(21.8,seat_z)],
              [0,1.4,.55,0]).common(box(-9,18,seat_z-13,18,12,16))
    return shell.fuse([lug,spun(lug,Z,180)]).removeSplitter()

def stem():
    # M12 x 1.5 male profile, small runout and opposed wrench flats.
    z=shoulder
    rod=turned_part([(0,252),(8,252),(8,z-.4),(7.6,z),(5,z),(5,z+1.45),
                  (5.98,z+2.43),(5.98,z+58.4),(4.9,z+59.48),(4.9,z+64),
                  (4.4,z+64.5),(0,z+64.5)],{4:.25,5:.25,9:.26})
    helix=Part.Wire(Part.makeHelix(1.5,54,5.12))
    tooth=outline([V(x,0,h) for x,h in [(5.12,-.10),(6.09,-.665),(6.09,.665),(5.12,.10)]],
                  0)
    tool=helix.makePipeShell([tooth],True,True)
    rod=rod.cut(moved(tool,(z+2.83)*Z))
    for x in [-10,3.5]:
        rod=rod.cut(box(x,-7,z+59.6,6.5,14,7))
    bands=[250,z+14.3,z+29.3,z+44.3,z+66]
    sections=[rod.common(cyl(0,0,a,10,b-a)) for a,b in zip(bands,bands[1:])]
    return sections[0].fuse(tuple(sections[1:]))

def populate():
    def pair(k,title,q,col,d,row='P245-12'):
        for side,x in [('R',78),('L',-78)]:
            add('Boge'+k+side,title+' '+side,row,moved(q,x*X),col,d,'Boge dampers')
    def eye(p,r):
        return spun(turned_part(p,r),Y,90)
    dark='#40474b'
    pair('Tube','Boge damper tube with pan supports',barrel(),dark,12*Z)
    pair('Eye','Lower rolled eye',eye([(16,-13),(20,-13),(20,13),(16,13)],
         {0:.45,1:.75,2:.75,3:.45}),dark,-35*Z)
    b=eye([(11.65,-15),(16.6,-15),(17.35,-14.2),(17.35,-13.1),
           (15.95,-13.1),(15.95,13.1),(17.35,13.1),(17.35,14.2),
           (16.6,15),(11.65,15),(11.55,13),(11.55,-13)],
          {0:.45,1:.6,2:.7,3:.4,4:.35,5:.35,6:.4,7:.7,8:.6,9:.45})
    pair('Bush','Bonded rubber eye bushing',b,'#24272b',50*X-35*Z)
    t=eye_width/2
    sleeve=eye([(9.1,-t+.6),(9.7,-t),(11.15,-t),(11.5,-t+.35),
              (11.5,t-.35),(11.15,t),(9.7,t),(9.1,t-.6)],{})
    pair('Sleeve','Lower eye inner sleeve',sleeve,'#adb5b8',90*X-35*Z)
    gland=turned_part([(8.1,290.1),(18.4,290.1),(18.4,295.2),(22.65,295.2),
              (22.65,298.6),(20,300.6),(12,300.6),(12,297.4),(8.1,297.4)],
              {1:.7,3:.45,4:.85,5:2,6:.6})
    pair('Guide','Crimped damper head',gland,'#61686c',41*Z)
    wiper=turned_part([(8.05,297.5),(11.9,297.5),(11.9,301.1),(10,301.1),
                  (8.2,302.1),(8.05,301.9)],{2:.55,3:.35})
    pair('Wiper','Piston rod scraper',wiper,'#212327',59*Z)
    pair('Rod','Piston rod and M12 x 1.5 stud',stem(),'#c6d0d7',83*Z)
    cap=turned_part([(8.2,381.8),(10.5,381.8),(10.5,377.2),(23.4,377.2),
             (23.4,374),(24.9,374),(24.9,378.7),(12,378.7),(12,383.3),(8.2,383.3)],
             {1:.45,2:1,3:.8,6:1.65,7:.7,8:1.4})
    pair('Cap','Stepped Boge stop cap',moved(cap,17.5*Z),'#949994',118*Z,'P245-31')
if __name__=='__main__':
    populate()
    Part.setStaticValue('write.surfacecurve.mode',1)
    save_study('Boge',.03,check_fit)
