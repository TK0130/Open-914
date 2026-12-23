"""Rear decklid pivot repair pressing, turned insert and shoulder bolt."""
from forms import *
def cup():
    # Tangent two-step pressing. Shoulder and back profiles have matched radii.
    ring=lathe([(7.55,16),(19,16),(23,13),(28,7),(36,1.5),(48,1.5),
                (48,0),(35.55,0),(27,5.85),(22,11.85),(18.5,14.5),(7.55,14.5)],
               [0,6,6,9,10,0,0,11.5,7.5,4.5,4.5,0])
    limit=profile([V(x,y,-1) for x,y in [(-39,-22),(-16,-20),(-12,-22),(12,-22),(16,-20),(39,-22),
                     (39,22),(16,20),(12,22),(-12,22),(-16,20),(-39,22)]],[1,5,5,5,5,1,1,5,5,5,5,1],20*Z)
    return ring.common(limit)
def bolt():
    h=hexagon(13,12,5).common(Part.makeCone(6.45,15,5,V(0,0,17),-Z))
    b=lathe([(0,12.2),(6.15,12.2),(6.15,11.7),(6,11.55),(6,.45),(5.55,0),(3.15,0),
           (3.15,-3.1),(3.3,-3.4),(3.3,-10.9),(2.9,-11.3),(0,-11.3)],
           [0,0,0,0,0,0,.32,.15,0,0,0,0]).fuse(h)
    pitch=1.25
    segment=Part.makeHelix(pitch,pitch/4,3.22)
    wire=Part.Wire([moved(spun(segment,Z,i*90),i*pitch/4*Z).Edges[0] for i in range(24)])
    tooth=poly([(3.22,0,-.54),(4,0,-.09),(4,0,.09),(3.22,0,.54)])
    th=Part.Wire(wire.Edges).makePipeShell([tooth],True,True)
    th=moved(th,-10.6*Z).common(lathe([(0,-11.25),(3.1,-11.25),(4.15,-10.2),(4.15,-3.92),(3.24,-3.01),(0,-3.01)]))
    return moved(b.fuse(th),16*Z)
def bush():
    # Nominal major diameter relief for modeled screw. No engagement/load claim.
    return lathe([(4.05,16),(7.35,16),(7.35,14.5),(10,14.5),(10,12.2),(6.4,12.2),(6.4,5.1),
                  (6.05,4.75),(4.65,4.75),(4.05,5.35)],[0,.1,0,.25,.25,.35,0,0,0,0])
if __name__=='__main__':
    index['R17N']={'name':'PP312 weld insert','row':'P298-29','reference':'Included in repair kit, separate item unconfirmed'}
    export('Pivot',[('R17R',cup(),O,steel),('R17N',bush(),-Z*25,dark),('R18R',bolt(),Z*21,zinc)],
           {'nominal_thread_mm':8,'assumed_pitch_mm':1.25,'bearing_diameter_mm':12,'nominal_shoulder_length_mm':12,
            'stud_bore_clearance_model_only_mm':.1})
