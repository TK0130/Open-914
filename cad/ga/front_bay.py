"""Front compartment study. Reuse the installed steering shelf and mounting datums."""
from assembly import check_fit
from bench import *
from tub_check import shape,read_set,data
from stations_fit import dx_f
from gutter import skin
from pans import emboss
from release import cable_shapes

red='#b44232'
pan_color='#bd4936'
well=-862.
t=1.2
half=data(dest.parent/'front-dimensions.json')['workshop']['body_b_headlamp_gap']/2
ax,ay,_=data(dest.parent/'front-checks.json')[2]['end']
group='Spare wheel floor'

def pan(spare=False):
    center=-761. if spare else well
    # Match the flat portion just before the rise to the steering rack.
    # No local transforms on the rack plateau, pinion aperture or suspension.
    old=shape('F01')
    aft=old.common(box(-664,-600,-50,500,1200,300))
    # The cross panel turns DOWN at X -1059. Lap its aft face. Lower
    # shear continues around the outer ears, away from the drawn centre.
    blank=strip([V(x,-540,z) for x,z in [(-1057.8,123.8),(-1057.8,70),
                (-1036,45.4),(-662,45.4)]],1080*Y,t,9)
    edge=[(-1100,445),(-1054,445),(-1032,510),(-1011,501),(-987,402),
          (-940,390),(-674,404),(-635,404),(-601,356)]
    rr=[0,12,10,10,35,78,76,33,0]
    tool=profile([V(x,y,-20) for x,y in edge+[(x,-y) for x,y in edge[::-1]]],rr+rr[::-1],200*Z)
    blank=blank.common(tool)
    # Outboard ears remain low. Taper the ends of the stand-up flange.
    for n in [-1,1]:
        blank=blank.cut(profile([V(-1100,n*y,z) for y,z in
                          [(425,142),(441,105),(444,77),(550,77),(550,146)]],
                          [0,9,5,0,0],90*X))
        for dx,dy in [(0,0),(0,-77),(-62,-38.5)]:
            blank=blank.cut(cyl(ax+dx,(ay+dy)*n,39,5.75,20))
        for x,y,r in [(-1017,438,10),(-1014,268,9)]:
            blank=blank.cut(cyl(x,n*y,38,r,20))
    s=blank.fuse(aft).removeSplitter()
    # PP337 and PP337B. Round pressings behind the annular draw,
    # two long side ribs, a short central bead and a transverse bead.
    beads=[(-1010,0,13,9,7,359,0),(-708,0,8,4,4,64,90)]
    for n in (-1,1):
        beads.extend([(-847,222*n,18,13,9,287,90),(-723,111*n,48,6,7,0,0),
                      (-966,299*n,13,9,7,38,90)])
    if spare:
        # Make room for the relocated draw and leave the tow saddle land flat.
        beads=[beads[0]]+[b for b in beads[2:] if b[1] not in (-111,111)]
        for n in (-1,1):beads.append((-916,115*n,43,6,7,0,0))
    s=moved(emboss(moved(s,-46*Z),beads,t),46*Z)
    def dish(a,z):
        radius=96 if spare else 86
        return moved(lathe([(0,3),(radius+a,3),(radius+a,0),(radius-16+a,-17),(0,-17)],
                           [0,0,5,7,0]),V(center,0,z))
    bottom=dish(.52,44.8).common(box(-1000,-100,10,360,200,34.8))
    s=s.fuse(bottom).cut(dish(0,46))
    def ring(inner):
        i=(102 if spare else 92)+.48*inner
        j=(132 if spare else 122)-.48*inner
        low=44.6 if inner else 46
        top=54-t*inner
        die=lathe([(i,low),(i+9,top),(j-9,top),(j,low)],[0,3.5-inner,3.5-inner,0])
        for a in [0,45,90,135,225,270,315]:
            die=die.cut(spun(slab(66,22+2*t*inner,5,42,16,107),Z,a))
        if spare:die=die.cut(box(91-1.2*inner,-155,38,62,310,24))
        return moved(die,center*X)
    s=s.fuse(ring(0)).cut(ring(1)).removeSplitter()
    if spare:return s
    add('BayPan','Front pan with turned nose and rack shelf','P291-04',s,pan_color,-85*Z,group)
    # Trial centre for the existing PP337H pattern. Keep bridge and nut paired.
    for k in ['F02','F02N']:
        add('Bay'+k,'Spare wheel '+('bridge' if k=='F02' else 'captive nut'),'S24',
            moved(shape(k),(well+942)*X),'#bcad79',(55 if k=='F02' else 91)*Z,group)

