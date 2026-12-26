"""Inspection frames shared with the cabin studio. Edges come from the CAD meshes."""
import json
from pathlib import Path
import numpy as np
from mathutils import Vector
meta=json.loads(Path('cad/ga/parts.json').read_text())
def select(*groups):return [k for k,v in meta.items() if v[-1] in groups]
frames={}
shifts={}
def shot(name,keys,angle,w,h,offsets=None):
    offsets=offsets or {}
    shifts[name]=offsets
    rot=Vector(angle).to_track_quat('Z','Y').to_matrix()
    m=np.array(rot)
    low=[];high=[]
    for k in keys:
        with np.load(('build/ga/' if k in meta else 'build/master-mesh/')+k+'.npz') as data:
            pts=(data['v']+np.array(offsets.get(k,[0,0,0]))) @ m
            low.append(pts.min(0));high.append(pts.max(0))
    lo=np.min(low,axis=0);hi=np.max(high,axis=0)
    width=max(hi[0]-lo[0],(hi[1]-lo[1])*w/h)*1.10
    if name in ('GAstrut','GAstack'):width*=h/w
    frames[name]=(keys,((hi+lo)/2) @ m.T,angle,width,w,h)
shot('GAfull',list(meta),(-.78,-.96,.61),2048,1170)
shot('GAbare',select('GA crankshaft','GA piston group'),(-.46,-1,1.1),1280,962)
shot('GAhalf',['GACaseR'],(.45,-1,.46),1216,942)
shot('GAhead',['GAHeadR'],(.36,-1,.66),1190,830)
shot('GArocker',['GAHeadL']+[k for k in select('GA valve gear') if k.endswith('L')],(.24,-1,.66),1190,830)
shot('GAcylinder',['GABarrelAR','GAPistonRF','GARing1RF','GARing2RF','GARing3RF','GAPinRF','GARodRF'],(.5,-.49,1),1640,880,
     {k:[0,160,0] if 'Barrel' in k else [-78,0,0] if 'Pin' in k else [0,15*(3-i),0] for i,k in enumerate(['GARing1RF','GARing2RF','GARing3RF','GABarrelAR','GAPinRF'])})

train=select('GA valve gear')
shot('GAvalves',['GAHeadR']+[k for k in train if k.endswith('R')],(.34,1,.61),1824,900)
shot('GAseats',['GAHeadR']+[k for k in train if k.endswith('R') and k.startswith(('GAInsert','GAValve'))],(.12,-1,.38),1350,776)
shot('GAexhaust',[k for k in train if k.endswith('EAR')],(1,-.42,.41),1230,690)
shot('GAkeepers',[k for k in train if k.endswith('IAR') and k.startswith(('GALock','GARetainer','GASpring'))],(.95,.52,.54),1200,812,
     {'GARetainerIAR':[0,12,0],'GALock1IAR':[11,35,0],'GALock2IAR':[-11,35,0]})
shot('GAcomponents',[k for k in train if k.endswith('IAR')],(.85,-.25,.77),2220,669,
     {'GAValveIAR':[0,-72,0],'GAInsertIAR':[0,-21,0],'GAGuideIAR':[0,-18,0],
      'GASpringIAR':[0,18,0],'GARetainerIAR':[0,42,0],'GALock1IAR':[9,66,0],'GALock2IAR':[-9,66,0]})

drive=select('GA camshaft','GA pushrods','GA rockers')
bank=[k for k in select('GA rockers') if k.endswith('L')]
shot('GATrain',drive+train,(-.92,-.62,.56),2048,1080)
shot('GAbridge',['GAHeadL']+bank+[k for k in train if k.endswith('L')],(-.23,-1,.26),1880,850)
shot('GArock',bank[:12]+[k for k in bank if k.endswith(('IAL','EAL'))],(-.38,-1,-.51),1296,824)
shot('GAcam',select('GA camshaft'),(-.44,-1,.34),1440,874)
shot('GAtube',[k for k in select('GA pushrods') if k.endswith('IAR')],(.92,-.23,.39),1840,650,
     {'GATappetIAR':[0,-40,-7],'GAPushIAR':[0,5,36],'GASealInnerIAR':[0,-16,-2.6],'GASealOuterIAR':[0,23,3.7]})

