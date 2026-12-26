"""1974 GA rear services. Vehicle axes, dimensions in mm, static position."""
from front_comparison import *
from bench import save_study
from assembly import check_fit
from front_systems import run,path,length_fit
from carrier import nut,bolt

shift_group='Side shift linkage'
pump_group='Rear fuel pump'
duct_group='Heater valves and ducts'
cable_group='Heater controls'
nylon='#e1d8b9'
paint='#343a3c'
def linkage():
    def item(k,name,n,q,c,d):
        add('Link'+k,name,n,q,c,d,shift_group)
    def at(q,x=0):
        return axis_x(q,x,-18,42)
    # Spring lips straddle the measured model skin at X 1069.8 and 1081 across the existing firewall step.
    q=lathe([(10.12,1063),(12,1063),(15,1067),(15,1069.8),(12.93,1069.8),
             (12.93,1081),(16,1081),(16,1083),(13.7,1083),(13.7,1087),(10.12,1087)])
    item('Ring','Snap-in firewall guide, 20 mm rod','P274-63',at(q),nylon,-60*X)
    q=at(ring(10,8.65,345,774))
    pinx=1152
    pivot=bore(pinx,-50,42,6,64)
    screw=cyl(1110,-18,47,4,22)
    item('Tube','Forward tunnel rod, shortened rear station','P274-52',q.cut(screw),iron,-85*Z)
    hub=at(lathe([(0,1097),(7.3,1097),(8.6,1099),(8.6,1119),(11.8,1119),
                  (11.8,1132),(10,1134),(10,1152),(0,1152)]))
    hub=hub.fuse(bore(pinx,-28,42,10,20)).cut(pivot).cut(screw)
    item('Knuckle','Coupling spigot and transverse eye','P274-53',hub,turned,-62*Y)
    dowel=lathe([(0,0),(5.3,0),(6,.7),(6,44.3),(5.3,45),(0,45)])
    item('Pin','Cross pin 12 x 45','P274-56',moved(along(dowel),V(pinx,-40.5,42)),bright,93*Y)
    plates=[]
    for s,h in [(-1,'L'),(1,'R')]:
        plate=xz(-38 if s<0 else -5,[(1137,29),(1186,29),(1186,55),(1137,55)],7,7)
        plates.append(plate.cut(bore(pinx,-50,42,10,70)))
        b=lathe([(6.04,10.1),(11.7,10.1),(11.7,13),(9.98,13),(9.98,20),
                 (10.45,20),(10.45,21),(9.8,22),(6.04,22)])
        item('Bush'+h,'Flanged coupler bushing '+h,'P274-54',
             moved(spun(b,X,-90*s),V(pinx,-18,42)),nylon,s*62*Y)
    pts=[V(1184,-18,42),V(1208,-18,42),V(1322,-142,35),V(1410,-142,35),
         V(1530,-187,46),V(1700,-187,74),V(2130,-187,74)]
    tube=run(pts,48,8.35,10)
    bridge=slab(14,38,4,30,24,1180,-18)
    rear=joined(bridge,[*plates,tube])
    hole=cyl(2107,-187,50,4,20)
    item('Rod','Bent rear rod with fork through carrier','P274-58',rear.cut(hole),iron,-136*Z)
    ball=V(2107,-131,141)
    cup=cyl(2107,-131,130,12,23).cut(Part.makeSphere(9.12,ball)).cut(cyl(2107,-131,129,7.2,10))
    item('Cup','Nylon selector ball socket','P274-61',cup,nylon,75*Y)
    head=at(ring(16,10.08,2091,32))
    head=moved(head,V(0,-169,32))
    upright=xz(-196,[(2095,85),(2119,85),(2119,151),(2095,151)],5,18)
    head=joined(head,[upright,card(-199,2107,141,23,22,5,68),cyl(2107,-131,128,14,26)])
    head=head.cut(cyl(2107,-131,125,12,35)).cut(hole)
    item('Head','Side selector clamp and socket arm','P274-59',head,cast,-82*Y)
    for h,p,s in [('Front',V(1110,-18,47),1),('Rear',V(2107,-187,70),-1)]:
        plug=lathe([(0,0),(4,4),(4,14),(3.6,14.5),(0,14.5)]).cut(hexagon(4,9,7))
        item('Screw'+h,'Cone point screw '+h,'P274-60',moved(plug if s>0 else spun(plug,X,180),p),gun,s*56*Z)

