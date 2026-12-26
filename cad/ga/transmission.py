"""914-4 rear suspension of the gearbox. Coordinates relative to differential.
Use the same core as the drive study and substitute the fork castings.
"""
from assembly import check_fit
from common import *
from bench import save_study
from carrier import nut,bolt
from gear import rear_cover

# The two axes are scaled separately from the factory section. The flange
# diameter is the calibration assumption, not a measured production datum.
fork_x=324
span_y=197
pitch_x=86
body_color='#69979d'
def cover():
    # Smooth circular ends, paired lands, open webs, and a continuous slot
    # through all three levels of each end, opening toward the bell housing.
    pad=cyl(fork_x,span_y,62,23,48).fuse(slab(25,46,5,62,48,313,span_y)).removeSplitter()
    pad=pad.cut(cyl(fork_x,span_y,58,6.8,56)).cut(box(288,span_y-6.8,58,36,13.6,56))
    pad=trim(pad,[ring(28,15.5,z,11).translated(V(fork_x,span_y,0)) for z in (71,90)])
    def shelf(z):
        return profile([V(x,y,z) for x,y in [(278,58),(336,53),(346,192),(302,192)]],3,9*Z)
    web=yz(306,[(54,102),(194,102),(194,70),(85,6),(54,-21)],6,31)
    web=web.cut(yz(302,[(88,93),(166,93),(166,64),(87,19)],7,41))
    foot=strip([V(304,y,z) for y,z in [(55,-17),(85,7),(179,65),(196,66)]],36*X,9,11)
    ear=joined(pad,[shelf(101),web,foot])
    ear=trim(ear,[cyl(fork_x,span_y,55,6.8,63),box(285,span_y-6.8,55,39,13.6,63),
                  box(290,170,34,65,65,28)])
    q=rear_cover([ear,ear.mirror(O,Y)])
    add('ForkCover','Rear cover with forward-opening mounting slots','P184-07',
        moved(q,station),cast,-172*X,'Gearbox fork')

def hanger(side,s):
    pos=station+V(fork_x,s*span_y,0)
    def place(k,title,row,q,color,d,group='Transmission mounts'):
        add('Hang'+k+side,title+' '+side,'P185-'+row if len(row)==2 else row,
            moved(q,pos),color,d,group)
    # Replacement photographs show two flattened ends, a rolled edge
    # surrounding four reliefs in the rubber, and a projecting steel sleeve.
    plate=profile([V(x,y,137.5) for x,y in [(-53,-13),(-36,-29),(-17,-37),(17,-37),
          (36,-29),(53,-13),(53,13),(36,29),(17,37),(-17,37),(-36,29),(-53,13)]],
          [9,25,38,38,25,9]*2,2.5*Z)
    plate=trim(plate,[cyl(x,0,135,r,9) for x,r in [(0,29),(-pitch_x/2,4.45),(pitch_x/2,4.45)]])
    cup=lathe([(27,140),(34,140),(34,137.5),(31.5,136),(31.5,128),
               (32.2,126),(31.2,123.5),(27.8,123.5),(27,125)],
              [.5,.5,.4,1.5,1,1.3,1.5,1.5,.65])
    cap=joined(plate,[cup])
    place('Shell','Rolled rim and mounting flange','11',cap,'#43484b',48*Z)
    sleeve=lathe([(6.3,121),(12.5,121),(12.5,163),(6.3,163)],.32)
    place('Tube','Isolator crush sleeve','11',sleeve,bright,81*Z)
    core=lathe([(12.5,124),(14,124),(25,129),(27,126),(27,139),(24,144),
                (20,152),(13.7,159),(12.5,159)],[0,.65,1.25,0,0,2,3,.6,0])
    windows=[cyl(x,y,120,5.05,45) for x in (-9,9) for y in (-20.1,20.1)]
    core=trim(core,windows)
    place('Rubber','Bonded core with four reliefs','11',core,rubber,O)
    lower=lathe([(6.5,110),(30,110),(30,113),(22,114),(17,121),(6.5,121)],
                [.2,.55,.6,1.9,1,.3])
    place('Cup','Dished lower seat','12',lower,gold,-49*Z)
    # Upper washer is relieved at one side as in PET 302-05.
    top=lathe([(6.5,163),(15,163),(20,166),(29,166),(29,169),(19,169),(14.5,166),(6.5,166)],
              [.2,1.2,1,.5,.45,1.4,1,.25])
    top=top.cut(slab(25,16,6,160,12,-29,0))
    place('Base','Upper stop plate with edge relief','08',top,gold,116*Z)
    place('Nut','M12 x 1.5 lock nut','19',nut(19,6.1,166,14),iron,150*Z)
    place('Washer','Washer under through bolt head','18',ring(15,6.45,59,3),turned,-83*Z)
    place('Bolt','M12 x 1.5 x 125 through bolt','14',bolt(19,6,59,125,7.5),gold,-211*Z)
    for direction,t in [(-1,'Front'),(1,'Back')]:
        v=direction*pitch_x/2*X
        for k,label,row,q,d in [
            ('Screw','M8 x 20 flange screw','21',moved(spun(bolt(13,4,0,20,5.3),X,180),143*Z),89),
            ('Ring','8.4 flange washer','23',ring(8,4.2,135.9,1.6),-32),
            ('Lock','Flange lock nut','27',nut(13,4.1,127.9,8),-59)]:
            place(t+k,t+' '+label,row,moved(q,v),turned if k=='Ring' else gold,d*Z+direction*28*X)
    # The loose steel fixture in the rotisserie photograph is excluded.
    # Only the projecting body ears and the transverse pressing behind it
    # are represented. Folded sides leave access to the nut and screw heads.
    saddle=strip([V(-55,y,z) for y,z in [(-53,201.5),(-39,201.5),(-34,141.5),
             (34,141.5),(39,201.5),(53,201.5)]],110*X,3,5)
    saddle=trim(saddle,[cyl(x,0,137,r,14) for x,r in [(0,31),(-pitch_x/2,4.5),(pitch_x/2,4.5)]])
    saddle=trim(saddle,[bore(0,-61,174,13,122)])
    place('Saddle','Folded hanger pocket under luggage floor','P294-49',saddle,body_color,187*Z,'Rear floor support')

def channel():
    # Stop the rear return at X 2336. A trial ending at 2346 crossed the
    # rounded transition of R02 by 3014 cubic mm in this model.
    q=strip([V(x,-476,z) for x,z in [(-91,283.8),(-74,283.8),(-59,204),
             (59,204),(65,283.8),(72,283.8)]],952*Y,2,6)
    q=trim(q,[axle(-89,y,244,12,175) for y in (-320,320)])
    add('HangChannel','Rear floor transverse pressing','P294-49',
        moved(q,station+fork_x*X),steel,262*Z,'Rear floor support')

if __name__=='__main__':
    cover()
    for side,s in [('L',-1),('R',1)]:hanger(side,s)
    channel()
    save_study('Transmission',.025,check_fit)
