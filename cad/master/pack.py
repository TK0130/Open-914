"""Build compact, selectable web meshes and a separate GitHub STL from the same CAD."""
from pathlib import Path
import sys,json,struct,base64,zlib
import numpy as np
here=Path(__file__).resolve().parent
root=here.parents[1];build=root/'build';site=root/'viewer'
sys.path.insert(0,str(build/'viewer-deps'))
native='--stl' in sys.argv
if native:import bpy
else:import fast_simplification as fs
parts=json.loads((here/'parts.json').read_text())
assert len(parts)==len({r['key'] for r in parts})==1351
paths=[build/'master-mesh'/(r['key']+'.npz') for r in parts]
def geometry(i):
    with np.load(paths[i]) as a:return a['v'],a['f']
def split_creases(v,f):
    # Keep the browser's interpolated normals from crossing sharp folded edges.
    # Copy only indices/vertices for shading. All triangle positions stay fixed.
    tri=v[f].astype(float)
    n=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0])
    n/=np.maximum(np.linalg.norm(n,axis=1)[:,None],1e-15)
    faces=np.empty(f.shape,dtype=np.int64)
    vertices=[]
    groups=[[] for _ in v]
    for i,face in enumerate(f):
        direction=n[i]
        for j,k in enumerate(face):
            for normal,idx in groups[k]:
                if direction @ normal > .90:break
            else:
                idx=len(vertices)
                vertices.append(v[k])
                groups[k].append((direction,idx))
            faces[i,j]=idx
    out=np.asarray(vertices)
    assert np.array_equal(out[faces],v[f])
    return out,faces

def reduced(v,f,target):
    if len(f)<=target:return v,f
    if native:
        me=bpy.data.meshes.new("Preview")
        me.from_pydata(v.tolist(),[],f.tolist());me.update()
        obj=bpy.data.objects.new('Preview',me)
        bpy.context.scene.collection.objects.link(obj)
        mod=obj.modifiers.new('Reduction','DECIMATE');mod.ratio=target/len(f);mod.use_collapse_triangulate=True
        dep=bpy.context.evaluated_depsgraph_get()
        m=obj.evaluated_get(dep).data
        a=np.empty(len(m.vertices)*3,dtype=np.float32);m.vertices.foreach_get('co',a)
        b=np.empty(len(m.polygons)*3,dtype=np.int32);m.polygons.foreach_get('vertices',b)
        bpy.data.objects.remove(obj,do_unlink=True);bpy.data.meshes.remove(me)
        if len(b)==0:return v,f
        return a.reshape(-1,3),b.reshape(-1,3)
    a,b=fs.simplify(v,f,target_count=int(target),agg=8)
    if len(b)<4 or not np.isfinite(a).all():return v,f
    return a,b
weights=[]
for i,r in enumerate(parts):
    v,f=geometry(i)
    sz=np.ptp(v,axis=0)
    r['size']=[round(float(q),2) for q in sz]
    weights.append(min(len(f),len(f)**.45*(np.linalg.norm(sz)+30)**.46) if r['base'] else 0)
print('Read source meshes',flush=True)
dtype=np.dtype([('normal','<f4',(3,)),('vertices','<f4',(3,3)),('attr','<u2')])
def stl(v,f):
    t=np.zeros(len(f),dtype=dtype)
    xyz=v[f]
    n=np.cross(xyz[:,1]-xyz[:,0],xyz[:,2]-xyz[:,0])
    length=np.linalg.norm(n,axis=1)
    t['normal']=n/np.maximum(length[:,None],1.e-15);t['vertices']=xyz
    return t[length>1e-10]