def fuel_pump():
    def item(k,label,n,q,c,d):
        add('Pump'+k,label,n,q,c,d,pump_group)
    # Three-line roller cell pump. D between S and R on the delivery end.
    def local(q):
        return axis_x(q,0,456,254)
    can=local(lathe([(0,1450),(26,1450),(27.5,1452),(27.5,1528),(27,1530),
                     (26,1531),(26,1533),(24,1535),(6,1535),(6,1537),(0,1537)],.45))
    item('Can','Electric pump motor and rolled end cap','P153-13',can,'#a89776',88*X)
    body=local(lathe([(0,1428),(21,1428),(24,1430),(24,1433),(25.5,1433),
                      (25.5,1437),(24,1437),(24,1446),(26,1449),(26,1450),(0,1450)]))
    holes=[]
    for i,(h,name,r) in enumerate([('S','Suction',5),('D','Delivery',4),('R','Return',4)]):
        z=269-i*15
        q=lathe([(r-1,1406),(r-.6,1406),(r+.4,1407.5),(r+.4,1409),(r,1410),
                 (r,1422),(r+1,1423),(r+1,1428),(r-1,1428)])
        item('Port'+h,name+' nipple '+h,'P153-13',axis_x(q,0,456,z),brass,V(-65,0,38-i*38))
        holes.append(axle(1426,456,z,r-1,17))
    body=joined(body,[cyl(1439,456,273,8,14),cyl(1439,456,285,8.7,3)])
    item('Head','Pump head and bypass cap','P153-13',trim(body,holes),cast,-36*X)
    socket=slab(14,20,2,278,15,1460,456).cut(can).cut(slab(11,17,1,283,14,1460,456))
    socket=joined(socket,[box(1459,y,282,1,4,9) for y in [449,459]])
    item('Plug','Recessed two-blade feedthrough','P153-13',socket,paint,50*Z)
    shelf=shape('R10R')
    for i,x in enumerate([1478,1520],1):
        h=str(i)
        clamp=local(ring(29,27.5,x-7,14)).cut(box(x-9,453,211,18,6,20))
        foot=slab(18,34,3,290,1.8,x,464)
        clamp=joined(clamp,[foot,box(x-7,455,282,14,2,9),
                             box(x-7,451.5,211,14,1.5,16),box(x-7,459,211,14,1.5,16)])
        clamp=trim(clamp,[can,bore(x,445,217,2.75,20),cyl(x,470,287,3.3,9)])
        item('Band'+h,'Split GA pump strap '+h,'P154-32',clamp,iron,(-1 if i==1 else 1)*72*X)
        isolator=lathe([(0,283.6),(2.4,283.6),(3,284.2),(3,291.8),(9.5,291.8),(10,292.3),
                        (10,311.8),(9.5,312.8),(3,312.8),(3,325),(2.3,325.7),(0,325.7)])
        item('Buffer'+h,'Rubber hanger with M6 studs '+h,'P154-37',moved(isolator,V(x,470,0)),rubber,60*Z)
        item('Nut'+h,'Lower hanger hex nut M6 '+h,'P154-38',moved(nut(10,3,285,5),V(x,470,0)),bright,-48*Z)
        item('TopNut'+h,'Upper hanger hex nut M6 '+h,'P154-58',moved(nut(10,3,315.5,5),V(x,470,0)),bright,93*Z)
        item('Lock'+h,'Hanger spring ring B6 '+h,'P154-52',moved(ring(5.8,3.12,314,1.5).cut(box(2.5,-.35,313,5,.7,4)),V(x,470,0)),iron,80*Z)
        shelf=shelf.cut(cyl(x,470,310,3.3,10))
    add('PumpShelf','RH engine shelf with trial pump holes',rows['R10R']['row'],shelf,rows['R10R']['color'],105*Z,'Service apertures')