def upper(x):
    return skin(x,385)-20

def lamp_box():
    # Inner wall, drain shelf and outboard splash lip, with paired bend radii.
    a=strip([V(-1054,y,z) for y,z in [(388.6,386),(388.6,171.6),
            (632,171.6),(632,196)]],109*X,t,4)
    # A rising rear wall follows the wheelhouse. Keep an inspection aperture
    # and the two wiring bosses on the straight vertical part.
    back=strip([V(x,389,z) for x,z in [(-955,171.6),(-944,171.6),
               (-944,245),(-928,277),(-860,355),(-860,435)]],243*Y,t,7)
    for y,z,r in [(521,211,26),(421,213,10),(602,208,8)]:
        collar=lathe([(r,3),(r+2.5,3),(r+6,0),(r+5,-1.2),(r+2,1.8),(r,1.8)])
        back=back.fuse(moved(spun(collar,Y,90),V(-944,y,z))).cut(cyl(-955,y,z,r,19,X))
    # Two returns below the nine-port channel. The outboard part follows
    # the change of plan angle in the new cross panel.
    a=a.cut(profile([V(x,y,137) for x,y in [(-1070,506),(-1054,506),
          (-1017,655),(-1070,655)]],0,70*Z))
    front=strip([V(x,418,z) for x,z in [(-1063.4,155),(-1063.4,171.6),
                (-1047,171.6)]],15*Y,t,2.8)
    slope=81/325
    u=unit(V(slope,1,0))
    n=unit(V(1,-slope,0))
    origin=V(-1076.6,457,0)
    flange=strip([origin+x*n+z*Z+u*11 for x,z in
                 [(9.2,156),(9.2,171.6),(35,171.6)]],29*u,t,3.4)
    # Open relief above the return. The wheelhouse forms the back of
    # the lamp recess here. Retain the rails on each side and the top.
    back=back.cut(profile([V(-980,y,z) for y,z in [(413,266),(629,266),(629,358),(413,358)]],
                     10,131*X))
    a=a.multiFuse([back,front,flange])
    # Rolled front edge in the inner wall, above the two outside plugs.
    edge=strip([V(x,y,245) for x,y in [(-1048,388.6),(-1079.4,388.6),
               (-1079.4,430)]],108*Z,t,4)
    a=a.fuse(edge)
    # The upright ends below the actual flange edge. Form its jog in Y
    # along the changing lid crown rather than extruding a flat top rail.
    def section(x):
        h=upper(x)
        s=strip([V(x,y,h+z) for y,z in [(388.6,-32),(388.6,-8),
                  (385.6,-2),(385.6,9)]],X,t,3)
        return min(s.Faces,key=lambda f:f.CenterOfMass.x).OuterWire
    rim=Part.makeLoft([section(float(x)) for x in np.linspace(-1070,-861,10)],True,False,False,3)
    side=profile([V(x,388.0,z) for x,z in [(-1070,351),(-1070,upper(-1070)-14),
              (-966,upper(-966)-14),(-861,upper(-861)-14),(-861,350),
              (-930,272),(-943.7,235),(-943.7,178),(-950,178),(-950,240),
              (-1049,289),(-1049,351)]],0,t*Y)
    a=a.multiFuse([side,rim])
    # Turned hinge foot and return at the back corner.
    foot=strip([V(-913,y,z) for y,z in [(388.6,353),(388.6,360.6),
               (416,360.6)]],49*X,t,2.8)
    foot=foot.cut(cyl(-991+dx_f-7,395,357,2.8,8))
    # Shallow seating flat for the 3 mm foot of L10, at Y 389.
    a=a.fuse(foot).cut(box(-991+dx_f-22,389,361.2,44,4,3.3))
    # Outer cheek, relieved below the existing outer pivot bracket.
    cheek=profile([V(x,631.4,z) for x,z in [(-1021,185),(-1021,220),
           (-1050,243),(-1050,320),(-1014,337),(-928,337),(-915,326),
           (-879,326),(-942,252),(-942,184)]],
           [2,6,9,10,12,8,5,2,13,2],1.2*Y)
    a=a.fuse(cheek)
    # The crank bore and three adjuster slots come from the registered motor.
    lift=data(dest.parent/'lighting-dimensions.json')['study']
    x,z=lift['crank_x']+dx_f,lift['crank_z']
    a=a.cut(cyl(x,380,z,16,18,Y))
    for angle in (0,120,240):
        slot=moved(spun(slab(7,14,3.45,-5,12,42),X,90),V(x,391,z))
        a=a.cut(spun(slot,Y,angle,V(x,0,z)))
    a=a.cut(cyl(-1112+dx_f,382,218,25,16,Y))
    # Drain holes and service opening on the shelf.
    for y in [447,593]:
        a=a.cut(cyl(-1094+dx_f,y,167,5,11))
    a=a.cut(slab(51,76,23,165,13,-993,522))
    return a.removeSplitter()