oils=select(*['GA oil pump','GA oil filter','GA oil pressure','GA strainer','GA temperature sender'])
pump=select('GA oil pump')
shot('GAoil',oils+select('GA crankcase'),(-.72,1,-.91),1940,1090)
shot('GApump',pump,(1,-.42,.43),1210,940)
shot('GArotors',['GAPumpDrive','GAPumpIdler','GAPumpPin'],(1,-.75,.31),1000,840)
shot('GApumpopen',pump,(.43,-1,.59),2020,900,
     {k:[(meta[k][3][0]+158)*.62,0,-18 if k=='GAPumpIdler' else 0] for k in pump})
shot('GAcup',select('GA strainer'),(-.55,.9,.54),1050,1010,
     {k:np.array(meta[k][3])*.68 for k in select('GA strainer')})
shot('GAfilter',select('GA oil filter'),(-.68,.39,.6),1070,1050,
     {k:[0,0,z] for k,z in [('GAFilterCan',-71),('GAFilterBase',-42),('GAFilterSeal',-24)]})
shot('GAplate',select('GA temperature sender'),(-.39,-1,-.56),1050,950,
     {k:np.array(meta[k][3])*.47 for k in select('GA temperature sender')})
shot('GAcontrol',[k for k in select('GA oil pressure') if 'Control' in k],(-.62,1,-.4),910,970,
     {k:np.array(meta[k][3])*.52 for k in select('GA oil pressure')})

cool=json.loads(Path('cad/ga/cooler.json').read_text())
meta.update(cool)
shot('GAcooler',list(cool),(.55,-.29,1),1740,963,{k:[19,0,0] for k in ['CoolSeal1','CoolSeal2']})
shot('GAcoolface',list(cool),(1,-.29,.45),1560,876)

air=json.loads(Path('cad/ga/cooling.json').read_text())
engine=list(json.loads(Path('cad/ga/parts.json').read_text()))
meta.update(air)
fan=select('GA impeller')
castings=select('GA fan housing')
shot('GAair',list(air)+engine,(-1,-.64,.69),2020,1050)
shot('GAfanSplit',fan+castings,(-.48,-1,.42),1850,1030,
     {k:[-400 if k=='GAAirInlet' else -485 if k.startswith(('GAAirScrew','GAAirLock')) else
         -156 if k in fan else 0,0,64 if k=='GAAirLid' else 0] for k in fan+castings})
shot('GAimpeller',fan,(-1,.39,.31),1120,915)
shot('GAairFlaps',select('GA air flaps'),(.38,-.21,.31),1400,690)
shot('GAstat',[k for k in select('GA thermostat') if k!='GAStatWire'],(.39,-1,.46),1240,670)
shot('GAtins',select('GA cylinder tins'),(-.36,-.54,1),1310,1010)

carrier=json.loads(Path('cad/ga/carrier.json').read_text())
meta.update(carrier)
supports=select('Engine carrier','Engine isolators','Carrier ends')
end=[k for k in select('Carrier ends') if k.endswith('R')]
mounts=select('Engine isolators')
left=[k for k in mounts if k.endswith('L')]
shot('GAcarrier',supports,(-1,-.31,.38),2070,752)
shot('GAend',end,(-.76,-1,.88),945,876)
shot('GAendOpen',end,(-1,-.62,.49),1030,1100,
    {k:[0,0,z] for k,z in zip(end,[0,77,-65,106,133,104,-32,-48,104,-32,-48])})
