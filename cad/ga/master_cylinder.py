"""1974 914-4 brake hydraulics. Local x=0 at ATE mounting plane, +X to pedal."""
from assembly import check_fit
from bench import *

l1,l2,bore_d=44.,136.,17.46
feeds=(-39.,-15.)
outlets=(-118.,-51.)
switch_x=-84.
pitch=60.
iron='#53595b'
zinc='#b69a63'
black='#292d32'

def axial(q):return spun(q,Y,90)
def across(q,x):return moved(spun(q,X,90),x*X)

def casting():
    # Scale longitudinal stations from the ATE 010039 side photograph.
    # The shallow saddle on the crown is blank, unlike the two feeder seats.
    q=axial(lathe([(0,-l2),(12.4,-l2),(14,-134.4),(14,-57),
        (15,-50),(15,-10),(17,-6),(17,0),(14.25,0),(14.25,2),
        (12.25,3.2),(12.25,27),(15.6,30),(15.6,32.8),(14.35,33.5),
        (14.35,39),(15.7,39.7),(15.7,42.7),(14.4,l1),(0,l1)],
        [0,.7,1.3,3,3,1.5,1,0,0,.5,1.6,2.3,.9,.35,.3,.3,.3,.4,.3,0]))
    flange=yz(-8.6,[(0,22),(37,8),(40,0),(37,-8),(0,-22),
                    (-37,-8),(-40,0),(-37,8)],[19,8,8,8,19,8,8,8],8.6)
    flange=roll(flange,1.15,0,-8.6)
    block=slab(45.8,21.8,10.8,6,21.6,-27,0)
    block=roll(block,1.55,2,27.6)
    spine=slab(91,14,6.8,9,7,-66,0)
    spine=roll(spine,2,2,16)
    blind=lathe([(0,9),(11.3,9),(10.8,16.5),(10.3,17.3),(7.8,17.3),
                (7.2,16.45),(0,16.45)],[0,.8,.6,.32,.3,.32,0])
    # Three stepped side bosses connected by a land along the bore.
    boss=lathe([(0,6),(12.6,6),(11.7,12),(10.9,25.3),(10.2,26),(0,26)],
               [0,1.5,1.2,.6,.3,0])
    spine2=card(-17,-85,0,99,12,5.9,10)
    spine2=roll(spine2,1.9,1,-17)
    nose=across(lathe([(0,7),(12.7,7),(11.9,14),(11.4,26.4),(10.8,27),(0,27)]),switch_x)
    q=joined(q,[flange,block,spine,moved(blind,-97*X),spine2,nose,
                *[across(boss,x) for x in outlets]])
    # Open cylinder is a service housing. Do not infer piston stroke or cups.
    bore=axial(lathe([(0,-131),(7.2,-131),(bore_d/2,-129.47),(bore_d/2,38.7),
              (9.55,38.7),(9.55,40),(bore_d/2,40),(bore_d/2,42.8),(9.93,44),
              (10,46),(0,46)]))
    stud=axial(lathe([(0,-10),(5.2,-10),(5.2,-8.6),(4.43,-7.83),
              (4.43,-.52),(4.95,0),(4.95,2),(0,2)]))
    seat=lathe([(0,4),(1.72,4),(1.72,13.35),(3.35,14.4),(7.05,14.4),
                (7.05,27.1),(7.55,27.6),(7.55,30),(0,30)])
    flare=lathe([(0,5),(1.6,5),(1.6,11.8),(4.1,13.6),(4.1,15.2),
                 (5.04,15.2),(5.04,25.35),(5.69,26),(5.69,28),(0,28)])
    contact=lathe([(0,6),(2.2,6),(2.2,14),(6.05,16.1),(6.05,24.75),
                  (8.25,24.75),(8.25,26.75),(8.5,27),(8.5,29),(0,29)])
    return trim(q,[bore,across(contact,switch_x),*[across(flare,x) for x in outlets],
              *[moved(seat,x*X) for x in feeds],*[moved(stud,s*pitch/2*Y) for s in [-1,1]]])

def boot():
    # Folded dust boot with a captive lip on the rear stub and a rod wiper.
    return axial(lathe([(14.55,34),(17.9,34),(18.4,36),(18.4,43.7),
             (13,46.4),(16,49.3),(16,51.8),(10.5,54),(13.4,56.8),(13.4,59),
             (8.1,61),(8.1,63.3),(5.15,63.3),(5.15,59.7),(7.65,59.7),
             (11.85,58),(11.85,57.35),(8.1,53.55),(14.5,50.9),(14.5,50.1),
             (10.6,46.05),(16.3,43.4),(16.3,38.8),(14.55,38.8)],
             [.24,.4,.8,1.25,1.1,.95,.9,.95,.88,.97,.66,.36,.25,.23,.25,
              .22,.22,.51,.28,.25,.52,.43,.34,.28]))

