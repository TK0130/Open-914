"""1973-on side shift carrier and gearbox mounts. World dimensions in mm."""
from front_comparison import *
from bench import save_study
from assembly import check_fit

engine='Engine bar details'
gearbox='Transmission hanger details'
def carrier():
    # Preserve the filter offset, cases, pads and both pocket axes. Replace
    # only the driver's window and the short transitions to the I-section.
    q=shape('RegBar').cut(box(1330,-205,-20,90,120,130))
    x=1370
    y=-142
    z=35
    top=[(-206,48.2),(-185,50),(-161,69),(-144,73),(-126,72),(-97,43),(-88,32),(-84,32)]
    low=[(-206,13.6),(-179,7),(-149,-2),(-130,-1),(-104,3),(-84,3)]
    shell=yz(x-3.3,top+low[::-1],[0]+[7]*(len(top)-2)+[0,0]+[7]*(len(low)-2)+[0],6.6)
    for edge in [top,low]:
        shell=shell.fuse(strip([V(x-14,u,v) for u,v in edge],28*X,5,7))
    # Cast return around the core with a drafted mouth on both faces.
    collar=axis_x(lathe([(27,-16),(33,-16),(35,-13),(38,-6),(38,6),(35,13),(33,16),(27,16)],
                        [0,1,1,2,2,1,1,0]),x,y,z)
    cutter=axis_x(lathe([(0,-24),(32,-24),(32,-16),(29,-13),(28,-5),(28,5),(29,13),(32,16),(32,24),(0,24)]),x,y,z)
    gate=shell.fuse(collar).cut(cutter)
    q=gate.fuse(q.Solids).removeSplitter()
    add('SupportBar','Side-shift engine bar with flared shift rod passage','P132-19',q,'#796856',-80*Z,engine)
def isolators(s,h):
    p=V(1370,60*s,0)
    def show(k,label,q,color,off):
        add('Support'+k+h,label+' '+h,'P132-06',moved(q,p),color,off*Z,engine)
    # Two bonded end plates carry separate studs. Retain the 35 and 65
    # bearing planes. No continuous metal through the rubber.
    lower=lathe([(0,-9),(3.25,-9),(4,-8.25),(4,34),(4.25,35),(20.4,35),
                 (21.4,35.8),(21.4,37.6),(20.7,38),(0,38)])
    upper=lathe([(0,62),(20.9,62),(21.45,62.45),(21.45,64.4),(20.5,65),
                 (4,65),(4,82.3),(3.3,83),(0,83)])
    core=lathe([(0,38),(20.7,38),(21.75,38.8),(22,41),(21.55,47),(21.55,49),
                (22.35,49.45),(22.35,50.55),(21.55,51),(21.55,54),(22,59),
                (21.75,61),(20.9,62),(0,62)],[0,0,.6,1,1,.28,.22,.22,.28,1,1,.6,0,0])
    show('Lower','Lower bonded plate and long M8 stud',lower,'#9e998e',-35)
    show('Core','Waisted rubber engine cushion',core,'#313237',28)
    show('Upper','Upper bonded plate and short M8 stud',upper,'#9e998e',72)

def hanger(s,h):
    p=V(2264,197*s,150)
    def put(k,title,obj,color,offset):
        add('Support'+k+h,title+' '+h,'P185-11',moved(obj,p),color,offset*Z,gearbox)
    # 86 mm flange pitch. Photo ratios place the side arcs at about
    # 44 mm from the centreline. Preserve flat lands around the M8 holes.
    plate=profile([V(x,y,137.5) for x,y in [(-53,-13),(-37,-32),(-16,-44),
        (16,-44),(37,-32),(53,-13),(53,13),(37,32),(16,44),(-16,44),(-37,32),(-53,13)]],
        [10,30,45,45,30,10]*2,2.5*Z)
    plate=trim(plate,[cyl(x,0,134,r,10) for x,r in [(0,29),(-43,4.45),(43,4.45)]])
    cup=lathe([(27,140),(34,140),(34,137.5),(31.5,136),(31.5,128),
               (32.2,126),(31.2,123.5),(27.8,123.5),(27,125)],
              [.5,.5,.4,1.5,1,1.3,1.5,1.5,.65])
    q=plate.fuse(cup)
    for side in (-1,1):
        # Curved ribs stop short of the flat lands on both ends.
        piece=ring(41,34.8,135.25,2.35).common(
            profile([V(u,v*side,134) for u,v in [(0,0),(34,50),(-34,50)]],0,6*Z))
        piece=edge_round(piece,1.8,lambda e:e.BoundBox.ZLength>2.3)
        piece=edge_round(piece,.85,lambda e:e.BoundBox.ZMax<135.26)
        q=q.fuse(piece)
    put('Housing','Embossed transmission mount and rolled shell',q.removeSplitter(),'#44494a',57)
    core=lathe([(12.5,124),(14,124),(23,128),(25,128),(27,126),(27,139),
                (24,144),(20,152),(13.7,159),(12.5,159)],[0,.6,1,.7,0,0,2,3,.6,0])
    # Round-ended molded reliefs below the bonded crown.
    for side in [-1,1]:
        for dx in [-9,9]:
            pocket=slab(9.8,11,4.8,119,22,dx,side*19.5)
            core=core.cut(edge_round(pocket,3,lambda e:e.BoundBox.ZMin>140.99))
    put('Insert','Transmission cushion with molded reliefs',core,'#292b2f',18)
    sleeve=lathe([(6.3,121.6),(6.9,121),(12.15,121),(12.5,121.4),
                 (12.5,162.6),(12.1,163),(6.9,163),(6.3,162.4)])
    put('Sleeve','Chamfered M12 transmission spacer tube',sleeve,'#b4b8bb',95)
if __name__=='__main__':
    carrier()
    for s,h in [(-1,'L'),(1,'R')]:
        isolators(s,h)
        hanger(s,h)
    save_study('SupportDetails',.045,check_fit)
