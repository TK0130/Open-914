"""GA cold-start feed, auxiliary air circuit and throttle end hardware."""
from fuel_loop import *
from core import panel,axis_x
from air_box import clock
from front_bay_check import planar
from forms import strip

controls='GA throttle linkage'
warm='GA cold start'
bypass='GA idle bypass'
aar='P123-48'
valve='P124-23'
def putpart(k,label,q,c,d,row,g):
    add('AuxGA'+k,label,row,q,c,d,g)
def start_valve():
    # Retain the pressed distributor envelope and add a local valve seat
    # and a side spigot for the warm-up bypass.
    q=near['InPlenum']
    pad=panel(1650,-12,425,59,29,11,7)
    q=joined(q,[pad,axle(1438,0,436,6.5,29),axle(1440,0,436,7,2)])
    q=trim(q,[axle(1646,-12,425,8.6,15),axle(1434,0,436,5.2,42)]+
            [axle(1647,y,425,3.25,15) for y in [-33,9]])
    putpart('Distributor','Distributor with bypass and valve seat',q,'#424748',90*Z,'P126-19',warm)
    foot=panel(1657,-12,425,57,25,10,3)
    foot=trim(foot,[axle(1656,y,425,3.2,6) for y in [-33,9]])
    valve_body=axis_x(lathe([(0,-17),(4.8,-17),(5.2,-16),(5.2,-11),(7.95,-9),
        (7.95,1),(11.6,3),(11.6,23),(10.4,26),(0,26)],.27),1657,-12,425)
    q=joined(foot,[valve_body,bore(1674,-44,425,4,24),bore(1674,-42,425,4.45,2)])
    q=q.cut(bore(1674,-45,425,2.65,33)).cut(axle(1639,-12,425,2,36)).removeSplitter()
    putpart('Valve','Cold start valve and flange',q,turned,48*X,valve,warm)
    plug=panel(1683,-12,425,19,14,3,17).cut(panel(1689,-12,425,15,10,1.8,12))
    putpart('Plug','Cold start valve connector',plug,'#405774',71*X,valve,warm)
    a=center(-1)+12*Z
    end=V(1674,-31,425)
    def feed(x):
        return [a,a+31*Z,V(x,-275,472),V(x,-92,437),V(1674,-73,425),end]
    hose('Start','17 inch cold start feed',length_fit(feed,17,431.8,1702,1815),17,97*Z,warm,431.8)

def regulator_air():
    # Section after the 914 D-Jet AAR cutaway. Side port along positive Y.
    p=V(1402,-62,487)
    def install(k,n,q,col,d):
        putpart(k,n,moved(q,p),col,d,aar,bypass)
    shoe=slab(81,24,7,0,2.4).fuse(cyl(0,0,0,27,2.4))
    cup=lathe([(0,2),(26.5,2),(26.5,45),(27.6,46),(27.6,49),
               (25.15,49),(25.15,3.6),(0,3.6)],[0,.8,.8,.5,.4,.4,.6,0])
    q=trim(joined(shoe,[cup]),[cyl(i,0,-1,3.2,6) for i in [-34,34]])
    install('Cup','Heater cup and twin mounting ears',q,gun,-45*Z)
    top=lathe([(0,46),(24.9,46),(24.9,49),(26.6,49),(26.6,50.6),
               (16.5,50.6),(16.5,74),(0,74)],[0,.5,.5,.45,.57,1.8,1,0])
    top=joined(top,[bore(0,15,61,6.5,21),bore(0,32,61,7.05,2)])
    top=trim(top,[cyl(0,0,49,9.2,30),bore(0,3,61,5.5,36),cyl(0,0,45,3.1,9)])
    install('Upper','Auxiliary air valve head',top,alloy,23*Z)
    slide=ring(8.95,7.5,50,21).cut(bore(0,5,61,5.65,9)).fuse(cyl(0,0,49.4,8.95,1.8))
    slide=slide.fuse(cyl(0,0,20,2.85,31)).removeSplitter()
    install('Slide','Slotted rotary shutter and shaft',slide,amber,41*Z)
    intake=run([V(-34,0,86),V(0,0,86),V(0,0,71.4)],9,5.4,6.5)
    install('Bend','Auxiliary air inlet elbow',intake,turned,60*Z)
    def tube(k,title,layout,n,low,high,r):
        pts=length_fit(layout,r,n,low,high)
        lengths[k]=round(path(pts,r).Length,4)
        q=run(pts,r,6,9.3)
        for a,b,rad in [(pts[0],pts[1],8.13 if k=='AirIn' else 7.13),(pts[-1],pts[-2],7.13)]:
            d=(b-a).normalize()
            q=q.cut(Part.makeCylinder(rad,19,a-d,d))
        putpart(k,title,q,rubber,70*Z,'P124-54',bypass)
    rot=App.Rotation(Z,clock)
    start=1558*X+rot.multVec(V(-63,-11,587))
    def supply(w):
        return [start,start+rot.multVec(-42*X),V(w,8,584),V(w,-62,573),V(1382,-62,573)]
    def out(w):
        return [V(1402,-41,548),V(1402,w,548),V(1402,w,436),V(1402,0,436),V(1453,0,436)]
    tube('AirIn','10 inch cleaner to auxiliary valve',lambda w:supply(1400-w),254,40,114,18)
    tube('AirOut','12 inch auxiliary valve to plenum',out,304.8,28,114,17)