def pushrod():
    # 95.2 mm overall with a spherical bearing end. M10 coarse is a trial.
    nose=Part.makeSphere(4.25,V(0,0,4.25))
    blank=lathe([(0,5),(3.25,5),(3.25,20),(3.85,21.3),(3.85,32),
                 (4.38,33.2),(4.38,58),(5,59),(5,98),(4,99),(0,99)],
                 [0,0,.54,.55,.6,.6,.45,.6,0,0,0])
    pitch=1.5
    path=Part.Wire(Part.makeHelix(pitch,34.5,4.08))
    tool=outline([V(x,0,z) for x,z in [(4.08,-.13),(5.12,-.727),
                  (5.12,.727),(4.08,.13)]],[.12,0,0,.12])
    groove=path.makePipeShell([tool],True,True)
    solid=blank.fuse(nose).removeSplitter()
    q=solid.cut(moved(groove,61.35*Z))
    print('thread removal',solid.Volume-q.Volume,flush=True)
    assert solid.Volume-q.Volume>240
    q=q.common(lathe([(0,-1),(7,-1),(7,92.2),(4,95.2),(0,95.2)]))
    return moved(axial(q),25*X)

def linkage(put):
    put('Rod','Ball-ended piston rod 95.2 mm','P283-06',pushrod(),zinc,72*X)
    nut=hexagon(17,93,3.8).common(lathe([(0,93),(8.3,93),(10,94),(10,96),(8.5,96.8),(0,96.8)]))
    nut=nut.fuse(lathe([(0,96.8),(6.86,96.8),(6.86,99.4),(6.26,100),(0,100)]))
    nut=nut.cut(cyl(0,0,92,5.05,10))
    put('Nut','M10 pushrod locknut','P283-07',axial(nut),bright,101*X)
    stop=axial(lathe([(5.2,100),(12.5,100),(12.5,101.55),(5.2,101.55)],.19))
    put('Stop','Pedal stop washer','P283-09',stop,turned,126*X)
    eye=card(-7.9,125.5,0,29.5,22,10.8,15.8)
    eye=roll(roll(eye,1.1,1,-7.9),1.1,1,7.9)
    eye=eye.fuse(axle(101.55,0,0,7.45,19)).removeSplitter()
    tap=axial(lathe([(0,100),(5.8,100),(5.8,101.55),(5.06,102.29),
               (5.06,120.5),(0,123.6)]))
    through=across(lathe([(0,-10),(5.8,-10),(5.8,-7.9),(5.15,-7.25),
               (5.15,7.25),(5.8,7.9),(5.8,10),(0,10)]),129.5)
    put('Eye','Pedal pivot eye','P283-10',trim(eye,[tap,through]),iron,155*X)

def populate():
    def put(k,label,row,q,c,d):
        add('HM'+k,label,row,q,c,d,'Brake master cylinder')
    linkage(put)
    put('Housing','ATE 17.46 mm warning-contact housing','P261-57',casting(),iron,O)
    put('Bellows','Pushrod protection bellows','P261-42',boot(),black,54*X)
    for i,x in enumerate(feeds,1):
        washer=lathe([(3.75,14.4),(7,14.4),(7,15.4),(3.75,15.4)],.11)
        plug=lathe([(3.25,15.4),(6.55,15.4),(7,16.05),(7,26.8),(6.82,27.6),
              (8.5,27.6),(8.5,30.05),(7.85,30.7),(3.85,30.7),(3.25,30.1),
              (3.25,25),(3.62,24.55),(3.62,22.35),(3.25,21.9)],.18)
        put('Seat'+str(i),'Inlet support washer '+str(i),'P261-43',moved(washer,x*X),zinc,27*Z)
        put('Plug'+str(i),'Feed grommet 6.5 / 14 / 17 mm '+str(i),'P261-44',moved(plug,x*X),black,54*Z)
    def switch(k,label,q,col,d,row='P261-63'):
        put(k,label,row,across(q,switch_x),col,-d*Y)
    body=lathe([(1.6,16.35),(5.32,16.35),(6,17.03),(6,25),(6.18,25),
           (6.18,27),(10.45,27),(10.45,28.3),(5.85,28.3),(5.85,26),(1.6,26)])
    flats=hexagon(19,28.3,6).common(lathe([(0,28.3),(9.5,28.3),(11.4,29.4),
             (11.4,33.2),(9.5,34.3),(0,34.3)])).cut(cyl(0,0,28,5.85,8))
    switch('Contact','Single-pole warning switch shell',body.fuse(flats).removeSplitter(),zinc,45)
    switch('ORing','Contact seal 12.42 x 1.78 mm',Part.makeTorus(7.10,.89,V(0,0,25.89)),black,22,'P262-02')
    switch('Pin','Warning switch plunger',lathe([(0,10.4),(1,10.4),(1.46,10.86),
           (1.46,26),(0,26)], [0,.35,.23,.14,0]),turned,33)
    ins=lathe([(0,26),(5.78,26),(5.78,34.3),(7.15,34.3),(7.15,38),
           (6.25,39),(4.4,39),(4.4,41),(0,41)], [0,.4,.05,.3,.4,.36,.25,.35,0])
    switch('Insulator','Warning contact insulator',ins,'#eee5c9',64)
    blade=profile([V(a,-.4,z) for a,z in [(-3.15,41),(3.15,41),(3.15,50.3),
              (2.3,51.15),(-2.3,51.15),(-3.15,50.3)]],.18,.8*Y)
    switch('Blade','Single spade with pierced tab',blade.cut(cyl(0,-1,47,1,2,Y)),bright,82)
    cap=lathe([(11.3,29),(12.7,29),(12.7,31),(12.5,31.4),(12.5,36.5),
              (9.2,41.8),(9.2,52.5),(5,55.6),(5,60.5),(3,60.5),(3,54.5),
              (7.7,51.8),(7.7,41.35),(11.3,35.9)],.34)
    switch('Hood','Warning contact rubber hood',cap,black,111,'P262-04')
