"""Lay out the FreeCAD mesh renders, using the same sheet style as the dash."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
here=Path(__file__).resolve().parent
work=here.parents[1]/'build/ga'
navy,teal,gray='#112d38','#176a6f','#445e68'
def label(x,y,value,size=31,col=gray,bold=False):
    try:font=ImageFont.truetype('C:/Windows/Fonts/'+('segoeuib' if bold else 'segoeui')+'.ttf',size)
    except OSError:font=ImageFont.truetype('DejaVuSans'+('-Bold' if bold else '')+'.ttf',size)
    d.text((x,y),value,font=font,fill=col,anchor='lt')
def sheet(title,h):
    global im,d
    im=Image.new('RGB',(2130,h),'#f4f6f4')
    d=ImageDraw.Draw(im)
    d.rectangle((0,0,2130,169),fill=navy)
    label(64,33,'OPEN 914     /     1974 US     /     TYPE 4 ENGINE',29,'#97d8cf',True)
    label(61,80,title,58,'white',True)
    d.line((64,h-89,2064,h-89),fill='#a7b8b8',width=2)
    label(65,h-57,'Image reference CAD     /     Static assembly     /     Dimensions and operation need physical verification',30)
def plate(k,title,x,y,w,h):
    src=Image.open(work/(k+'.png')).convert('RGBA')
    src=src.crop(src.getbbox())
    src.thumbnail((w-64,h-82),Image.Resampling.LANCZOS)
    im.paste(src,(x+(w-src.width)//2,y+(h-70-src.height)//2),src)
    label(x+20,y+h-55,title,35,teal,True)

sheet('GA 2.0    /    Crankcase, heads and rotating assembly',2630)
plate('GAfull','01    Engine assembly    /    Fan end and left rocker cover',45,190,2040,1050)
plate('GAbare','02    Crankshaft, pistons and flywheel',45,1262,1000,630)
plate('GAhalf','03    Right case and main bearing webs',1080,1262,1000,630)
plate('GAhead','04    Chambers and barrel registers',45,1915,1000,595)
plate('GArocker','05    Rocker gallery and intake face',1080,1915,1000,595)
im.save(here/'review.png')
sheet('94 mm cylinder    /    Piston group',1310)
plate('GAcylinder','Ring pack, hollow pin, relieved skirt and finned cylinder',45,190,2040,1000)
im.save(here/'piston.png')

sheet('GA 2.0    /    Valves and springs',2290)
plate('GAvalves','01    Right cylinder head    /    Rocker cover removed',45,188,2040,790)
plate('GAcomponents','02    Intake valve, seat, guide, spring, retainer and split keepers',45,1003,2040,520)
plate('GAseats','03    Chamber faces    /    42 and 36 mm',45,1570,1000,575)
plate('GAkeepers','04    Recessed retainer and lock grooves',1080,1570,1000,575)
im.save(here/'valves.png')

sheet('GA 2.0    /    Camshaft to rocker arms',2890)
plate('GATrain','01    Valve drive and springs    /    Static inspection pose',45,182,2040,990)
plate('GAcam','02    Camshaft and split bearings',45,1185,1000,560)
plate('GArock','03    Paired rockers and adjusters',1080,1185,1000,560)
plate('GAtube','04    Mechanical lifter, hollow pushrod, tube and seals',45,1764,2040,490)
plate('GAbridge','05    Left bank    /    Cover removed',45,2266,2040,510)
im.save(here/'timing.png')

sheet('GA 2.0    /    Oil service components',3210)
plate('GAoil','01    Crankcase underside    /    Pump, spin-on filter and sump covers',45,180,2040,970)
plate('GApumpopen','02    Oil pump    /    Housing, gear pair, inner cover and fasteners',45,1160,2040,794)
plate('GAfilter','03    Filter and console',45,1970,680,560)
plate('GAcup','04    Strainer and drain',735,1970,680,560)
plate('GAplate','05    Temperature sender',1420,1970,665,560)
plate('GApump','06    Cam side',45,2540,680,535)
plate('GArotors','07    Pump gears',735,2540,680,535)
plate('GAcontrol','08    Pressure control',1420,2540,665,535)
im.save(here/'oil.png')

sheet('GA 2.0    /    Oil cooler    /    Bench study',2210)
plate('GAcooler','01    Corrugated fins between nine plates    /    Stepped seals withdrawn',45,186,2040,970)
plate('GAcoolface','02    Mounting face, three stud holes and formed shroud    /    Location unverified',45,1180,2040,889)
im.save(here/'cooler.png')

sheet('GA 2.0    /    Air cooling trial',3200)
plate('GAair','01    Cooling system on the crank nose    /    Firewall interference unresolved',45,185,2040,971)
plate('GAfanSplit','02    Intake casting, impeller and discharge plenum',45,1165,1310,752)
plate('GAimpeller','03    Pulley and fan',1375,1165,710,752)
plate('GAairFlaps','04    Cross shaft and cooler guide',45,1928,1000,570)
plate('GAstat','05    Bellows, support and roller',45,2503,1000,568)
plate('GAtins','06    Upper cylinder tins and intake apertures',1060,1928,1025,1143)
im.save(here/'cooling.png')

sheet('GA 2.0    /    Side-shift engine support',2780)
plate('GAcarrier','01    Carrier and trial chassis pockets    /    Shift linkage window on driver side',45,185,2040,664)
plate('GAplatePair','02    Handed support plates',45,885,940,606)
plate('GAend','03    Right outer base',45,1500,940,490)
plate('GAmount','04    Isolator stack',1000,880,520,1110)
plate('GAendOpen','05    Outer hardware',1535,880,550,1110)
plate('GAwall','06    Lower firewall    /    Two-stage tunnel pressing and harness openings',45,2005,2040,630)
im.save(here/'carrier.png')

sheet('914-4    /    Rear transmission mounts',2960)
plate('GAtransmount','01    Trunk reinforcement, hangers and rear cover    /    Looking up from behind',45,180,2040,855)
plate('GAtransfork','02    Fork slots face the engine',45,1040,1060,635)
plate('GAtranscore','03    Bonded mount from below',45,1680,1060,555)
plate('GAtransend','04    Right hanger and hardware',45,2240,1060,575)
plate('GAtranssplit','05    M12 through bolt and M8 fixings',1110,1040,980,1775)
im.save(here/'transmission.png')