def heating():
    wall=unpack(zipfile.ZipFile(dest/'FrontCircuits.FCStd'),'PortRear')
    tunnel=shape('TubC03').cut(slab(30,12,3,82,11,600,20))
    def control(k,name,row,q,c,d):
        add('Heat'+k,name,row,q,c,d,cable_group)
    def duct(k,name,q,c,d):
        add('Heat'+k+h,name+' '+h,row,q,c,d,duct_group)
    base=slab(74,37,6,87.2,2,600,20).cut(slab(30,12,3,86,5,600,20))
    ears=[card(y,600,104,37,32,8,2.2) for y in [10,27.8]]
    base=joined(base,ears).cut(bore(600,7,103,4,28))
    control('Base','Heater control saddle','P278-49',base,iron,-64*Y)
    lever=xz(18,[(594,61),(606,61),(606,101),(633,128),(626,135),(594,108)],3,4)
    lever=joined(lever,[bore(600,8,103,4,24),bore(600,12,66,3,16)])
    lever=trim(lever,[axle(599,yy,66,1,6) for yy in (14,26)])
    grip=moved(spun(lathe([(0,0),(7,0),(8,3),(10,28),(9,33),(6,36),(0,36)],1.2),Y,45),V(621,20,123))
    control('Lever','Bent heater lever with pivot and pull pin','P278-49',lever.cut(grip),gun,58*Z)
    control('Grip','Red heater grip','P278-56',grip,'#b82c21',105*Z)
    for s,h,stock in [(-1,'L',260),(1,'R',290)]:
        row='P167-50' if s<0 else 'P167-51'
        # Quarter circle in plan between the discharge neck and body.
        radius=56
        y=s*(540+104-(2-pi/2)*radius-stock)
        z=156
        line=[V(1240,y,z),V(1136,y,z),V(1136,s*540,z)]
        assert abs(path(line,radius).Length-stock)<1e-5
        hose=run(line,radius,30,33)
        add('HeatDuct'+h,str(stock)+' mm heater duct '+h,'P168-61' if s<0 else 'P169-07',
            hose,'#93624a',s*86*Y,duct_group)
        # The upper wall has a flat land for the welded relief neck.
        def chamber(r,top):
            return axle(1245,y,z,r,50).cut(box(1243,y-40,top,54,80,30))
        outer=chamber(34,181).fuse(cyl(1269,y,180,21,17))
        inner=chamber(32.5,179.5).fuse(cyl(1269,y,179,19.5,22))
        shell=outer.cut(inner)
        ends=axis_x(lathe([(28,1213),(29.8,1213),(29.8,1240),(34,1245),(34,1247),
                          (28,1247)]),0,y,z)
        flange=axis_x(lathe([(30,1293),(36,1293),(36,1296),(31.5,1296),
                            (31.5,1314),(30,1314)]),0,y,z)
        # Short ferrules meet the wall below the flattened roof.
        shell=joined(shell,[ends,flange]).cut(bore(1269,y-44,z,3.15,88))
        duct('Box','Flapper housing with relief outlet',shell,paint,68*X)
        hat=lathe([(0,204),(25,204),(28,201),(28,195),(30,195),(30,202),(26,206),(0,206)])
        hat=moved(hat,V(1269,y,0))
        hat=joined(hat,[cyl(1269,y+t*20.25,197,.72,7.4) for t in [-1,1]])
        duct('Cap','Raised vent cap',hat,gun,83*Z)
        inside=y-s*42
        shaft=bore(1269,min(y+s*38,inside-s*3),156,3,83)
        vane=axle(1268.2,y,156,31.8,1.6).cut(box(1267,y-40,179,6,80,20))
        arm=card(inside-1.5,1269,134,13,57,6,3).cut(bore(1269,inside-3,112,3.25,6))
        duct('Vane','Butterfly spindle and outer lever',joined(shaft,[arm,vane]),iron,-s*77*Y)
        # Through-type cable clamp. The arm and wire both use this pin.
        tip=bore(1269,inside-8,112,3.2,16).cut(axle(1264,inside-s*5,112,1,10))
        control('Pin'+h,'Wire clamp barrel '+h,'P279-30',tip,brass,-s*91*Y)
        station=20+s*13
        wall=wall.cut(axle(1050,station,66,6,45))
        bush=lathe([(2,1064),(6,1064),(8,1067),(8,1069.8),(6,1069.8),(6,1071),
                    (8,1071),(8,1073),(5,1076),(2,1076)])
        control('Seal'+h,'Heater cable grommet '+h,'P279-29',axis_x(bush,0,station,66),rubber,65*X)
        pts=[V(600,20+s*6,66),V(762,20+s*6,66),V(890,station,66),V(1101,station,66),
             V(1190,inside-s*5,112),V(1284,inside-s*5,112)]
        wire=path(pts,33)
        q=wire.makePipeShell([Part.Wire([Part.makeCircle(.8,pts[0],X)])],True,False)
        control('Wire'+h,'Heater control wire '+h,'P279-21',q,bright,V(0,s*44,-61))
    add('HeatWall','Firewall with fuel and heater cable apertures','P297-53',wall,'#89a5b1',130*X,'Service apertures')
    add('HeatTunnel','Center tunnel with heater lever slot','P291-14',tunnel,'#546e78',-125*Z,'Service apertures')

if __name__=='__main__':
    linkage()
    fuel_pump()
    heating()
    save_study('EngineServices',.06,check_fit)
