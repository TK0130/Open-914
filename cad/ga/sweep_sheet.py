"""Front elevation in inclined glazing coordinates. Use the actual lip mesh."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from sweep_layout import *
import json
here=Path(__file__).resolve().parent
build=here.parents[1]/'build'
report=json.loads((here/'blade-motion.json').read_text())
poses=report['poses']
sheet=Image.new('RGB',(1710,1190),'#f5f7f6')
d=ImageDraw.Draw(sheet)
ink='#173345'
def label(x,y,s,size=27,c=ink,bold=False):
    try:f=ImageFont.truetype('C:/Windows/Fonts/'+('segoeuib' if bold else 'segoeui')+'.ttf',size)
    except OSError:f=ImageFont.truetype('DejaVuSans'+('-Bold' if bold else '')+'.ttf',size)
    d.text((x,y),s,font=f,fill=c,anchor='lt')
def screen(x,y):return (round(855-1.15*y),round(982-1.15*x))
label(68,42,'914   /   Wiper sweep on the inclined windshield',43,bold=True)
label(69,106,'View from the front     •     350 mm blades     •     73 crank positions     •     Image reference CAD',26)
# The outline uses the outer edge of the installed glass mesh.
xyz=np.load(build/'master-mesh/G01.npz')['v']
pane_points=(xyz+[-104,0,0]-glass)@W
for t in np.load(build/'master-mesh/G01.npz')['f']:
    d.polygon([screen(x,y) for x,y,z in pane_points[t]],fill='#dde8eb')
for x in range(100,701,100):
    d.line([screen(x,537),screen(x,-537)],fill='#bdd1d8',width=1)
    label(815,screen(x,0)[1]-25,str(x),19,'#647d89')
for hand,fill,col in [('R','#f1d6b9','#a55321'),('L','#9bd3ce','#006862')]:
    v=np.load(build/'ga'/('SweepLip'+hand+'.npz'))['v']
    old=(v-glass)@W
    h=old[:,2]-crown(*old[:,:2].T)
    edge=v[h<.5]
    frame,p=placement(hand)['blade']
    edge=edge[np.argsort((edge-p)@frame[:,0])]
    def trace(sample):
        a=sample['blade'+hand]
        # Flex changes depth only, never these projected coordinates.
        line=(edge@np.array(a[:9]).reshape(3,3)+a[9:]-glass)@W
        return [screen(x,y) for x,y,z in line]
    traces=[trace(a) for a in poses[:36]]
    for a,b in zip(traces,traces[1:]):
        for p,q,r,s in zip(a,a[1:],b[1:],b):
            d.polygon([p,q,r,s],fill=fill)
    for i in range(0,36,5):d.line(traces[i],fill=col,width=2)
    d.line(traces[35],fill=col,width=7)
    d.line(traces[0],fill=ink,width=10)
    label(429 if hand=='R' else 1119,996,'Passenger side' if hand=='R' else 'Driver side',26,col,True)
label(68,1052,'Dark lines show park. The colored limits are at 175° of crank rotation. Grid spacing is 100 mm.',27,bold=True)
coverage=json.loads((here/'blade-coverage.json').read_text())
label(68,1104,'Projected sweep   '+str(coverage['previous']['glass_percent'])+'% before     /     '+str(coverage['trial']['glass_percent'])+'% revised.   Upper reach still needs measurement on a real car.',25)
sheet.save(here/'blade-sweep.png',optimize=True)
