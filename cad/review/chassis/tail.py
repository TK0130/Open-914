"""R04. Swept rear cross panel and turned lamp apertures."""
from luggage import *
from fit_center import read
def panel():
    # Carry the latch and plate steps around the full arc, including both returns.
    profile2=[(-11,244),(.6,244),(.6,428),(9,432),(9,461),(-2,466),(-2,594),(-17,594),(-17,610),(-25,610)]
    s=strip([V(rad+x,0,z) for x,z in profile2],Y,1.2,3.4)
    s=roll(min(s.Faces,key=lambda f:f.CenterOfMass.y).OuterWire,1444)
    # Trapezoid below the license-plate line. Preserve a wider cap along the top.
    p=[(-744,633),(744,633),(744,597),(709,590),(697,474),(721,463),(721,430),
       (703,424),(674,248),(650,233),(-650,233),(-674,248),(-703,424),(-721,430),
       (-721,463),(-697,474),(-709,590),(-744,597)]
    s=s.common(profile([V(2600,y,z) for y,z in p],4,240*X))
    # Recess between the mounting fields, with pressed end closings.
    def land(inner):
        start=-2 if inner else .4
        end=9.6 if inner else 10.8
        q=[(start,271),(end,277),(end,298),(start,304)]
        return roll(outline([V(rad+x,0,z) for x,z in q],[0,4,4,0]),1034-2.4*inner)
    s=s.fuse(land(False)).cut(land(True))
    s=s.cut(cyl(2700,0,531,16.25,75,X))
    # The high band and its two fixing holes are offset from the keyhole.
    for k in [-1,1]:
        s=s.cut(cyl(2680,k*157,446,8.5,95,X))
        for z in (310,391):s=s.cut(cyl(2640,k*611,z,8.15,150,X))
        # Near-rectangular openings with short returns into the rear luggage space.
        def aperture(w,h,r):
            tool=slab(w,h,r,-85,170)
            return moved(spun(tool,V(1,1,1),120),V(tail,k*540,531))
        stop=prism([(tail-9-(y-377)*.082+x,y*k,454) for y,x in [(385,-13),(690,-13),(690,-.7),(385,-.7)]],154*Z)
        sleeve=aperture(249,106,5.4).common(stop)
        s=s.fuse(sleeve).cut(aperture(246.6,103.6,4.2))
        # Corner returns around the narrow lamp upright.
        for y in [410,678]:
            for z in [493,569]:
                s=s.cut(cyl(2640,k*y,z,3.1,140,X))
    return s.removeSplitter()
if __name__=='__main__':
    q=verify(panel(),'cross panel')
    out=[('R04',q,120*X,dark)]
    for key,s in read('Luggage').items():out.append((key,s,-90*X if key=='R03' else O,alloy if key=='R03' else steel))
    export('Trunk',out,{'rear_land_stations_mm':[204,377],'lamp_window_mm':[246.6,103.6],
                        'lock_bore_mm':32.5,'bumper_centers_mm':1222,'return_depth_mm':9})

