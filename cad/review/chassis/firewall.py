"""Cabin-to-engine-bay lower rear wall. Local X across car, Y up."""
from pans import *
def firewall(two_stage=False):
    # Scaled landmarks of PP326 / 326A in the engine-side view. Keep central cable cluster asymmetric.
    p=[(-614,0),(-614,66),(-545,66),(-528,96),(-501,105),(-491,208),(-421,229),
       (-163,229),(-154,241),(154,241),(163,229),(421,229),(491,208),(501,105),
       (528,96),(545,66),(614,66),(614,0),(433,0),(116,-48),(-116,-48),(-433,0)]
    wall=profile([V(x,y,-1.2) for x,y in p],[3,7,9,7,6,10,100,9,6,6,9,100,10,6,7,9,7,3,64,12,12,64],1.2*Z)
    # Pressed tunnel recess at bottom. The cut edge exposes the cross section of the pressing.
    boss=drawn(221,207,191,176,0,21,17)
    void=drawn(219.8,205.8,189.8,174.8,-1.2,19.8,15.8)
    if two_stage:
        # PP326A views 1 and 2 show a second, narrower step below the
        # shoulder. Register to the same perimeter and tunnel center.
        def pressing(i):
            levels=[(221,207,17,0,16),(198,187,13,11,16),
                    (184,149,11,11,-23),(164,135,8,21,-23)]
            return loft([(w-1.2*i,h-1.2*i,r-1.2*i,z-1.2*i,0,y-16)
                         for w,h,r,z,y in levels])
        boss=pressing(0)
        void=pressing(1)
    wall=wall.fuse(moved(boss,Y*16)).cut(moved(void,Y*16)).cut(box(-118,-120,-4,236,74,30))
    # Trim bottom edge at the rising transition into the sheet.
    wall=wall.cut(box(-92,-78,-3,184,38,32))
    features=[(-216,52,14,4,5,0,0)]
    for k in (-1,1):
        features.extend([(k*275,108,13,7,5,189,0),(k*347,174,38,13,18,0,0)])
    if two_stage:
        # Raised seats around the offset harness aperture and end fixing.
        features.extend([(-76,201,23,3.2,5,0,0),(-560,37,15,3,5,0,0)])
    wall=emboss(wall,features,1.2)
    for k in [-1,1]:
        cutter=cyl(k*466,160,-5,24.5,12)
        wall=wall.cut(cutter)
        # Radiused rearward and side returns stop short of the cable field.
        wall=wall.fuse(strip([V(k*x,21,z) for x,z in [(607,-.6),(613.4,-.6),(613.4,-13)]],41*Y,1.2,2))
        wall=wall.fuse(strip([V(k*173,y,z) for y,z in [(226,-.6),(229,-.6),(229,-11.5)]],230*k*X,1.2,2))
    ports=[(-560,37,6.5),(-427,215,6),(-381,215,8.5),(-275,21,5.3),(-275,78,5.3),
           (-154,187,8.5),(-76,201,15),(-66,168,5),(-75,144,6.5),
           (54,207,4.5),(59,183,4),(65,165,4.8),(75,222,5.8),(82,196,9.8),
           (102,222,5.8),(124,188,17.5)]
    for x,y,r in ports:wall=wall.cut(cyl(x,y,-15,r,51))
    return wall
if __name__=='__main__':
    export('Firewall',[('C05',firewall(),O,steel)],{'face_span_mm':1228,'side_passage_mm':49,'small_and_service_ports':16})
