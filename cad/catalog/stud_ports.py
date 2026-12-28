"""Trial the M8 heat exchanger stud on the four existing GA port models."""
from build import App,Part,here,register,save,pi,sqrt,v,Z,cyl

def check():
    data=register()
    s=data['PETN0143979']['dimensions']
    n=data['PET90007602502']['dimensions']
    outside=s['tap']['diameter']
    assert outside==n['diameter'] and s['tap']['pitch']==n['pitch']
    doc=App.openDocument(str(here.parent/'ga/PortJoints.FCStd'))
    def obj(tag):
        return doc.getObject('GATherm'+tag).Shape
    def holes(q,r):
        return [(f.Surface.Center,f.BoundBox.ZMin,f.BoundBox.ZMax) for f in q.Faces
                if isinstance(f.Surface,Part.Cylinder) and abs(f.Surface.Radius-r)<1.e-5]
    def contact(a,b):
        # OCC distances on trimmed bends can miss a narrow collision.
        # Always intersect the actual solids. Store volume only.
        c=a.common(b)
        assert c.isValid()
        return round(sum(f.Volume for f in c.Solids),8)
    results=[]
    for side in ('L','R'):
        head=obj('Head'+side)
        pipes=Part.makeCompound([obj('Pipe'+a+side) for a in 'AB'])
        for tag in ('A','B'):
            ear=obj('Ear'+tag+side)
            for center,z,stop in sorted(holes(ear,4.35),key=lambda t:abs(t[0].y)):
                x,y=center.x,center.y
                seats=[(lo,hi) for c,lo,hi in holes(head,4.15)
                       if abs(c.x-x)<.001 and abs(c.y-y)<.001 and lo<stop+5]
                assert len(seats)==1
                start,limit=seats[0]
                full=start+s['tap']['length']
                bottom=full-s['length']
                assert full<limit and bottom+s['nutEnd']['length']>z
                # A smooth full-major-diameter gauge encloses both thread
                # profiles. A positive head gap means no thread engagement.
                gauge=cyl(x,y,bottom,outside/2,s['length'])
                record=dict(ear=tag+side,axis=[round(x,5),round(y,5)],sleeve=[round(z,5),round(stop,5)],
                    tapStart=round(start,5),tip=round(bottom,5),threadTop=round(bottom+s['nutEnd']['length'],5),
                    threadRadialGap=round((8.3-s['tap']['major'])/2,6),
                    head=contact(gauge,head),flange=contact(gauge,ear),pipe=contact(gauge,pipes))
                for name,r in [('inscribed',n['flats']/2),('circumscribed',n['flats']/sqrt(3))]:
                    nut=cyl(x,y,z-n['height'],r,n['height'])
                    record[name]=contact(nut,pipes)
                # The 13 AF x 6.5 previous hardware study and the reduced
                # 12 AF x 8 replacement use the same trial end bevel here.
                # Sweep all orientations of each hex before drawing any
                # conclusion from the sharp cylindrical corner envelope.
                for name,af,h in [('oldHex',13,6.5),('reducedHex',12,8)]:
                    R=af/sqrt(3)
                    lip=af*.47
                    deep=.95*(R-lip)/(af*.61-lip)
                    sweep=cyl(x,y,z-h+deep,R,h-2*deep)
                    sweep=sweep.fuse(Part.makeCone(lip,R,deep,v(x,y,z-h),Z))
                    sweep=sweep.fuse(Part.makeCone(lip,R,deep,v(x,y,z),-Z))
                    record[name]=contact(sweep,pipes)
                    if record[name]>0:
                        # Hex aligned with either a flat or a corner and
                        # intermediate clockings at one degree intervals.
                        from math import sin,cos
                        from body_tools import prism
                        blank=prism([(x+R*cos(j*pi/3),y+R*sin(j*pi/3),z-h-1) for j in range(6)],(h+2)*Z)
                        phases=[]
                        for i in range(60):
                            q=blank.copy()
                            q.rotate(v(x,y,z),Z,i)
                            phases.append(contact(q.common(sweep),pipes))
                        peak=phases.index(max(phases))
                        assert phases[peak]<=record[name]+1.e-5
                        record[name+'Mm3ByDegree']=phases
                print(record,flush=True)
                results.append(record)
    App.closeDocument(doc.Name)
    assert len(results)==8
    save(here/'stud-ports.json',results)

if __name__=='__main__':check()
