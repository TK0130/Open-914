"""Left-hand drive steering column, two Cardan joints, pan opening and wheel."""
from steering import *
def part(k,s,label,row,col,delta=(0,0,0)):
    save(k,s,label,row,col,delta,'Steering column')
def top(q):return orient(q,uj2,wheel_axis,Y)
def yoke():
    base=cyl(0,0,-49,14,29)
    base=base.fuse(box(-10,-11,-46,21,13,19))
    for x in (-15,9):
        arm=profile([V(x,y,z) for y,z in [(-9,-28),(9,-28),(7,1),(4,7),(-4,7),(-7,1)]],3,6*X)
        base=base.fuse(arm.fuse(cyl(x,0,0,7.8,6,X)))
    return base.cut(cyl(-18,0,0,4.15,36,X)).cut(cyl(0,0,-53,8.7,38)).cut(
        box(-.8,-17,-50,1.6,10,31)).cut(cyl(-18,-10,-36,3,36,X))
def joint(k,p,d,e,shift):
    a=unit(d.cross(e));b=unit(e.cross(a))
    cross=bar(p-15.6*a,p+15.6*a,4).fuse(bar(p-15.6*b,p+15.6*b,4)).fuse(Part.makeSphere(6.8,p))
    for suffix,s,title,c,dist in [('In',orient(yoke(),p,d,a),'Input yoke',iron,-85*d),
            ('Spider',cross,'Spider',zinc,V()),('Out',orient(yoke(),p,-e,b),'Output yoke',iron,85*e)]:
        part('Cardan'+k+suffix,s,title+' '+k.lower()+' joint','P231-18',c,list(shift+dist))
def lower():
    # The service opening follows the tilted pinion shaft. Cut only this
    # local swept volume from the historical pan, in vehicle coordinates.
    pan=read_doc(here.parent/'review/chassis/Structure/Structure.FCStd')['F01']
    q=pan.cut(inputshaft(cyl(0,0,31,39,105)))
    save('F01',q,'Front pan and steering shaft aperture','P291-04','#89a5b1',[0,0,-76],'Front structure')
    coupling=ring(12,34,48,62)
    for i in range(4):coupling=coupling.cut(spun(cyl(24,0,46,4.4,19),Z,90*i))
    part('Coupling',inputshaft(coupling),'Flexible steering disc','P230-50',rubber,[-91,0,88])
    flange=slab(68,18,8,62,6)
    for x in (-24,24):flange=flange.cut(cyl(x,0,60,4.3,10))
    L=(uj1-drive).Length
    shaft=lathe([(0,62),(12,62),(12,75),(10,79),(10,L-55),(8.5,L-51),(8.5,L-26),(0,L-26)],
                [0,.5,1,1,1,.7,.45,0])
    part('LowerShaft',inputshaft(shaft.fuse(flange)),'Lower steering shaft and flange','P230-49',steel,[0,0,77])
    part('ColumnBearing',inputshaft(ring(10.1,17.5,151,166)),'Lower shaft bearing','P230-57',zinc,[0,0,168])
    p=[(36.4,72),(36.4,91),(31.5,99),(28,102),(28,107),(32,111),(32,115),
        (24.5,120),(24.5,124),(28,127),(28,131),(19,136),(15,140),(13.5,148)]
    boot=lathe(p+[(r-1.8,z) for r,z in p[::-1]],.72)
    part('ColumnBoot',inputshaft(boot),'Steering shaft bellows','P231-03',rubber,[0,0,128])
    joint('Lower',uj1,lower_axis,mid_axis,V(0,0,85))
    L=(uj2-uj1).Length
    inter=lathe([(0,26),(8.45,26),(8.45,54),(10,58),(10,L-58),(8.45,L-54),(8.45,L-26),(0,L-26)])
    part('Intermediate',orient(inter,uj1,mid_axis),'Intermediate steering shaft','P231-07',steel,[0,0,122])
    joint('Upper',uj2,mid_axis,wheel_axis,V(0,0,166))
