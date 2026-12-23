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
# Check the space taken by G02 at real sections through the existing steel
# ledge. The middle of the bead is hollow. Sample the outer contact land.
bed=read_doc(here.parent/'review/chassis/Screen/Screen.FCStd')['U04']
def hits(q,u,y):
    s=spun(moved(q,-V(34,0,637)),Y,34)
    seg=Part.makeLine(V(u,y,-22),V(u,y,60))
    return sorted(v.Point.z for v in s.section(seg).Vertexes)
depth={}
for tag,u,y in [('cowl',33.5,0),('header',737.5,0),('pillar',360,655+7.5-69.5*(360-117.5)/560)]:
    a,b=hits(bed,u,y),hits(current['G01'],u,y)
    print(tag,a,b,flush=True)
    depth[tag]=[u,y,b[0]-a[-1]]
report['bed_to_inner_glass_mm']=rounded(depth)
for k in ('before','after'):
    a=report[k]
    print(k,a['mean_error_px'],a['lower_sweep_to_600_mm'],a['longitudinal_bow_mm'],[s['crown_mm'] for s in a['sections']])
(here/'profile.json').write_text(json.dumps(report,indent=1)+'\n')
