"""Rollover hoop sheet regions, window bed and lower sail panels. No strength inference."""
from pans import *
tx=34+781*cos(math.radians(34))+26*sin(math.radians(34))+638
wx=80+sqrt(1760**2-1228**2)+18
gw=sqrt(1280**2-243**2)/2
def crown():
    # Sweep the same folded cross-section around the 21 mm transverse crown.
    q=strip([V(tx+x,0,z) for x,z in [(9,1032.5),(0,1032.5),(0,1059.4),(174,1059.4),(174,1033),(166,1033)]],Y,1.2,4)
    r=(635**2+21**2)/42
    c=V(0,0,1059.4-r)
    angle=math.degrees(math.asin(635/r))
    q=spun(min(q.Faces,key=lambda f:f.CenterOfMass.y).revolve(c,X,angle*2),X,-angle,c)
    for k in [-1,1]:
        for y in [154,276,409,554,595]:
            z=1044-r+sqrt(r*r-y*y)
            q=q.cut(cyl(tx-3,k*y,z,2.5 if y!=595 else 7.1,12,X))
            if y in [154,409,554]:q=q.cut(cyl(tx+167,k*y,z,2.8,12,X))
    return q
def liner():
    q=strip([V(x,-634,z) for x,z in [(tx+14,1009),(tx+1,1009),(tx+1,1005.2),(tx+173,1005.2),
                           (tx+173,1009),(tx+159,1009)]],1268*Y,1.6,1.8)
    for k in [-1,1]:
        for y in [182,378,548]:
            center=tx+87
            q=q.fuse(slab(61,110,24,1006,4,center,y*k)).cut(slab(57.8,106.8,22.4,1004,4.4,center,y*k))
            q=q.cut(slab(46,95,17,1002,12,center,y*k))
        for y in [419,473]:
            q=q.cut(cyl(tx+31,k*y,1001,4.25,17))
            q=q.cut(Part.makeCone(5.2,4.25,.95,V(tx+31,k*y,1004.4),Z))
    q=q.cut(slab(56,116,19,1002,16,tx+87))
    return q
def backlight():
    q=profile([V(y,z,0) for y,z in [(-711,633.2),(711,633.2),(636,995),(633,1004.4),
                 (-633,1004.4),(-636,995)]],[5,5,5,3,3,5],1.2*Z)
    q=q.cut(slab(2*gw+26,269,38,-2,5,0,809.5))
    features=[(x,654,10,5.5,5,139,90) for x in [-476,-238,0,238,476]]
    q=spun(emboss(spun(q,X,180),[(x,-y,r,h,d,l,a) for x,y,r,h,d,l,a in features],1.2),X,180)
    for x in [-471,-235,0,235,471]:
        q=q.cut(cyl(x,980,-4,2.75,14))
    q=q.fuse(strip([V(-613,y,z) for y,z in [(641,.6),(633.8,.6),(633.8,18)]],1226*X,1.2,2.6))
    # Separate stepped aperture return with relieved corners.
    def ledge(w,z,h):return slab(2*gw+2*w,243+2*w,25+w,z,h,0,809.5)
    lip=ledge(14,1.2,1.2).cut(ledge(0,0,4))
    lip=lip.fuse(ledge(13,2.4,10).cut(ledge(11.8,2,12))).fuse(ledge(13,12.4,1.2).cut(ledge(8,12,3)))
    for k in [-1,1]:
        for x in (314,497):lip=lip.cut(cyl(k*x,683,0,1.9,4))
    return [moved(spun(s.removeSplitter(),V(1,1,1),120),wx*X) for s in (q,lip)]
def sail():
    # Outer skin, inner fan and curved lower return.
    p=arc_panel([(1139,0,0),(tx-6,419,0),(tx+176,419,0),((tx+227,167,0),(1814,0,0))],-1.2*Z)
    # Tapered leading rebate landing behind the sail trim.
    flange=profile([V(x,y,0) for x,y in [(1145,4),(tx-10,395),(tx+2,395),(1159,4)]],1.5,12*Z)
    p=p.fuse(flange)
    for h in [65,170,275,380]:
        x=1139+(tx-6-1139)*h/419+25
        p=p.cut(cyl(x,h,-3,2.4,19))
    for x in [1242,1344,1437,1541,1650]:
        p=p.cut(cyl(x,24,-3,2,13))
    inside=profile([V(x,y,12) for x,y in [(1166,8),(tx+14,407),(tx+153,407),(tx+215,158),(tx+365,8)]],4,1.6*Z)
    features=[(1319,185,15,9,7,285,-19),(1401,191,15,9,7,297,0),(1519,164,15,9,7,229,20)]
    inside=moved(emboss(moved(inside,-13.6*Z),features,1.6),13.6*Z)
    inside=inside.fuse(strip([V(1174,y,z) for y,z in [(18,12.8),(8.8,12.8),(8.8,.1)]],507*X,1.6,3.4))
    for x,y in [(1400,361),(1450,76),(1595,47)]:inside=inside.cut(cyl(x,y,5,6,24))
    def fit(a):return moved(spun(a,X,106),V(0,761,633.2))
    return fit(p),fit(inside)
def tie():
    q=strip([V(tx+96,y,z) for y,z in [(596,1003.6),(636,1003.6),(645,976)]],50*X,1.6,3.7)
    q=q.cut(cyl(tx+121,614,999,4.5,10))
    for x in [tx+105,tx+137]:q=q.cut(cyl(x,635,984,2.6,17,Y))
    return q
if __name__=='__main__':
    cap=crown();base=liner();frame,ledge=backlight();p,s=sail();joint=tie()
    out=[('U07',cap,130*Z,steel),('U08',base,50*Z,alloy),('U09',frame,O,dark),('U10',ledge,90*X,zinc)]
    for hand,k in [('R',1),('L',-1)]:
        for key,a,d,c in [('U12',p,220,steel),('U13',s,100,alloy),('U17',joint,45,zinc)]:
            out.append((key+hand,a if k>0 else a.mirror(O,Y),k*d*Y,c))
    export('Targa',out,{'opening_height_mm':243,'virtual_diagonal_mm':1280,'roof_projection_mm':638,'sail_inclination_deg':16})
