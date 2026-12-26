"""GA two-litre exhaust registration from Bowlsby's bracket B and the side-shift cover."""
from ga_exhaust import *

# Annotated clearance is between the INSIDE edges, not a bolt pitch.
clear_span=19.25*25.4
stud_y=(clear_span+8)/2
flange_y=stud_y+46
boss_y=65.
boss_z=181.
face_x=2339.
sheet_t=2.
dx=face_x+sheet_t-2311
bracket_group='GA hanger and mounts'
cover_group='GA end cover'
source=data(dest/'gaexhaust.json')

def hanger():
    # Half-profile from the photo, with a tangent circular crown under the bridge.
    def at(y,z):return V(face_x,y,z)
    outline=[(0,199),(68,199),(83,194),(237,74),(251,60),(258,33),
             (258,23),(253,18),(239,18),(226,24),(72,113)]
    edges=[]
    for s in (-1,1):
        pts=[at(s*y,z) for y,z in outline]
        def line(i,j):edges.append(Part.makeLine(pts[i],pts[j]))
        def arc(i,y,z,j):edges.append(Part.Arc(pts[i],at(y*s,z),pts[j]).toShape())
        line(0,1);arc(1,76,198,2);line(2,3);arc(3,245,68,4)
        line(4,5);line(5,6);arc(6,256.54,19.46,7);line(7,8);arc(8,232,20,9);line(9,10)
    edges.append(Part.Arc(at(-72,113),at(0,132.3),at(72,113)).toShape())
    shell=Part.Face(Part.Wire(Part.sortEdges(edges)[0])).extrude(sheet_t*X)
    for s in (-1,1):
        shell=trim(shell,[axle(face_x-1,s*boss_y,boss_z,4.45,5),
                          axle(face_x-1,s*stud_y,32,4.65,5),
                          box(face_x-1,stud_y if s>0 else -269,27.35,5,269-stud_y,9.3)])
        # Tapered stamped bead. The recessed rear and raised front are separate lofts.
        def emboss(t):
            def loop(x,l,w,r):
                a=spun(rect(l,w,r,x),V(1,1,1),120)
                return moved(spun(a,X,-s*33.5),V(0,s*156,100))
            return Part.makeLoft([loop(face_x+t+.05,184,32,15),
                                  loop(face_x+t-4,176,24,11),
                                  loop(face_x+t-6,166,17,8)],True,True)
        shell=shell.fuse(emboss(0)).cut(emboss(sheet_t)).removeSplitter()
    add('HungBrace','Two-litre stamped hanger with open hooks','P161-08',shell,'#34383e',84*X,bracket_group)

def case():
    gear=unpack(zipfile.ZipFile(dest/'ConnectedDrive.FCStd'),'ForkCover')
    for s,h in [(-1,'L'),(1,'R')]:
        y=s*boss_y
        # Retain the existing two fork lands and the flange at the gear case.
        hub=axis_x(lathe([(0,-64),(13,-64),(12,-5),(11,0),(0,0)]),face_x,y,boss_z)
        # Cast webs to the central dome and the side of the housing.
        inner=yz(2315,[(s*26,161),(s*28,157),(y,179),(y,185)],1,15)
        side=xz(y-2.5,[(2277,140),(2309,151),(2336,177),(2277,177)],2,5)
        gear=joined(gear,[hub,inner,side])
        gear=gear.cut(axle(face_x-14,y,boss_z,4,17))
        def fix(key,label,row,q,col,d):
            add('Hung'+key+h,label+' '+h,row,axis_x(q,face_x,y,boss_z),col,d*X,bracket_group)
        stud=lathe([(0,-12),(3.4,-12),(4,-11.4),(4,15.4),(3.4,16),(0,16)])
        fix('Post','BM 8 x 16 cover stud','P184-24',stud,gun,42)
        fix('Ring','8.4 mm hanger washer','P161-13',ring(8,4.2,sheet_t,1.6),turned,118)
        fix('Lock','M8 hanger lock nut','P161-15',nut(13,4,3.6,6.5),brass,149)
    add('HungCover','Side-shift cover with two ribbed hanger bosses','P184-07',gear,cast,-100*X,cover_group)

def joints():
    base=zipfile.ZipFile(dest/'GAExhaust.FCStd')
    for s,h in [(-1,'L'),(1,'R')]:
        dy=s*(flange_y-334)
        def item(k,q=None,adjust=0):
            name,row,col,delta,group=source[k]
            if q is None:q=moved(unpack(base,k),V(dx+adjust,dy,0))
            add('Hung'+k,name,row,q,col,V(*delta),'Registered '+group)
        for i,(x,id) in enumerate(zip(ports(s),'AB')):
            # Preserve both head ends and the direction through the existing jacket exit.
            c=305-i*63
            target=flange_y+23-46*i
            y=242*s
            pts=[V(x,y,118),V(x,y,52)]
            if not i:pts.append(V(x+79,c*s,52))
            y0=c+35
            exit_y=y0+(357-i*46-y0)*(2210-2090)/150
            pts.extend([V(1715,c*s,52),V(1880,(c+57)*s,52),V(1960,(c+57)*s,52),
                        V(2090,s*y0,52),V(2210,s*exit_y,52),V(2304,s*target,52),V(2320+dx,s*target,52)])
            item('HXPipe'+id+h,run(pts,30,14.9,16.8))
        for prefix in ['HXRear','HXGasket','SilencerFlange']:item(prefix+h)
        for i in (1,2):
            # Keep the original can penetrations. Re-form both necks between flange and can.
            y=s*(334+(-23 if i==1 else 23))
            pts=[V(2321.5+dx,y+dy,52),V(2375,y+dy,52),V(2424,y,52),V(2491.5,y,52)]
            item('SilencerPort'+h+str(i),run(pts,29,14.9,16.8))
        for i in (1,2,3):
            for kind in ['Stud','Washer','Nut']:
                step=-sheet_t if (h+str(i)) in ('L3','R1') and kind!='Stud' else 0
                item('Joint'+kind+h+str(i),adjust=step)

if __name__=='__main__':
    hanger()
    case()
    joints()
    save_study('HungExhaust',.075,check_fit)
