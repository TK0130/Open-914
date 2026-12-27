"""Plug and connector sections in the proposed inclined GA head bores."""
from plug_seats import *
from carrier import nut
from ignition import post,tower
from ga_exhaust import sweep
from forms import strip
plug='P396-56'
metal='#94989c'
ceramic='#e5e3d9'
group='GA spark plugs'
leads='GA inclined leads'

def spark(i):
    p,n=axes(i)
    def item(k,label,q,c,d,row=plug):
        add('Fire'+k+str(i),label+' '+str(i),row,align(q,p,n),c,d*n,group if row==plug else leads)
    # Flat gasket seat to thread end = 19. Nominal thread major diameter.
    q=lathe([(4.6,3.5),(6.4,3.5),(7,4.2),(7,20.7),(6.56,21.2),(6.56,23.9),
            (10,23.9),(10,26),(8.3,26.6),(8.3,35.8),(7.7,37),(6.1,37),
            (6.1,30),(5.4,29),(5.4,20),(4.6,18)])
    item('Shell','M14 x 1.25 plug shell and 20.8 hex',q.fuse(nut(20.8,8,27,7.6)).removeSplitter(),turned,22)
    washer=lathe([(7.1,22.5),(10.3,22.5),(10.3,23.9),(7.1,23.9)],.24)
    item('Washer','Crush gasket',washer,metal,10)
    section=[(1.36,2),(2.45,2),(3.6,15),(4.5,18.5),(5.35,20.2),(5.35,29.1),
             (6,30.2),(6,40),(5.5,41),(5.5,46)]
    for j in range(5):
        t=46+3.55*j
        section.extend([(6.1,t+1),(6.1,t+2.1),(5.5,t+3.55)])
    section.extend([(5.5,65),(4.45,66),(4.45,69),(1.36,69)])
    item('Insulator','Ribbed porcelain',lathe(section,.41),ceramic,42)
    item('Center','Centre electrode and core',cyl(0,0,.7,1.31,68.3),gun,30)
    tab=strip([V(x,-1.23,z) for x,z in [(5.6,3.5),(5.6,-.77),(-1.35,-.77)]],2.46*Y,1.54,2)
    item('Ground','Bent ground strap',tab,gun,-13)
    item('Terminal','Terminal stud and cap',lathe([(0,69),(2,69),(2,71.2),(3.14,71.2),(3.14,75.2),
         (2.5,75.7),(2.5,77.9),(3.14,78.5),(3.14,80.8),(2.55,81.5),(0,81.5)]),brass,64)
    size=62 if i in (1,3) else 68
    z=66
    body=lathe([(5,z),(8.2,z),(9,z+2),(9,z+6),(8.3,z+8),(8.3,z+size-12),
            (9,z+size-11),(9,z+size-7),(7,z+size-5),(7,z+size),(3.6,z+size),
            (3.6,z+size-9),(0,z+size-9),(0,z+18),(5,z+18)],[.28]*12+[0,0,.28])
    item('End','Inclined plug connector',body,'#493936',114,'P397-15' if size==62 else 'P397-19')
    # Flexible skirt seats on the flat outer lip, with an oblique collar.
    s=1 if i>2 else -1
    center=p+n*((303.5-p.z)/n.z)
    skirt=lathe([(0,3),(15,3),(18.5,0),(20.5,0),(20.5,2),(16.5,5),(14,6),(0,6)])
    q=moved(skirt,center+V(3.65 if i in (1,3) else -3.65,8.25*s,0)).fuse(Part.makeCylinder(10,16,center+1*n,n))
    q=q.cut(box(center.x-40,center.y-40,280,80,80,23.5))
    q=q.cut(Part.makeCylinder(8.42,54,center-20*n,n)).removeSplitter()
    add('FireSeal'+str(i),'Angled water cap '+str(i),'P397-12',q,rubber,88*n,leads)
    a,b=tower[i]
    start=post+V(a,b,118.9)
    end=p+(z+size-8.5)*n
    turns={1:[(1415,103,584),(1310,43,583),(1310,-393,537),(1673,-397,500)],
           2:[(1445,103,538),(1455,19,480),(1472,-110,478),(1464,-277,474),(1460,-380,439)],
           3:[(1445,133,533),(1528,214,598),(1637,393,530)],
           4:[(1415,133,531),(1431,238,515),(1426,367,469)]}
    pts=[start]+[V(*v) for v in turns[i]]+[end+n*69,end]
    r=17 if i in (2,4) else 23
    add('FireWire'+str(i),'Revised lead '+str(i),'P396-59',sweep(pts,3.5,r),'#292d31',Z*(76+19*i),leads)
    return round(path(pts,r).Length,4)

if __name__=='__main__':
    lengths={i:spark(i) for i in range(1,5)}
    save_study('SparkPlugs',.04,check_fit)
    (dest/'spark-lengths.json').write_text(json.dumps(lengths,indent=2)+'\n')