# Allocate by detail and extent, reserving space even for individual fasteners.
active=sum(r['base'] for r in parts);assert active==1318
budget=169000-48*active
arr=[];ranges=[];total=0;web=0;blobs=[]
for i,r in enumerate(parts):
    v,f=geometry(i)
    if native and r['base']:
        q,b=reduced(v,f,48+int(weights[i]*budget/sum(weights)))
        tri=stl(q,b);assert len(tri)>0,r['key']
        ranges.append([r['key'],total,len(tri)]);total+=len(tri);arr.append(tri)
    if native:
        if i%20==0:print(i,total,flush=True)
        continue
    # Preserve the much finer, separate browser level of detail. Positions use each
    # part's own box rather than vehicle-scale quantization.
    if r['evidence']=='cad/ga/README.md':
        target=min(len(f),88000 if r['key'].startswith(('GAHead','GACase','GACrank')) else 26000)
    elif r['evidence']=='cad/drive/README.md':
        # Preserve the spline edges and bolt seats. Reduce smooth revolved surfaces.
        target=min(len(f),1100 if 'Ball' in r['key'] else 88000 if r['key']=='GearCase' else 22000)
    elif r['key'] in ('E01L','E01R'):target=90000
    elif r['evidence'] in ('cad/seams/README.md','cad/cabin/README.md','cad/controls/README.md','cad/drive/README.md'):target=len(f)
    elif r['key']=='U03':target=min(len(f),195000)
    elif r['key']=='G38':target=min(len(f),110000)
    elif r['key'].startswith('G45'):target=min(len(f),45000)
    elif r['group']=='Seats':target=min(len(f),26000)
    elif r['group'] in ('Front calipers and shields','Front suspension','Steering rack','Steering column') or r['key'].startswith(('PostRail','Sill','C07','C10','B11','B12','B01','B02','B03','B04','B09','B06','E10','E11','E12','E13','E14','G39','SeatBase','SeatHead','SeatWing','SeatBack','Sport','Rubber','E02','E08','E09','L15','G01','G02','G03','G04','G05','G06','Letter','Spring','LidHook','B05','B07','B08','B10','B13','B14','B15','B16','B17','B18','B19','B20','B21','U01','U02','U04')):target=len(f)
    elif r['scan']:target=85000
    elif r['group']=='Curved skins':target=20000
    else:target=max(1250,min(30000,int(len(f)*.54)))
    v,f=reduced(v,f,target)
    if r['evidence'] in ('cad/seams/README.md','cad/cabin/README.md','cad/controls/README.md','cad/drive/README.md','cad/ga/README.md') or r['key'].startswith(('PostRail','U03','U04','G03','G04','G05','G06','B11','C10','B13','B16','B05','B07','B10','B06','Letter')):v,f=split_creases(v,f)
    assert len(f)>0 and f.max()<len(v)
    lo=v.min(0);span=np.maximum(np.ptp(v,axis=0),1e-10)
    p=np.rint((v-lo)*65535/span).astype('<u2')
    wide=len(v)>65535
    payload=p.tobytes()+np.asarray(f,dtype='<u4' if wide else '<u2').tobytes()
    r.update(lo=lo.tolist(),span=span.tolist(),count=len(v),faces=len(f),wide=wide)
    if r['key'].startswith(('U03','G38','G45')):
        from finishing import normals
        # Store display normals before position quantization.
        r['smooth']=True
        payload+=np.rint(127*normals(v,f)).astype('i1').tobytes()
    web+=len(f)
    blobs.append(base64.b64encode(zlib.compress(payload,6)).decode())
    if i%50==0:print(i,web,total,flush=True)
print('Triangles',web,total,flush=True)
site.mkdir(exist_ok=True)
if not native:
    # Keep each offline script below the GitHub per-file size limit.
    engine={i:blobs[i] for i,r in enumerate(parts) if r['evidence']=='cad/ga/README.md'}
    for i in engine:blobs[i]=None
    (site/'engine.js').write_text('Object.assign(chunks,'+json.dumps(engine,separators=(',',':'))+');\n',encoding='utf8')
    (site/'model.js').write_text('const catalog='+json.dumps(parts,separators=(',',':'))+',chunks='+json.dumps(blobs,separators=(',',':'))+';\n',encoding='utf8')
    assert max((site/f).stat().st_size for f in ('model.js','engine.js'))<104857600
    sys.exit(0)
assert total<199990,total
target=here/'Open914-preview.stl'
with target.open('wb') as out:
    out.write(b'Open 914 | 1974 US | Service layout | simplified inspection mesh, mm'.ljust(80,b' '))
    out.write(struct.pack('<I',total))
    for tr in arr:out.write(tr.tobytes())
assert target.stat().st_size==84+50*total<10_000_000
(here/'preview-index.json').write_text(json.dumps(dict(triangles=total,stl_ranges_key_first_count=ranges),indent=1)+'\n')
print('Preview bytes',target.stat().st_size,(site/'model.js').stat().st_size)
