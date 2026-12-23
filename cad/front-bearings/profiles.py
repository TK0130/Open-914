"""Extract meridian sections from the saved FreeCAD documents through a roller centerline."""
from build_parts import *
# Scaled points on straight segments in the two Timken section views.
# Check the race slopes, roller ends, rib tops, face relief and cage rails.
samples={
 'Inner':dict(x0=223.927,x1=362.073,B=14.732,
    lines={'Cone':[(247.498,646.202,334.862,663.317),(223.927,656.242,245.282,656.242),
     (362.073,673.903,332.527,673.903),(226.905,625.166,328.727,625.166)],
     'Cup':[(328.727,705.989,228.691,681.418),(240.6,725,325.75,725)],
     'Roller01':[(334.862,663.317,325.616,705.225),(239.16,683.99,247.498,646.202)],
     'Cage':[(360.927,696.486,329.094,689.463),(242.184,670.287,211.2,663.451)]}),
 'Outer':dict(x0=206.64,x1=379.36,B=14.605,
    lines={'Cone':[(346.954,639.665,235.728,624.315),(233.606,637.233,206.64,637.233),
     (379.36,653.668,344.654,653.668),(210.395,592.456,364.341,592.456)],
     'Cup':[(341.812,696.21,215.652,672.143),(230.671,725,338.057,725)],
     'Roller01':[(346.954,639.665,337.791,695.443),(227.5,674.403,235.728,624.315)],
     'Cage':[(378.228,680.523,341.24,674.447),(230.481,656.252,193.816,650.228)]})}
plane=Part.Face(Part.makePolygon([v(r,0,z) for z,r in [(-4,0),(18,0),(18,35),(-4,35),(-4,0)]]))
report={}
for k in ['Inner','Outer','Seal38','Seal40']:
    d=App.openDocument(str(here/(k+'.FCStd')))
    angle=-180/spec[k]['count'] if k in spec else 0
    points=[];profiles={}
    for obj in d.Objects:
        label=obj.Label.split(' ')[1]
        if label.startswith('Roller') and label!='Roller01':continue
        q=polar(obj.Shape,angle)
        faces=q.common(plane).Faces
        assert faces,(k,label)
        profiles[label]=[[[[round(p.z,5),round(p.x,5)] for p in w.discretize(Deflection=.003)] for w in f.Wires] for f in faces]
        if k in samples:
            s=samples[k];scale=s['B']/(s['x1']-s['x0'])
            for x0,y0,x1,y1 in s['lines'][label]:
                for f in (.2,.5,.8):
                    z=(x0+f*(x1-x0)-s['x0'])*scale
                    r=(y0+f*(y1-y0)-489.2)*scale
                    error=min(Part.Vertex(v(r,0,z)).distToShape(edge)[0] for face in faces for edge in face.Edges)
                    points.append([label,round(z,5),round(r,5),round(error,6)])
    report[k]=dict(section=profiles,drawing_samples_z_r_error_mm=points)
    print(k,len(points),max(points,key=lambda x:x[-1],default=None),flush=True)
    App.closeDocument(d.Name)
(here/'profiles.json').write_text(json.dumps(report,separators=(',',':'))+'\n')

