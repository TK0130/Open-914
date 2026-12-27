"""GA HT leads and plug ends in the existing cooling tin frame."""
from ignition import *
from front_systems import path
leads='GA ignition leads'
def cables():
    report={}
    for i,(a,b) in tower.items():
        start=post+V(a,b,122 if not i else 118)
        def part(k,n,r,q,c,d):add('HT'+k+str(i),n,r,q,c,d,leads)
        def boot(w):
            return lathe([(w,-13),(w+1.3,-13),(w+1.3,-11),(w+1,-10),(w+1,1),
                   (5.6,6),(5.6,12),(6,13),(6,15),(3.55,15),(3.55,.95),(w,.95)],.27)
        label=str(i) if i else 'coil'
        part('Cap','Tower boot to '+label,'P397-09',moved(boot(8.61),start),rubber,45*Z)
        def lug():
            return lathe([(0,-13.5),(3.4,-13.5),(3.4,-12),(3.6,-11),(3.6,-9),
                      (3.45,-8),(3.45,.86),(0,.86)],[0,.17,.17,.17,.17,.17,.17,0])
        part('Pin','Cable terminal to '+label,'P397-02',moved(lug(),start),brass,29*Z)
        r=17 if i in (2,4) else 23
        if not i:
            end=can+142*Y
            part('Boot','Coil tower boot','P397-06',moved(along(boot(9.3)),end),rubber,42*Y)
            part('End','Coil cable terminal','P397-02',moved(along(lug()),end),brass,21*Y)
            points=[V(1430,118,556),V(1340,145,558),V(1308,252,510),V(1308,252,415),end+.9*Y]
        else:
            s=-1 if i<3 else 1
            x=1558-20*s+(85 if i in (1,3) else -85)
            p=V(x,204*s,301)
            size=62 if i in (1,3) else 68
            q=lathe([(5,0),(8.2,0),(9,2),(9,14),(8.3,16),(8.3,size-12),
                     (9,size-11),(9,size-7),(7,size-5),(7,size),(3.6,size),
                     (3.6,size-9),(0,size-9),(0,18),(5,18)],[.38]*12+[0,0,.38])
            part('Plug','Plug connector '+label,'P397-15' if size==62 else 'P397-19',moved(q,p),'#443534',58*s*Y)
            seal=lathe([(8.4,28),(11,28),(11,33),(17,30),(22,26),(24,26),(24,28),
                      (18,32.5),(12,36),(11,41),(8.4,41)],.51)
            part('Seal','Cooling cover water cap '+label,'P397-12',moved(seal,p+V(0,0,11 if i==4 else 9)),rubber,34*Z)
            turns={1:[(1415,103,584),(1310,43,583),(1310,-383,537),(1674,-383,537),(x,-204,524)],
                   2:[(1445,103,538),(1455,19,480),(1472,-110,478),(1471,-204,473),(x,-204,409)],
                   3:[(1445,133,533),(1530,181,584),(x,204,529)],
                   4:[(1415,133,531),(1431,213,515),(1431,213,451),(x,204,414)]}
            points=[V(*v) for v in turns[i]]+[p+(size-8.50)*Z]
        pts=[start+.9*Z]+points
        part('Cable','HT lead '+label,'P396-59',sweep(pts,3.5,r),'#292d31',Z*(76+19*i))
        report[label]=round(path(pts,r).Length,4)
    (dest/'cable-lengths.json').write_text(json.dumps(report,indent=2)+'\n')
if __name__=='__main__':
    cables()
    save_study('PlugLeads',.04,check_fit)
