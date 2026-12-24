"""Three black-centre instruments. Nominal case ODs from P914."""
from core import *
def instruments():
    def item(k,label,pn,q,col,d):
        add(k,label,pn,q,col,X*d,'Instruments')
    config=[('Combi','Fuel and oil temperature','P454-06',-498,640,50),
            ('Tach','7000 rpm tachometer','P454-22',-378,660,57.5),
            ('Speed','150 mph speedometer','P455-14',-258,640,50)]
    # Independent panel with upper fixing holes, bottom fixing holes and return.
    # PET 809-00 item 11 nests inside the padded hood. The top follows
    # the hood's tangential arcs, with nominal 0.9 mm edge clearance.
    plate=binnacle(182,177.1,551,731.1,1.5).cut(box(170,-610,545,30,470,37))
    plate=plate.fuse(strip([V(x,-553,z) for x,z in [(182.75,589),(182.75,582),(165,582)]],
                      350*Y,1.5,2.4)).removeSplitter()
    holes=[panel(142,-378,563,83,61,12,73)]+[axle(170,y,z,r+2.3,20) for _,_,_,y,z,r in config]
    holes.extend(axle(176,y,z,2.2,13) for y,z in [(-547,589),(-209,589),(-444,697),(-312,697)])
    plate=trim(plate,holes)
    item('DialPlate','Flanged three-instrument panel','P358-51',plate,welt,60)
    for key,name,row,y,z,r in config:
        def part(label,suffix,q,col,d,pn=row):
            item(key+suffix,name+' '+label,pn,moved(q,V(0,y,z)),col,d)
        def turn(points,rd=0):
            return axis_x(lathe(points,rd),0,0,0)
        # Drawn case with rear connector bores and a seat for the face.
        case=turn([(0,128),(r-5,128),(r,131),(r,187),(r-1.2,187),(r-1.2,132),
                   (r-5.5,129.2),(0,129.2)],[0,3,3,0,0,1.6,1.6,0])
        bores=[(0,0,8.1 if key=='Speed' else 3.3),(-24,10,5.5),(24,10,5.5),
               (-18,-23,3.1),(18,-23,3.1)]
        case=trim(case,[axle(125,u,v,a,9) for u,v,a in bores])
        part('case','Can',case,'#939891',-55)
        gasket=turn([(r+.12,175),(r+1.3,175),(r+3,178),(r+3,181.75),(r+2.14,181.75),
                     (r+2.14,183.75),(r+4.6,183.75),(r+4.6,186.8),(r+.12,186.8)],
                    [0,.5,.5,.3,.2,.2,.45,.5,0])
        part('grooved mounting ring','Rubber',gasket,welt,94,'P454-30' if key=='Tach' else 'P454-17')
        bezel=turn([(r-1.1,187.15),(r+2.1,187.15),(r+2.1,198.5),(r-2,199.4),
                    (r-5,198.8),(r-5,197.1),(r-.4,197.1),(r-.4,188.6),(r-1.1,188.6)],
                   [0,.6,1.25,2,.45,.25,.22,.25,0])
        part('rolled bezel','Rim',bezel,'#29292b',241)
        part('clear lens','Lens',axle(194.9,0,0,r-1,2),'#b4d9e1',209)
        dial=axle(184,0,0,r-1.5,1)
        if key=='Speed':
            dial=trim(dial,[panel(182,0,a,b,6,1.2,6) for a,b in [(14,32),(-20,26)]])
        if key=='Combi':
            dial=trim(dial,[axle(182,u,0,4.5,6) for u in [-35,35]])
        part('dial','Dial',dial,face,111)
        # Model the scale as one thin printed annulus, with connected marks.
        # Every fifth division is longer. Separate top and bottom arcs on the combo.
        scale=axle(185.05,0,0,r-6,.16).cut(axle(185,0,0,r-6.42,.3))
        marks=[]
        for first,sweep,n,major in ([(55,70,8,2),(235,70,8,2)] if key=='Combi' else
                                    [(218,-258,35,5)] if key=='Tach' else [(204,-234,30,6)]):
            for j in range(n+1):
                h,w=(6,1.25) if j%major==0 else (3.2,.65)
                marks.append(spun(box(185.05,r-6.24-h,-w/2,.16,h,w),X,first+sweep*j/n))
        part('scale graduations','Scale',scale.multiFuse(marks).removeSplitter(),light,133)
        if key=='Tach':
            mark=Part.makeCylinder(r-12.5,.28,O,Z,7.3).cut(cyl(0,0,-1,r-22,3))
            part('5600 to 5800 rpm band','Redline',spun(axis_x(mark,185.33,0,0),X,94.4),amber,140)
        # Pointer and pivot are separate from the lens and printed scale.
        for index,(ang,h) in enumerate([(84,20),(-119,-20)] if key=='Combi' else [(217,0)] if key=='Tach' else [(204,0)]):
            length=r-(28 if key=='Combi' else 8)
            pointer=yz(188,[(-6,-1.8),(length,-.65),(length,.65),(-6,1.8)],.42,1.05)
            tag=str(index+1) if key=='Combi' else ''
            part('pointer '+tag,'Needle'+tag,moved(spun(pointer,X,ang),h*Z),amber,158)
            cap=roll(axle(189.1,0,h,5 if key=='Combi' else 9,3.7),1.3,0,192.8)
            part('black hub '+tag,'Hub'+tag,cap,welt,184)
