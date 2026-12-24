"""Compare sections cut from old and new CAD and the loose pane outline."""
from shape914 import *
import MeshPart
previous=read_doc(here.parent/'review/chassis/Windshield/Windshield.FCStd')
current=read_doc(here/'Windshield.FCStd')
old=build/'glass-old'
old.mkdir(exist_ok=True)
for k,q in previous.items():
    v,f=MeshPart.meshFromShape(Shape=q,LinearDeflection=.025,AngularDeflection=.145,Relative=False).Topology
    np.savez(old/(k+'.npz'),v=np.asarray(v,dtype=float),f=np.asarray(f,dtype=np.int32))

# Replacement pane, 550 by 413. Left/right averages of the lower silhouette
# at 15-pixel intervals from column 276. Vertical range at centre 79..321.
pixels=[321,321,321.5,321,320.5,320,319.5,318.5,317.5,317,315.5,314,312.5,310,307.5,302.5,295]
def measure(q):
    local=spun(moved(q,-V(34,0,637)),Y,34)
    outer=max(sorted(local.Faces,key=lambda f:f.Area)[-2:],key=lambda f:f.CenterOfMass.z)
    # Include only the exterior boundary, without the recess at the ply break.
    edge=np.array([list(p) for e in outer.OuterWire.Edges for p in e.discretize(Number=601)])
    width=2*edge[:,1].max()
    lower=edge[edge[:,0]<100]
    lower=lower[np.argsort(lower[:,1])]
    def foot(y):
        u,n=[float(np.interp(y,lower[:,1],lower[:,i])) for i in (0,2)]
        x=34+math.cos(math.radians(34))*u-math.sin(math.radians(34))*n
        return u,n,x
    h=np.ptp(edge[:,0])
    projected=[321-242*(foot(15*i*width/498)[0]-foot(0)[0])/h for i in range(len(pixels))]
    def probe(u,y):
        return max(v.Point.z for v in outer.section(Part.makeLine(V(u,y,-20),V(u,y,70))).Vertexes)
    sections=[]
    for u in [135,360,640]:
        points=[probe(u,y) for y in range(0,576,25)]
        sections.append(dict(u=u,crown_mm=points[0]-points[-1],heights_mm=points))
    bow=probe(385,0)-.5*(probe(40,0)+probe(730,0))
    return dict(width_mm=width,center_span_mm=h,lower_edge_at_25mm=[foot(y) for y in range(0,626,25)],
                lower_sweep_to_600_mm=foot(600)[2]-foot(0)[2],longitudinal_bow_mm=bow,sections=sections,
                projected_edge_px=projected,mean_error_px=float(np.abs(np.array(projected)-pixels).mean()))
def rounded(o):
    if isinstance(o,dict):return {k:rounded(v) for k,v in o.items()}
    if isinstance(o,(list,tuple)):return [rounded(v) for v in o]
    return round(float(o),4)
report=rounded(dict(photo_px=pixels,before=measure(previous['G01']),after=measure(current['G01'])))
# Sweep 56 independent normal lines through both contact faces of G02.
# Each point is taken on the centre path of the bead footprint.
def local(q):return spun(moved(q,-V(34,0,637)),Y,34)
old_frame=read_doc(here.parent/'review/chassis/Screen/Screen.FCStd')
old_cowl=read_doc(here.parent/'review/chassis/Cowl/Cowl.FCStd')
def hits(q,u,y):
    seg=Part.makeLine(V(u,y,-22),V(u,y,60))
    return sorted(v.Point.z for v in q.section(seg).Vertexes)
bed,bead,pane=[local(current[k]) for k in ('U04','G02','G01')]
past=local(old_frame['U04'])
stations=[('cowl',33.5,0),('header',737.5,0),('pillar',360,655+7.5-69.5*(360-117.5)/560)]
for tag,q in [('prior_bed_to_inner_glass_mm',past),('bed_to_inner_glass_mm',bed)]:
    report[tag]=rounded({k:[u,y,hits(pane,u,y)[0]-hits(q,u,y)[-1]] for k,u,y in stations})
print('Depth',report['bed_to_inner_glass_mm'],flush=True)
path=screen_blank(41,730,585.5,655,4.6,0,1)
edge=min(path.Faces,key=lambda f:f.CenterOfMass.z).OuterWire
probes=[]
for e in edge.OrderedEdges:
    for t in np.linspace(*e.ParameterRange,15)[1::2]:
        p=e.valueAt(float(t));u,y=p.x,p.y
        land,seal,glass=[hits(q,u,y) for q in (bed,bead,pane)]
        assert len(seal)==2 and land and glass,(p,land,seal,glass)
        measurements=[glass[0]-land[-1],seal[0]-land[-1],glass[0]-seal[-1]]
        assert max(abs(x-y0) for x,y0 in zip(measurements,[6.2,0.,0.]))<.001,(p,measurements)
        probes.append([u,y]+measurements)
print('Verified contact at',len(probes),'sections',flush=True)
report['perimeter_u_y_depth_lower_gap_upper_gap_mm']=rounded(probes)

# Extract the CAD centre cuts for the section plate, including the hood seam.
plane=Part.makePlane(480,400,V(-250,0,500),-Y,X)
def section(q):
    return [[[round(v.x,4),round(v.z,4)] for v in e.discretize(Number=41)] for e in q.section(plane).Edges]
sections={k:section(current[k]) for k in ('U01','U02','U04','G02','G04','G01')}
sections['U03']=[[[round(v.x,4),round(v.z,4)] for v in e.discretize(Deflection=.01)]
                 for w in current['U03'].slice(Y,0) for e in w.Edges if e.BoundBox.XMin<210]
sections.update(oldU03=section(old_frame['U03']),oldU01=section(old_cowl['U01']),oldU04=section(old_frame['U04']))
def panel_height(q):
    a=Part.makeLine(V(-131,0,570),V(-131,0,680))
    return max(v.Point.z for v in q.section(a).Vertexes)
report['cowl_at_x_minus131_y0_mm']=rounded([panel_height(old_cowl['U01']),panel_height(current['U01'])])
print('Cowl',report['cowl_at_x_minus131_y0_mm'],flush=True)
assert all(sections.values())
(build/'scuttle-sections.json').write_text(json.dumps(sections))
(here/'profile.json').write_text(json.dumps(report,indent=1)+'\n')