shot('GAplatePair',mounts,(-.69,-.35,.49),1200,806)
shot('GAmount',left,(-.55,-.92,.46),1000,968,
     {k:np.asarray(meta[k][3])*.58 for k in left})
shot('GAwall',['MountWall'],(1,-.3,.47),2040,770)

rear=json.loads(Path('cad/ga/transmission.json').read_text())
meta.update(rear)
right=[k for k in rear if k.endswith('R')]
bond=[k for k in right if k.startswith(('HangShell','HangTube','HangRubber'))]
shot('GAtransmount',list(rear),(1,-.34,-.44),2080,895)
shot('GAtransfork',['ForkCover'],(-.79,-.48,.74),1290,975)
shot('GAtranscore',bond,(.36,-1,-1.55),1170,860)
shot('GAtransend',right,(-.47,-1,.45),1170,900)
shot('GAtranssplit',right,(-.48,-1,.37),1880,1880,
     {k:np.array(rear[k][3])*.72 for k in right})

reg=json.loads(Path('cad/ga/datums.json').read_text())
meta.update(reg)
bridge=[k for k in reg if k not in ('RegUpper','RegWall','RegRailL','RegRailR')]
isolator=[k for k in bridge if k.endswith('R') and k.startswith(('RegBracket','RegCaseBolt','RegRubber','RegUpper','RegLower','RegSpring'))]
gear=[k for k in json.loads(Path('cad/drive/parts.json').read_text()) if k!='TailCase']
shot('GAregister',list(reg)+list(rear)+[k for k in engine if not k.startswith('GACase')]+list(air)+gear,(-.57,-.71,-.70),2000,1320)
shot('GAregisterBar',bridge+select('GA oil filter')+['GAAirOutlet','GAFanWheel','GAFanPulley'],(-1,.46,-.59),2010,990)
shot('GAregisterPad',['RegCaseR']+isolator,(-1,.54,-.25),1080,950,
     {k:[-83 if 'Bolt' in k else -37,0,0] for k in isolator})
shot('GAregisterBay',list(reg)+list(rear),(.68,-.48,.75),1200,1080)

# Reuse original meshes with the placements of the native cabin study.
tub=json.loads(Path('cad/ga/tub.json').read_text())
moved_seats=json.loads(Path('cad/ga/tub-placement.json').read_text())
meta.update(tub)
shell=list(tub)+['C11','C12','C07L','C07R','C10L','C10R','RegUpper']
runners=[k for k in moved_seats if k.startswith('C1') or k.startswith(('Inner','Outer','Height','SeatTie','SeatLatch','SeatGrip'))]
seats=[k for k in moved_seats if k.startswith('Seat')]
shot('GAtub',shell+runners+seats+bridge+list(air)+gear+[k for k in engine if not k.startswith('GACase')],
     (-.93,-.66,.83),2040,1260,moved_seats)
shot('GApans',shell+runners+['ShiftHousing','GearLever','ShiftGaiter','ShiftKnob'],(-.56,-.35,1.12),1536,1050,moved_seats)
shot('GAhinges',[k for k in runners if k.endswith('L') or k.endswith(('LI','LO'))]+['TubC04','TubC03','C12'],(.47,-.74,.66),1250,850,moved_seats)
shot('GAports',['TubC05','TubClutchTube','TubThrottleTube','TubC03','C12','SelectorRod','TubeSupport3'],(.86,-.46,.53),1400,790,moved_seats)

strut=json.loads(Path('cad/ga/strut.json').read_text())
meta.update(strut)
head=[k for k in strut if strut[k][-1]=='Rear damper mount']
shot('GAstrut',list(strut),(-.42,-1,.21),920,2040)
shot('GAstack',head,(-.33,-1,.29),960,1740,{k:strut[k][3] for k in head})
shot('GAcup',['StrutCup'],(-.54,-.71,.82),920,650)
shot('GAhat',[k for k in head if k!='StrutCap'],(-.75,-.55,.55),920,765)
