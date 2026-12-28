"""Check the steering-wheel B18 washer on a copy of the archived upper column."""
from build import App,Part,here,register,save,formed_shape,Z,v

def check():
    column=App.openDocument(str(here.parent/'axle/FrontAxle.FCStd'))
    shapes={k:column.getObject(k).Shape.copy() for k in ('Handwheel','WheelNut','MainShaft','HornPad')}
    App.closeDocument(column.Name)
    # Take the axis and nut face directly from the through bore and bearing land.
    nut=shapes['WheelNut']
    bore,=[f for f in nut.Faces if isinstance(f.Surface,Part.Cylinder) and abs(f.Surface.Radius-9.1)<.0001]
    axis=bore.Surface.Axis
    bearing,=[f for f in nut.Faces if isinstance(f.Surface,Part.Plane) and
              abs(f.Surface.Axis.dot(axis))>.99999 and f.Area>300]
    datum=bearing.CenterOfMass
    stations=[(f.CenterOfMass-datum).dot(axis) for f in shapes['Handwheel'].Faces
              if isinstance(f.Surface,Part.Plane) and abs(f.Surface.Axis.dot(axis))>.99999]
    gap=-max(stations)
    assert abs(gap-2)<1e-5
    s=register()['PETN0122391']['dimensions']
    doc=App.openDocument(str(here/'FormedWashers.FCStd'))
    free=doc.getObject('PETN0122391').Shape.copy()
    App.closeDocument(doc.Name)
    free.translate(-free.optimalBoundingBox(False).Center)
    rotation=App.Rotation(Z,axis)
    data=dict(gap=round(gap,6),axis=list(axis),seat=list(datum),
              thickness=s['thickness'],bore=s['bore'],outside=s['outside'],trials={})
    for label,h in [('free',s['height']),('minimum',s['low']),('gap',round(gap,6)),('flat',s['thickness'])]:
        if label=='free':q=free.copy()
        elif label=='flat':
            q=Part.makeCylinder(s['outside']/2,h).cut(Part.makeCylinder(s['bore']/2,h))
            q.translate(-Z*h/2)
        else:
            # Shape sensitivity only, no force model or local flattening.
            q=formed_shape(dict(s,height=h))[0]
            q.translate(-Z*h/2)
        q.Placement=App.Placement(datum-axis*(gap/2),rotation).multiply(q.Placement)
        overlap={}
        for k,body in shapes.items():
            cut=body.common(q)
            assert cut.isValid()
            overlap[k]=round(sum(x.Volume for x in cut.Solids),6)
        print(label,overlap,flush=True)
        data['trials'][label]=dict(height=h,overlap=overlap)
    # Give even the completely flat control all available movement away
    # from the shaft shoulder, up to the underside of the nut.
    q.translate(axis*((gap-h)/2))
    shaft=shapes['MainShaft']
    volume=q.common(shaft).Volume
    assert volume>0 and not q.common(nut).Solids
    radial=rotation.multVec(v(1,0,0))
    lo,hi=s['bore']/2,11.
    for _ in range(30):
        mid=(lo+hi)/2
        if shaft.isInside(datum-axis*h+radial*mid,1e-7,False):lo=mid
        else:hi=mid
    data['flatAtNut']=dict(shaftDiameter=round(lo+hi,6),overlap=round(volume,6),
                           radialConflict=round((lo+hi-s['bore'])/2,6))
    print(data['flatAtNut'])
    save(here/'column-washer.json',data)

if __name__=='__main__':check()
