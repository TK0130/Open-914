"""Handed cooling tins. Section stations refer to the crank axis."""
from common import *

def covers(plug_tools=None,bank_x=-20):
    for s,key,row in [(1,'R','P107-06'),(-1,'L','P107-28')]:
        mid=bank_x*s
        end=mid+157
        def station(x,h):
            # Top and return of a single pressed cover, open inboard.
            # The two leading sections bridge the control shaft. The
            # plug face descends into the outboard inlet flange.
            # Widen the leading mouth around the shaft and blade. The
            # passenger side has a shorter, horizontal guide underneath.
            lip,edge=((266 if s<0 else 212),284) if x<=-163 else (180,233)
            # Bring the bend inboard of the plug cap only after the blade.
            if x==-132 and bank_x>0 and s<0:lip,edge=218,242
            path=[(87,h),(lip,h),(edge,87),(301,87),(318,75),(318,65)]
            pts=[V(x,s*y,z) for y,z in path]
            section=strip(pts,X,1.,13)
            return next(f.OuterWire for f in section.Faces if abs(f.CenterOfMass.x-x)<1e-6)
        stations=[(-189,146),(-163,146),(-81,121),(mid+96,121),(end-12,105),(end,96)]
        if s<0 and bank_x>0:stations.insert(2,(-132,146-31*25/82))
        sections=[station(x,h) for x,h in stations]
        q=Part.makeLoft(sections,True,True)
        # The paired ports, outer fasteners and central ear are exposed
        # as one scalloped aperture. Match the modeled three-stud heads.
        cutouts=[slab(151,44,13,62,100,mid,245*s),cyl(mid,259*s,62,17,100)]
        for i in (-1,1):
            cutouts.append(cyl(mid+40*i,247*s,62,26,100))
            if plug_tools is None:cutouts.append(cyl(mid+85*i,204*s,60,14,100))
        for x in (-157,mid+120):
            for y in (100,287):
                cutouts.append(cyl(x,y*s,60,3.35,110))
        if s<0:
            cutouts.extend([bore(-177,-305,124,5.3,52),cyl(-139,-128,88,5.4,80),slab(80,294,14,50,120,185,0)])
        q=trim(q,cutouts)
        # Two raised beads and recessed undersides over the inlet end.
        for y in (119,159):
            a=roll(slab(78,11,5,145.4,3.7,-124,0),3,2,149.1)
            b=roll(slab(76,9,4,130,18.1,-124,0),2,2,148.1)
            def place(a):return moved(spun(a,Y,math.degrees(math.atan2(25,82)),V(-163,0,146)),s*y*Y)
            q=q.fuse(place(a)).cut(place(b)).removeSplitter()
        # The distributor aperture also crosses the first formed bead.
        if plug_tools is not None:q=trim(q,plug_tools(s))
        put('Tin'+key,'Upper cylinder air cover '+key,row,q,vinyl,V(0,120*s,220),'GA cylinder tins')
