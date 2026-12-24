"""Split air guide casting, timing aperture and joint screws."""
from common import *

def housing():
    # Traced landmarks of the two cast faces, looking aft. The right
    # plenum wraps farther down than the narrow left discharge.
    def envelope(x,d,t):
        a=axle(x,0,0,154-t,d)
        left=yz(x,[(0,119+t),(0,151-t),(-270+t,159-t),(-299+t,151-t),
                   (-299+t,66+t),(-178,66+t),(-118,10+t)], [6,8,30,22,16,49,11],d)
        right=yz(x,[(0,109-t),(282-t,112-t),(295-t,-53+t),(221,-54+t),
                    (185,-86+t),(120,-88+t),(0,-43+t)], [7,21,19,24,18,12,8],d)
        return joined(a,[left,right])
    # Hollow out both scrolls before splitting. The round inlet follows
    # the swept fan diameter. Leave the rear outlets open above each bank.
    shell=roll(roll(envelope(-276,81,0),7,0,-276),7,0,-195)
    cavity=roll(roll(envelope(-272,73,4),3,0,-272),3,0,-199)
    throat=turn([(122,-284),(125,-284),(129,-277),(138,-276),(138,-273),
                 (126,-273),(122,-279)],.7)
    top=cyl(-248,0,137,19,24)
    shell=joined(shell,[top,throat])
    shell=trim(shell,[cavity,axle(-292,0,0,122,26),axle(-206,0,0,69,20),
          panel(-204,-201,110,168,72,8,15),panel(-205,207,67,142,74,8,17),
          cyl(-248,0,127,15.5,45)])
    # Cast strengthening ribs on both outer faces, under the lip.
    ribs=[]
    for z in [-38,6,51,96]:
        ribs.append(panel(-282,203,z,157 if z<90 else 143,3,1.25,7))
    for y in [173,238]:
        ribs.append(panel(-282,y,29,3,151,1.4,7))
    for y in [-155,-206,-260]:
        ribs.append(panel(-196,y,111,3.5,80,1.5,6))
    for z in [16,61]:
        ribs.append(panel(-196,206,z,160,3.1,1.5,6))
    for y in [175,228,268]:
        ribs.append(panel(-196,y,-10,3.2,68,1.5,6))
    # Four drilled crankcase ears on the inboard face.
    studs=[(s*58,h*54) for s in (-1,1) for h in (-1,1)]
    ribs.extend(axle(-204,y,z,10,15) for y,z in studs)
    holes=[axle(-211,y,z,4.35,27) for y,z in studs]
    # Eight clamping screws in recessed seats at the split line.
    pads=[(-282,144),(-280,79),(-112,-99),(-24,-149),(94,-118),(278,-40),(267,100),(76,128)]
    shell=joined(shell,ribs+[axle(-250,y,z,9.4,29) for y,z in pads])
    shell=trim(shell,[panel(-201,-201,110,168,72,8,15),panel(-201,207,67,142,74,8,17)]+holes+[axle(-288,y,z,7.2,40) for y,z in pads]+
               [axle(-252,y,z,3.2,35) for y,z in pads])
    for k,title,x,d,delta in [('Inlet','Intake half',-300,64,-275),('Outlet','Discharge half',-236,60,-44)]:
        q=shell.common(box(x,-340,-180,d,680,380))
        put('Air'+k,title+' of fan housing','P104-47',q,mag,X*delta,'GA fan housing')
    lid=lathe([(0,155),(15.2,155),(15.2,161),(20.5,161),(20.5,165),(14,165),
               (13,163),(0,163)],[0,.7,.3,.8,1,.8,.7,0])
    put('AirLid','Timing inspection lid','P105-05',moved(lid,V(-248,0,0)),rubber,80*Z,'GA fan housing')
    screw=turn([(0,-253),(3.3,-253),(5.8,-251.5),(5.8,-249.4),(3,-249.4),(3,-229.4),(0,-229.4)],
                [0,1,1,.3,0,.4,0]).cut(box(-254,-.75,-7,3,1.5,14))
    lock=axis_x(ring(6,3.1,-249.4,1.4).cut(box(0,-.35,-250,8,.7,3)),0,0,0)
    for i,(y,z) in enumerate(pads,1):
        for k,name,row,q,d in [('Screw','M6 x 20 slotted screw','03',screw,342),
                               ('Lock','B6 split washer','01',lock,315)]:
            put('Air'+k+str(i),name+' '+str(i),'P105-'+row,moved(q,V(0,y,z)),turned,-d*X,'GA fan housing')