def pockets():
    pocket=lamp_box()
    hood=read_set(dest/'HoodFit.FCStd')
    drains=read_set(dest/'HoodDetail.FCStd')
    for s,n in [('R',1),('L',-1)]:
        row='P297-27' if n>0 else 'P297-24'
        add('BayPocket'+s,'Headlamp housing and motor register '+s,row,
            pocket if n>0 else pocket.mirror(O,Y),red,n*107*Y,'Lamp wells')
        # Factory figure b is taken at the outer edge of the weather-strip
        # seat, not on the housing walls. Retain the old channel and mitres.
        q=hood['TroughBucket'+s].common(box(-1200,-half,300,450,2*half,220))
        add('BayRail'+s,'Headlamp weatherstrip seat '+s,row,q,red,68*Z,'Lamp wells')
        for key,code in [('Inner','30'),('Outer','33')]:
            add('BayDrain'+key+s,key+' lamp drain '+s,'P297-'+code,
                moved(drains['BucketDrain'+key+s],dx_f*X),'#929da1',-65*Z,'Lamp drains')

def brace():
    # USA/CAN 1973-on reinforcement. PET 801-05/26, 1974 lot 43444.
    # Start at the flange rear face and turn up against the lamp wall.
    level=245.
    plate=strip([V(x,134,z+level) for x,z in [(-1079.4,12),(-1079.4,0),
                (-869,0)]],253*Y,t,3.3)
    tab=strip([V(-1075,y,level+z) for y,z in [(378,0),(387.4,0),
                (387.4,9)]],206*X,t,2.7)
    plate=plate.fuse(tab)
    # Curved spare-tyre relief with a turned-down free edge.
    center=V(-799,92,level)
    plate=plate.cut(moved(cyl(0,0,-20,264,44),center))
    lip=lathe([(267,.6),(262.3,.6),(262.3,-9),(263.5,-9),(263.5,-.6),(267,-.6)],
              [0,3.2,0,0,2,0])
    lip=moved(lip,center).common(box(-1080,134,220,211,255,40))
    plate=plate.fuse(lip).removeSplitter()
    # Three varying bead lengths and aligned piercings visible above the tyre.
    ribs=[(-1062,164,7,3.5,3,5,90),(-1050,227,9,5,4,30,90),
          (-1023,307,10,6,5,83,90)]
    plate=moved(emboss(moved(plate,-(level+.6)*Z),ribs,t),(level+.6)*Z)
    for y in [164,227,307]:
        plate=plate.cut(cyl(-1062,y,240,3,19))
    return plate.removeSplitter()

def braces():
    q=brace()
    for s,n in [('R',1),('L',-1)]:
        add('BayBrace'+s,'Front cross panel reinforcement '+s,
            'P292-24' if n>0 else 'P292-20',q if n>0 else q.mirror(O,Y),
            '#cb533b',72*Z,'Front corner reinforcements')

def cable():
    # Separate LHD hypothesis around the inboard rear corner of the well.
    # The latch, spine beyond the wheelhouse, and both cable ends stay put.
    guide,wire=cable_shapes(V(-831,-310,406),lead=-280)
    add('BayTube','Front release guide around lamp well','P315-08',guide,
        '#e3dac1',-65*Y,'Lamp well cable route')
    add('BayWire','Release pull wire around lamp well','P315-07',wire,
        '#8e9697',38*Y,'Lamp well cable route')

if __name__=='__main__':
    cable()
    pockets()
    braces()
    pan()
    save_study('FrontBay',.085,check_fit)
