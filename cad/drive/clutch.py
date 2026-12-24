"""Driven plate and release stack on the input axis, PET 301-05 and 301-10."""
from layout import *
def clutch():
    def put(k,name,row,q,c,d):
        drivetrain(k,name,row,axis_x(q,0,0,66),c,d*X,'Clutch')
    plate='P176-03'
    press='P176-02'
    # Short input member terminates at the forward gearbox web.
    # Reported 5 mm projection beyond the bell face at -196.
    shaft=lathe([(0,-201),(5.5,-201),(6,-200),(6,-189),(9.2,-187),(9.2,-163),
                 (11.3,-160),(11.3,-94),(0,-94)])
    shaft=shaft.fuse(teeth(24,9.26,10.32,-186.8,22.8))
    put('InputEnd','Transmission input spline and pilot end','P187-19',shaft,iron,68)
    disc=lathe([(8,-195.6),(16,-195.6),(17,-194.8),(17,-194),(22,-193),(36,-193),
          (47,-191.5),(105,-191.5),(105,-189.5),(46,-189.5),(35,-190.4),(21,-190.4),
          (19,-188),(19,-170),(17,-168),(8,-168)])
    disc=disc.cut(teeth(24,9.26,10.32,-206,43,.16))
    holes=orbit(cyl(92.5,0,-198,3.38,18),range(0,360,15))
    disc=trim(disc,holes+orbit(cyl(55,0,-197,5.25,15),range(0,360,60))+
              orbit(slab(19,6,2.7,-197,15,59,0),range(30,360,60)))
    put('ClutchDisc','Rigid driven plate with 24 spline hub',plate,disc,iron,-169)
    for j,z in enumerate([-194.85,-189.4]):
        facing=lathe([(74,z),(107.1,z),(107.5,z+.4),(107.5,z+2.86),(107.1,z+3.26),(74,z+3.26)])
        facing=trim(facing,holes+orbit(cyl(92.5,0,z-.1 if j==0 else z+1.75,5.2,1.6),range(j*15,360,30)))
        put('Friction'+str(j+1),'Clutch lining '+str(j+1),plate,facing,'#594c42',-220+98*j)
    ring1=lathe([(76,-186),(107,-186),(109,-183),(109,-175),(102,-172),
                 (96,-172),(88,-165),(83,-165),(81,-175),(76,-178)],[.5,.7,1,.7,1,.6,1,.7,.6,.7])
    put('ClutchRing','Pressure ring',press,ring1,turned,-89)
    cover=lathe([(112,-191),(129,-191),(129,-187),(117,-187),(113,-161),
                 (105,-155),(77,-155),(77,-159),(104,-159),(109,-163)],
                [.5,.6,.5,.8,3,2,.7,.6,1,.75])
    cover=trim(cover,orbit(cyl(121,0,-195,4.35,14),range(0,360,60))+
               orbit(cyl(121,0,-195,3.8,14),range(15,360,120))+
               orbit(slab(23,32,5,-196,14,128,0),range(30,360,60))+
               orbit(slab(18,25,4,-163,14,91,0),range(0,360,60)))
    put('ClutchCover','Pressed pressure plate cover',press,cover,cast,-27)
    diaphragm=lathe([(24,-137.55),(79,-164.5),(89,-164.5),(89,-161.3),
                     (80,-161.3),(24,-134.5)])
    diaphragm=trim(diaphragm,orbit(box(16,-.92,-170,55,1.84,45).fuse(cyl(70,0,-170,2.45,45)),range(0,360,20)))
    put('Diaphragm','Slotted diaphragm spring',press,diaphragm,gun,-56)
    guide=lathe([(12,-147),(14,-147),(14,-111),(30,-111),(30,-106.3),(12,-106.3)],
                [.38,.45,.9,1,.5,.4])
    guide=trim(guide,orbit(cyl(24.5,0,-115,3.3,12),[0,180]))
    put('ReleaseGuide','Release bearing guide sleeve','P178-02',guide,turned,54)
    sleeve=lathe([(14.3,-131),(21,-131),(22,-128),(32,-127),(34,-125),
                  (34,-117),(28,-115),(25,-113),(14.3,-113)],[.4,.6,.8,.6,1,.7,.8,1,.5])
    sleeve=joined(sleeve,[box(26,-6.5,-125,16,13,8),box(-42,-6.5,-125,16,13,8)])
    put('ReleaseBearing','Clutch release bearing with two ears','P178-20',moved(sleeve,-2.75*Z),iron,19)