def linkage():
    def item(k,n,q,c,d,row):
        putpart(k,n,q,c,d,row,controls)
    # Pivot and cable eye on the two pierced lever lands.
    stud=axis_x(lathe([(0,-1.8),(3.4,-1.8),(3.4,0),(2.3,0),(2.3,2.5),
         (4.35,2.5),(4.35,11),(3.7,11.6),(0,11.6)],[0,.15,.1,.04,.04,.1,.15,.12,0]),1613,-3,484)
    stud=spun(stud,X,39,V(1613,-3,484)).cut(bore(1620,-10,484,1.16,14))
    item('Pin','Accelerator cable trunnion',stud,amber,32*X,'P121-30')
    # Two bends carry the guide and spring eye above the RH runners.
    base=profile([V(x,y,481) for x,y in [(1551,32),(1565,32),(1565,48),(1630,48),
        (1630,113),(1611,113),(1611,65),(1551,65)]],3,2*Z)
    base=base.cut(cyl(1558,38,480,4.3,5))
    web=yz(1612.7,[(103,482),(124,482),(124,515),(113,515)],3,2)
    q=joined(base,[web,box(1612.7,111,481,17.3,2,11)])
    q=trim(q,[axle(1611,119,511,1.9,6),bore(1620,103,484,3.3,11),bore(1620,113,484,5.5,15),
             bore(1620,45,484,1.5,68)])
    item('Stand','Throttle cable support study',q,turned,41*Z,'P281-39')
    cable=bore(1620,-8,484,.94,144)
    adjust=moved(along(lathe([(1.28,105),(3,105),(3,113),(5.4,113),(5.4,122),(4.2,123),
                              (4.2,137),(1.28,137)],.2)),V(1620,0,484))
    item('Wire','Accelerator wire at lever',cable,iron,34*Y,'P281-39')
    item('Stop','Adjuster and cable stop',adjust,amber,59*Y,'P281-39')
    # Open hook centres at the two eyes. Close-wound body shown unloaded.
    # Bound the sweep approximation to eight turns per edge. A single
    # 56-turn edge can collapse into a wavy line even in a valid STEP file.
    turns=Part.Wire([moved(Part.makeHelix(1.375,11,3.95).Edges[0],11*i*Z) for i in range(7)])
    wire=Part.Wire([Part.makeCircle(.56,3.95*X,turns.Edges[0].tangentAt(0))])
    spring=turns.makePipeShell([wire],True,True)
    assert abs(spring.Volume-pi*.56**2*56*math.hypot(2*pi*3.95,1.375))<.02
    coil=moved(along(spring),V(1617.65,29.5,511))
    item('Spring','102 mm return spring winding',coil,gold,34*Z,'P121-17')
    # Separate the hook sweeps at the helix tangencies for STEP exchange.
    for h,s,y in [('F',1,17),('A',-1,119)]:
        pts=[V(1611,y,511),V(1621.6,y,511),V(1621.6,y+s*11.92,511)]
        item('Hook'+h,'Return spring hook '+h,sweep(pts,.54,2.8),gold,34*Z,'P121-17')
if __name__=='__main__':
    start_valve()
    regulator_air()
    linkage()
    print(lengths,flush=True)
    save_study('AirControls',.045,check_fit,{'AuxGASpring':.26})
    with np.load(stage/'AuxGASpring.npz') as mesh:
        x,y,z=mesh['v'].T
        r=np.hypot(x-1617.65,z-511)
        assert 3.38<r.min()<3.41 and 4.49<r.max()<4.52
    (dest/'control-lengths.json').write_text(json.dumps(lengths,indent=2)+'\n')
