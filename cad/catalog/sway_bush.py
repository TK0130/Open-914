"""Mounted section trial for the PET 502-00 alternate stabilizer support."""
import sys
from records import here
from body_tools import Part,v,Y
sys.path.insert(0,str(here.parent/'front-bearings'))
from build_parts import turn,check

def make(d):
    half=d['length']/2
    seat=d['waist']/2
    flat=d['flat']
    def arch(r,y,length,corner):
        p=lambda x,z:v(x,y,z)
        a,b,c,e=p(-r,flat),p(-r,0),p(r,0),p(r,flat)
        outline=Part.Wire([Part.makeLine(a,b),Part.Arc(b,p(0,-r),c).toShape(),
                           Part.makeLine(c,e),Part.makeLine(e,a)])
        q=Part.Face(outline).extrude(length*Y)
        return q.makeFillet(corner,[edge for edge in q.Edges if edge.BoundBox.YLength>length-.01
                                    and edge.BoundBox.ZMin>flat-.01])
    body=arch(d['radius'],-seat,2*seat,d['corner'])
    flange=arch(d['flange'],seat,half-seat,d['endCorner'])
    for y,r in [(half,.55),(seat,.17)]:
        flange=flange.makeFillet(r,[e for e in flange.Edges
                                if max(abs(pt.Point.y-y) for pt in e.Vertexes)<1.e-6])
    body=body.fuse(flange).fuse(flange.mirror(v(),Y)).removeSplitter()
    # A radiused bore entrance, then a wedge-shaped opening toward one flank.
    b=d['bore']/2
    tool=turn([(-half-1,0),(-half-1,b+.68),(-half,b+.68),(-half+.72,b),
               (half-.72,b),(half,b+.68),(half+1,b+.68),(half+1,0)],{3:.5,4:.5})
    tool.rotate(v(),v(1,0,0),-90)
    q=body.cut(tool)
    def slit(x):return .5*(d['gap']+(x-b)*(d['mouth']-d['gap'])/(d['flange']-b))
    pts=[v(x,-half-1,s*slit(x)) for x,s in [(7,-1),(20,-1),(20,1),(7,1)]]
    gap=Part.Face(Part.makePolygon(pts+[pts[0]])).extrude((2*half+2)*Y)
    return check(q.cut(gap).removeSplitter()),'Split rear stabilizer support / 16 mm mounted trial','#47535b'

def audit(q,d):
    from shaft_check import load
    def probe(x):
        line=Part.makeLine(v(x,0,-1),v(x,0,1))
        spans=line.cut(q).Edges
        assert len(spans)==1
        return round(spans[0].Length,6)
    gaps=[probe(x) for x in (9,13)]
    assert gaps[1]>gaps[0]>d['gap']
    assert q.isInside(v(-11,0,0),1.e-6,True)
    names=['Bow','Base','Bolt1','Bolt2']
    mates=load(here.parent/'ga','RearSway',['SwayBar']+['Sway'+k+h for h in 'LR' for k in names])
    result=dict(split=gaps)
    for hand in 'LR':
        outputs={}
        bow=mates['SwayBow'+hand].optimalBoundingBox(False)
        bush=q.copy()
        bush.translate(bow.Center.y*Y)
        for k in ['Bar']+names:
            t=mates['Sway'+k+('' if k=='Bar' else hand)]
            overlap=bush.common(t)
            assert overlap.isValid() and not overlap.Solids,k
            dist=bush.distToShape(t)[0]
            if k in ('Bar','Base','Bow'):assert dist<1.e-5,(k,dist)
            else:assert dist>1
            outputs[k]=round(dist,5)
        result[hand]=dict(contact=outputs,shoulder=round((d['waist']-bow.YLength)/2,5))
    return result
