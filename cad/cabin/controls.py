"""Visible HVAC head and pull switches, not working electrical components."""
from core import *
def controls():
    def part(k,label,pn,q,col,d):
        add(k,label,pn,q,col,X*d,'Dash controls')
    climate='P377-21'
    frame=roll(panel(161,-56,519,190,56,6,5),1.8,0,166).cut(panel(154,-56,519,184,50,4,22))
    part('ClimateEdge','Heater bezel',climate,frame,satin,102)
    body=panel(132,-56,519,181,48,4,32)
    body=body.cut(panel(127,-56,519,178,45,3,34))
    slots=[panel(153,-56,z,137,4.4,2,19) for z in [506,519,532]]
    part('ClimateFace','Slotted heater and fresh air control panel',climate,trim(body,slots),face,80)
    for i,(z,c) in enumerate([(532,welt),(519,pad),(506,red)],1):
        y=-110
        lever=box(147,y-4,z-1.4,29,8,2.8)
        cap=roll(panel(174,y,z,28,10,3.8,11),2.5,0,185)
        part('Slider'+str(i),['Fresh air and fan lever','Distribution lever','Heater lever'][i-1],
             climate,lever.fuse(cap),c,125+i*26)
    part('ColdBand','Fresh air scale',climate,panel(164.1,-44,538,106,1.8,.75,.45),'#598bab',112)
    part('HeatBand','Heater scale',climate,panel(164.1,-44,512,106,1.8,.75,.45),'#bd5033',112)
    # Face of the US belt warning light, carried with the fascia.
    part('BeltLamp','Belt warning lens in fascia','P358-11',roll(panel(154,-56,561,59,13,1.7,9),1,0,163),red,118)
    for key,name,row,y,c in [('Light','Headlamps','P416-35',-544,liner),
                             ('Hazard','Hazard','P416-52',-497,red),
                             ('Fog','Fog lamps','P417-17',-450,'#d59937'),
                             ('Aux','Auxiliary switch','P417-15',-279,liner),
                             ('Lighter','Lighter','P417-40',-237,welt)]:
        def spindle(shape):return axis_x(shape,161,y,520)
        collar=lathe([(5.3,-28),(7.3,-28),(7.3,0),(13,0),(13,3.5),(11,5),(5.3,5)],
                     [0,.7,.6,.6,.8,.6,0])
        part(key+'Nut',name+' switch ferrule',row,spindle(collar),satin,111)
        pull=lathe([(0,-18),(4.6,-18),(4.6,10),(11,12),(13,17),(13,26),(11,27),(10,27),
                    (10,25),(0,25)],[0,.8,1,2,2,.8,.4,.2,.3,0])
        part(key+'Pull',name+' pull knob',row,spindle(pull),welt,155)
        part(key+'Insert',name+' inset',row,spindle(roll(cyl(0,0,25.12,9.8,2.3),1,2,27.42)),c,181)
