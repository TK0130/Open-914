"""Early front closing sheet, front bulkhead and the PET 801-05 tow saddle."""
from pans import *
from fit_center import read
def face():
    # Use the measured body opening as an assumed overall width, plus returned edges.
    # A swept sill profile maintains the two steps across the width of the nose.
    shape=[(0,28),(0,-.6),(86,-.6),(92,-9),(239,-9),(246,-5),(283,-5),(283,12),(296,12),(296,24)]
    sec=strip([V(0,y,-z) for y,z in shape],X,1.2,3.4)
    w=min(sec.Faces,key=lambda f:f.CenterOfMass.x).OuterWire
    # X across the panel. The middle and outer mounting lands are joined by two tangential arcs.
    path=[V(x,0,z) for x,z in [(0,0),(128,0),(316,-24),(641,-105)]]
    last=path[0];es=[]
    for j,d in [(1,14),(2,13)]:
        p=path[j];u=unit(path[j-1]-p);v=unit(path[j+1]-p)
        h=u.getAngle(v)/2
        start=p+u*d;end=p+v*d
        es.extend([line(last,start),arc(start,p+unit(u+v)*d*math.tan(h)*(1/sin(h)-1),end)])
        last=end
    es.append(line(last,path[-1]))
    side=Part.Wire(es).makePipeShell([w],True,False)
    s=side.fuse(side.mirror(O,X)).removeSplitter()
    # Nine punches in the lower strip. Small and large bumper holes are separate.
    s=s.cut(cyl(0,51,-5,21.2,12))
    for k in [-1,1]:
        for x in [86,175,269,382]:
            s=s.cut(cyl(x*k,51,-115,21.2,150))
        for x,y,r in [(216,75,4.3),(310,101,8.7),(399,106,3.8),(482,63,6.4),(562,115,6.8),(561,187,6.8)]:
            s=s.cut(cyl(x*k,y,-125,r,159))
        # Small lower relief beyond the horn area, and lowered front channel on the headlamp ends.
        edge=[(494,-32),(676,-32),(676,84),(610,84),(560,7),(494,7)]
        s=s.cut(profile([V(x*k,y,-145) for x,y in edge],5,195*Z))
        s=s.cut(box(350 if k>0 else -675,280,-135,325,30,185))
    # Raised latch seat with two upper corner fixings and a single low one.
    def latch(i):
        wires=[]
        for z,r in [(8.4-i*1.6,i),(28-i*1.2,9+i)]:
            wires.append(outline([V(x,y,z) for x,y in [(-69+r,234-r),(69-r,234-r),(60-r,179+r),(0,147+r),(-60+r,179+r)]],9))
        return Part.makeLoft(wires,True,True)
    s=s.fuse(latch(0)).cut(latch(1))
    for x,y,r in [(-38,211,3),(38,211,3),(0,198,5.5),(0,174,3.3)]:
        s=s.cut(cyl(x,y,1,r,37))
    return s.removeSplitter()
def divider():
    # Broad folded ledge at the fuel tank. Four matched fields below its upper return.
    sheet=strip([V(-388,y,z) for y,z in [(0,-18),(0,.6),(373,.6),(381,-7),(381,-33),(392,-33)]],776*X,1.2,3)
    for x in [-288,-96,96,288]:
        s=drawn(177,238,158,220,1.2,13,13)
        v=drawn(176,237,157,219,0,11.8,11.8)
        sheet=sheet.fuse(moved(s,V(x,191,0))).cut(moved(v,V(x,191,0)))
    for k in [-1,1]:
        for y in [45,333]:sheet=sheet.cut(cyl(364*k,y,-4,4.6,11))
        sheet=sheet.cut(cyl(k*329,389,-39,2.4,13))
    # Rotate profile into vehicle YZ, then rake its top aft.
    return moved(spun(spun(sheet,V(1,1,1),120),Y,12.55),V(-533,0,158.3))
def saddle():
    # Catalog silhouette only. Open-bottom inverted U, with two short mounting feet.
    s=strip([V(-56,y,z) for y,z in [(-34,-24),(-34,-1.25),(34,-1.25),(34,-24)]],112*X,2.5,4.25)
    for k in [-1,1]:
        s=s.cut(profile([V(k*x,-45,z) for x,z in [(36,-27),(60,-27),(60,-7),(56,-7)]],2,90*Y))
    return s
if __name__=='__main__':
    panel=spun(spun(face(),X,90),Z,-90)
    panel=moved(panel,V(-1233,0,46.6)).common(box(-1330,-638.5,0,325,1277,395))
    export('Closing',[('F03',panel,O,steel)],{'family':'through 1974','lower_openings':9,'aperture_mm':42.4})
    export('Divider',[('F04',divider().common(box(-640,-387,100,280,774,520)),O,steel)],{'rake_deg':12.55,'source':'early 914 shell. Side fields provisional'})
    bracket=moved(saddle(),V(-1118,0,44.8))
    eye=moved(spun(read('Tow')['F12'],X,-90),V(-1118,-2.5,-52.7))
    export('TowMount',[('F11',bracket,O,dark),('F12',eye,-48*Z,steel)],
           {'position':'Saddle inferred from PET 801-05 item 21. No verification of welds.'})

