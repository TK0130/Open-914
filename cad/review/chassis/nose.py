"""Front luggage floor and suspension repair pieces. End stations from R09."""
from forms import *
from fit_center import read
from pans import emboss
deck=46;high=158;t=1.2
stations=json.loads((root/'cad/front-checks.json').read_text())
ax,ay,_=stations[2]['end']
bx,by,_=stations[3]['end']
def stamp(sheet,perim,r,h,dx,dy,z):
    # Draft between two rounded outlines. Offset the lower tool inward.
    cx=sum(x for x,y in perim)/len(perim)
    cy=sum(y for x,y in perim)/len(perim)
    def wire(k,level):
        return outline([V(x+(cx-x)*k*dx,y+(cy-y)*k*dy,level) for x,y in perim],r)
    outer=Part.makeLoft([wire(0,z),wire(1,z+h)],True,True)
    inner=Part.makeLoft([wire(.08,z-t-0.2),wire(1.08,z+h-t)],True,True)
    return sheet.fuse(outer).cut(inner)
def floor():
    # Paired section radii at the ledge and bulkhead. Trim to the front plan view.
    s=strip([V(x,-555,z-t/2) for x,z in [(-1230,46),(-650,46),(-545,158),(-310,158),(-232,0)]],1110*Y,t,12)
    half=[(-1211,0),(-1184,218),(-1156,388),(-1127,506),(-1109,531),(-1058,531),
          (-1046,494),(-1024,434),(-987,402),(-940,390),(-674,404),(-635,404),
          (-588,356),(-536,356),(-503,434),(-310,443),(-268,482),(-215,482)]
    rad=[140,148,170,60,30,19,30,67,83,78,76,33,30,32,26,25,19,0]
    plan=outline([V(x,y,-18) for x,y in half+[(x,-y) for x,y in half[:0:-1]]],rad+rad[:0:-1])
    s=s.common(Part.Face(plan).extrude(200*Z))
    # Side ears, central chevron and long stiffening lands.
    crown=[(-1199,0),(-1176,164),(-1157,224),(-1132,187),(-1133,-187),(-1157,-224),(-1176,-164)]
    s=stamp(s,crown,[122,22,8,11,11,8,22],10,.24,.11,deck)
    for k in [-1,1]:
        ear=[(-1144,360),(-1122,466),(-1104,510),(-1071,510),(-1055,447),(-1014,363)]
        s=stamp(s,[(x,k*y) for x,y in ear],[13,40,13,14,36,11],8,.18,.11,deck)
        s=s.cut(cyl(-1095,429*k,40,10,22)).cut(cyl(-1136,265*k,40,9,22))
        # Keep the lower arm's three holes on the flat land.
        for dx,dy in [(0,0),(0,-77),(-62,-38.5)]:
            s=s.cut(cyl(ax+dx,(ay+dy)*k,39,5.75,22))
        s=s.cut(cyl(bx,by*k,149,7,20))
    print("plan",flush=True)
    tools=[]
    well=-942
    for k in [-1,1]:
        tools+= [(-884,k*223,18,14,9,372,90),(-1035,k*289,21,13,9,96,90),
                 (-742,k*119,61,6,6,0,0)]
    tools+=[(-1105,0,14,10,7,381,0),(-732,0,9,4,4,94,90)]
    s=moved(emboss(moved(s,-deck*Z),tools,t),deck*Z)
    # Matched descending circular draw with a flat land for the bridge.
    def pocket(a,level):
        return moved(lathe([(0,3),(91+a,3),(91+a,0),(75+a,-17),(0,-17)],
                           [0,0,5,7,0]),V(well,0,level))
    bottom=pocket(.52,deck-t).common(box(-1060,-100,10,240,200,deck-t-10))
    s=s.fuse(bottom).cut(pocket(0,deck))
    # Raised ring around the well with punch reliefs leading into the ribs.
    def segments(inset):
        low=deck-t-.2 if inset else deck
        top=deck+8-t*inset
        i=99+.48*inset;j=140-.48*inset
        arc_die=lathe([(i,low),(i+10,top),(j-9,top),(j,low)],[0,4-inset,4-inset,0])
        for a in [0,45,90,135,225,270,315]:
            relief=spun(slab(78,24+2*t*inset,6,deck-3,19,121),Z,a)
            arc_die=arc_die.cut(relief)
        return moved(arc_die,V(well,0,0))
    s=s.fuse(segments(0)).cut(segments(1)).removeSplitter()
    print('well',flush=True)
    # Raised rack shelf, large service opening and a paired screw pattern.
    s=s.cut(cyl(-402,-187,148,46.5,22)).cut(cyl(-371,151,148,19,22))
    for y in (121,181):s=s.cut(cyl(-371,y,148,3.7,22))
    tools=[(-442,y,15,8,6,141,90) for y in (-286,-92,-8,69,257)]
    s=moved(emboss(moved(s,-high*Z),tools,t),high*Z)
    # Shear the sloping rear edge at the cabin split plane.
    s=s.cut(box(-232,-560,-10,5,1120,25))
    return verify(s.removeSplitter(),'front luggage pan')
def assemble():
    q=floor()
    out=[('F01',q,O,steel)]
    spare=read('Spare')
    index['F02N']={'row':'S24','reference':'PP337H underside','name':'Captive hex nut'}
    for k,s in spare.items():out.append((k,moved(spun(s,Z,90),V(-942,0,29)),Z*(145 if k=='F02' else 70),zinc if k=='F02N' else dark))
    a=read('Arm')['F08R'];cross=read('Cross')
    for hand,sign in [('R',1),('L',-1)]:
        for key,s,v,h,color in [('F08',spun(a,V(1,1,0),180),V(ax,ay-38.5,deck-t),-90,dark),
                                ('F09',spun(cross['F09L'],X,180),V(bx,by,high-t),-90,dark),
                                ('F10',spun(cross['F10L'],X,180),V(bx,by,high-t),-150,zinc)]:
            s=moved(s,v)
            out.append((key+hand,s if sign>0 else s.mirror(O,Y),h*Z,color))
    return out
if __name__=='__main__':
    export('Nose',assemble(),{'cross_span_mm':2*by,'front_pattern_mm':[77,62],'bridge_land_Z_mm':29,
           'front_outer_axis_xy_mm':[ax,ay],'cross_axis_xy_mm':[bx,by],
           'note':'XY carried over from R09. Z stack revised, original gauge endpoints do not apply.'})