def column():
    # Local +Z along the upper shaft toward the driver, +X across the car.
    shaft=lathe([(0,26),(8.45,26),(8.45,54),(9.95,58),(9.95,88),(11,90),(11,199),
        (10.5,202),(10.5,249),(10,254),(10,299),(8.9,301),(8.9,319),(8,320),(0,320)])
    part('MainShaft',top(shaft),'Steering wheel shaft','P238-04',steel,[93,0,84])
    shell=lathe([(17.6,63),(23,63),(24,68),(24,169),(26,173),(26,184),(22,184),
                 (21,177),(21,85),(20,81),(17.6,81)])
    for j in [-1,1]:
        ear=slab(33,84,5,0,3)
        # Two bolt holes per tab on the column support.
        ear=moved(spun(ear,X,90),V(j*38,2,119))
        for z in [88,150]:ear=ear.cut(cyl(j*43,-4,z,4.4,11,Y))
        shell=shell.fuse(ear)
    part('ColumnTube',top(shell),'1974 column tube and four-hole bracket','P238-34',zinc,[0,0,215])
    part('ColumnRace',top(ring(10,17.5,69,79)),'Column ball bearing envelope','P238-27',steel,[0,-80,159])
    for i,z in enumerate([67,79.5],1):
        q=ring(14,17.5,z,z+1.5).cut(box(-1,13,z-1,2,7,4))
        part('ColumnClip'+str(i),top(q),'Bearing circlip '+str(i),'P238-25',dark,[0,-80,120+25*i])
    part('Guide',top(ring(10.7,15,212,249)),'Guide sleeve','P238-05','#c4bba0',[120,0,205])
    housing=lathe([(26.2,174),(39,174),(43,184),(44,235),(42,247),(15.25,247),(15.25,193),(26.2,193)],
                 [0,3,4,4,2,.5,0,0])
    boss=orient(cyl(0,0,31,18.5,30),V(0,0,209),unit(V(.9,.31,.1)))
    housing=housing.fuse(boss)
    for side in (-1,1):housing=housing.cut(box(36 if side>0 else -64,-9,219,28,18,15))
    part('SwitchShell',top(housing),'Combination switch and lock shell','P428-02',dark,[178,0,132])
    for side,k,row in [(-1,'SignalLever','P428-08'),(1,'WiperLever','P428-09')]:
        p=[V(side*x,y,z) for x,y,z in [(37,0,226),(72,0,226),(98,-5,251),(121,-5,251)]]
        rod=bar(p[0],p[1],4)
        for a,b in zip(p[1:],p[2:]):rod=rod.fuse(Part.makeSphere(4,a)).fuse(bar(a,b,4))
        rod=rod.fuse(slab(43,15,6,246,10,side*132,-5))
        part(k,top(rod),'Turn signal lever' if side<0 else 'Wiper lever',row,rubber,[156,side*94,136])
def handwheel():
    # Four shallowly dished spokes and the separate contoured horn pad.
    rim=Part.makeTorus(177.5,12.5,V(0,0,339),Z)
    q=lathe([(10.25,253),(33,253),(35,257),(38,277),(54,287),(54,299),(12,299),(10.25,297)],
            [0,2,1,4,2,2,0,0])
    for i in (-1,1):
        for j in (-1,1):
            sections=[]
            for x,y,z,w,t in [(34,15,290,32,12),(66,22,296,27,11),(130,42,320,21,10),(170,56,339,24,15)]:
                sections.append(outline([V(i*x,j*y+a*w/2,z+b*t/2) for a,b in [(-1,-1),(1,-1),(1,1),(-1,1)]],4))
            q=q.fuse(Part.makeLoft(sections,True,True))
    part('Handwheel',top(q.fuse(rim)),'Four-spoke hard-rubber steering wheel','P238-09',rubber,[237,0,184])
    part('WheelNut',top(nut(9.1,27,301,316)),'Steering wheel nut M18','P238-18',zinc,[278,0,200])
    half=[(0,-37),(121,-62),(133,-43),(39,-8),(39,8),(133,43),(121,62),(0,37)]
    shape=half+[(-x,y) for x,y in half[-2:0:-1]]
    pad=profile([V(x,y,343) for x,y in shape],7,17*Z)
    pad=edge_round(pad,4,lambda e:e.BoundBox.ZMin>359.99 or e.BoundBox.ZMax<343.01)
    pad=pad.fuse(ring(21,34,299,345))
    for j in (-1,1):
        rail=profile([V(j*x,y,345) for x,y in [(114,48),(119,0),(114,-48),(125,-48),(131,0),(125,48)]],3,13*Z)
        pad=pad.fuse(rail)
    part('HornPad',top(pad),'Butterfly horn pad','P238-23',dark,[357,0,249])
if __name__=='__main__':
    lower()
    column();handwheel();finish('column')
