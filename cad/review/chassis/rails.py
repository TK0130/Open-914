"""Rear box and welded console pair. X aft, Y right, Z up."""
from pans import *
from fit_center import read
def rail(forward_join=None,return_web=False,wheel_web=608,lower_profile=None):
    # First section picks up the outside envelope of the revised center sill.
    join=80+math.sqrt(1760**2-1228**2)
    stations=[(join,614,731.75,1,133),(1360,614,731.75,1,133),(1382,604,721,11,146),
        (1473,510,619,101,262),(1494,500,608,111,275),(1675,500,608,111,275),(1700,500,608,116,280),
        (1720,500,608,127,291),(1900,500,608,250,414),(1920,500,608,260,424),(1940,500,608,264,428),
        (2315,500,608,264,428),(2336,500,608,258,422),(2352,500,608,244,405),
        (2432,500,608,187,304),(2456,500,608,178,297),(2660,500,608,178,297)]
    if forward_join is not None:
        # Alternative floor origin. Keep console, axle, trunk and tail
        # stations unchanged. Translate only the forward rise.
        stations=[(x+forward_join-join if i<5 else x,l,r,b,t)
                  for i,(x,l,r,b,t) in enumerate(stations)]
    if return_web:
        # Keep the sill low through the door post. The outer wall
        # turns inward before the top rises under the wheelhouse.
        stations=[(forward_join,614,714.75,.75,133.25),
                  (1140,614,714.75,.75,133.25),
                  (1160,598,695,6,133.25),
                  (1228,528,612,46,133.25),
                  (1240,520,608,55,146),
                  (1308,500,608,108,271),
                  (1320,500,608,111,275)]+stations[5:]
    if wheel_web!=608:
        # Keep the console flange and the engine carrier seat intact.
        stations=[(x,l,wheel_web if x>=1675 else r,b,t) for x,l,r,b,t in stations]
        stations.insert(7,(1610,500,608,111,275))
    if lower_profile:
        # Keep the upper skin, sill transition, width changes and rear
        # closures registered. Only the bottom of the rising box varies.
        assert forward_join and return_web and wheel_web==598
        x0,x1=lower_profile[0][0],lower_profile[-1][0]
        assert all(a[0]<b[0] for a,b in zip(lower_profile,lower_profile[1:]))
        old=stations[:]
        def interpolate(x,i):
            for a,b in zip(old,old[1:]):
                if a[0]<=x<=b[0]:return a[i]+(b[i]-a[i])*(x-a[0])/(b[0]-a[0])
            raise ValueError(x)
        assert {x for x,*_ in old if x0<x<x1}<={x for x,b in lower_profile}
        stations=[p for p in old if p[0]<x0]+[
            (x,interpolate(x,1),interpolate(x,2),b,interpolate(x,4)) for x,b in lower_profile
        ]+[p for p in old if p[0]>x1]
    def skin(inset):
        wires=[]
        for x,l,r,b,t in stations:
            wires.append(outline([V(x,a,d) for a,d in [(l+inset,b+inset),(r-inset,b+inset),
                                                       (r-inset,t-inset),(l+inset,t-inset)]],7-inset))
        return Part.makeLoft(wires,True,True)
    shape=skin(0).cut(skin(1.6)).removeSplitter()
    # Place each tool against a wall in the flat Y region without cutting the opposite wall.
    inside=[(1515 if wheel_web==608 else 1440,199,26,7.5,8,0,0),(1754,232,10,6,5,70,0),(1868,316,10,6,5,78,34),
            (1921,339,9,5,4,54,-45)]
    outside=[]
    for x,y,h in [(1528,192,96),(1712,205,98),(1743,225,96),(1795,257,101),(1823,281,95),
                  (1884,321,89),(1910,341,92),(2002,346,96),(2033,346,96)]:
        if lower_profile:
            # Retain the upper ends and leave a land above the raised lower radius.
            start={1712:191,1743:203,1795:232,1823:243,1884:268}.get(x)
            if start:
                top=y+h/2
                y,h=(top+start)/2,top-start
        outside.append((x,y,9,6,5,h,0))
    for side,plane,features in [(1,500,inside),(-1,608,outside)]:
        local=spun(moved(shape,-plane*Y),X,-90*side)
        if return_web and side==-1:
            # Press the outer web toward the box cavity at wheel height.
            # Preserve the flange plane at the outer suspension console.
            if wheel_web!=608:
                features=features[1:]
            local=spun(moved(shape,-(wheel_web-1.6)*Y),X,-90)
            local=emboss(local,features,1.6)
            shape=moved(spun(local,X,90),(wheel_web-1.6)*Y)
            continue
        local=emboss(local,[(x,side*y,r,h,d,l,side*a) for x,y,r,h,d,l,a in features],1.6)
        shape=moved(spun(local,X,90*side),plane*Y)
    # Two different aperture treatments seen on the inner web and underside.
    for x,y,z,r,d in [(1810,493,300,11,12),(1961,wheel_web-6,355,16,14),(2102,491,339,22,20),
                      (2200,wheel_web-6,347,14,18),(2537,493,235,16,19)]:
        shape=shape.cut(cyl(x,y,z,r,d,Y))
    for x,z in [(2038,264),(2179,264),(2501,178)]:
        # Form a short drawn collar, open through the bottom of the box.
        ring=lathe([(17,-5),(20,-5),(23,0),(27,0),(27,1.6),(22,1.6),(19,-3.4),(17,-3.4)],
                   [0,1.2,1.5,0,0,2,.65,0])
        shape=shape.cut(cyl(x,554,z-7,25,12)).fuse(moved(ring,V(x,554,z)))
    return shape.removeSplitter()
if __name__=='__main__':
    right=verify(rail(),'rail')
    for k,hand in [(1,'R'),(-1,'L')]:
        q=right if k>0 else right.mirror(O,Y)
        a=read('Console'+hand)
        export('Rail'+hand,[('R06'+hand,q,O,steel),('R07'+hand,a['R07'+hand],-165*k*Y,dark),
                 ('R08'+hand,a['R08'+hand],160*k*Y,zinc)],{'rail_skin_mm':1.6,
                 'pivot_station_estimate_mm':[1616,407*k,74],'ends':'Open sections, end closures unverified'})

