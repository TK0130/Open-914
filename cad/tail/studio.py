import bpy as b,json,math,sys
from pathlib import Path
from mathutils import Vector
p=Path('build')

b.ops.wm.read_factory_settings(use_empty=True)
scene=b.context.scene
scene.render.engine='CYCLES'
scene.cycles.samples=7
scene.cycles.max_bounces=4
scene.cycles.use_denoising=True
scene.render.film_transparent=True
scene.view_settings.exposure=-.27
scene.view_settings.view_transform='Filmic'
scene.view_settings.look='Medium High Contrast'
scene.world=b.data.worlds.new('Studio')
scene.world.use_nodes=True
bg=scene.world.node_tree.nodes.get('Background')
bg.inputs[0].default_value=(.52,.61,.7,1)
bg.inputs[1].default_value=.48
cam=b.data.cameras.new('View');cam.type='ORTHO'
camera=b.data.objects.new('View',cam);scene.collection.objects.link(camera);scene.camera=camera
def light(loc,watts,size,sy,color):
    bulb=b.data.lights.new('Softbox','AREA');bulb.energy=watts;bulb.shape='RECTANGLE';bulb.size=size;bulb.size_y=sy;bulb.color=color
    obj=b.data.objects.new('Softbox',bulb);scene.collection.objects.link(obj);obj.location=center+Vector(loc)
    obj.rotation_euler=(-Vector(loc)).to_track_quat('-Z','Y').to_euler()
center=Vector((0,0,0))
light((-3,-3,4),360,4.5,1.7,(1,.93,.83))
light((1,3,3),380,3,2.8,(.85,.94,1))
light((3,-1,.5),140,1.8,4,(.9,.95,1))
light((-3,1,-1),135,.8,4,(.78,.91,1))
light((0,-4,-2.5),65,3,1,(1,1,1))
import numpy as np
light((1,1,-3),260,3,2,(1,.95,.88))
folder=Path('cad/tail')
hatch=set(json.loads((folder/'Hatch.json').read_text()))
bumper=set(json.loads((folder/'Bumper.json').read_text()))
tray={'B19','B20L','B20R'}
views={'Lid':((1,-.16,2.25),hatch),
       'Underside':((1,.18,-2.5),hatch-tray-{'B16L','B16R','B17L','B17R','B18L','B18R'}),
       'Tray':((1,-.28,-1.25),tray),
       'Rear':((1,-.43,.28),bumper),
       'Inside':((-1,.3,.37),bumper-{'B10'}),
       'Shell':((1,.22,.4),{'B05','B08'})}
parts=json.loads(Path("cad/master/parts.json").read_text())
for name in sys.argv[sys.argv.index('--')+1:]:
    objects=[];coords=[]
    for row in parts:
        key=row['key'];col=row['color']
        if key not in views[name][1]:continue
        if key.startswith('Letter') or key=='B05':col='#eceef0'
        if key in ('B14','B17L','B17R','B19','B10'):col='#373b3e'
        with np.load(p/'master-mesh'/(key+'.npz')) as d:vs,faces=d['v'],d['f'].tolist()
        pts=[Vector(q) for q in vs]
        coords.extend(pts)
        objects.append((key,col,pts,faces))
    lo=Vector([min(v[i] for v in coords) for i in range(3)])
    hi=Vector([max(v[i] for v in coords) for i in range(3)])
    mid=(lo+hi)*.5;scale=2.55/(hi-lo).length
    rot=Vector(views[name][0]).to_track_quat('Z','Y');camera.rotation_euler=rot.to_euler()
    coords=[rot.inverted()@((v-mid)*scale) for v in coords]
    for key,col,pts,faces in objects:
        me=b.data.meshes.new(key)
        me.from_pydata([(v-mid)*scale for v in pts],[],faces);me.update()
        ob=b.data.objects.new(key,me);scene.collection.objects.link(ob)
        for f in me.polygons:f.use_smooth=True
        me.use_auto_smooth=True;me.auto_smooth_angle=.46
        mat=b.data.materials.new('Steel');mat.use_nodes=True
        metal=mat.node_tree.nodes.get('Principled BSDF')
        metal.inputs['Base Color'].default_value=tuple((int(col[i:i+2],16)/255)**2.2*.94 for i in (1,3,5))+(1,)
        metal.inputs['Metallic'].default_value=.78 if key.startswith(('Letter','B05','Spring','LidHook')) else .06
        metal.inputs['Roughness'].default_value=.19 if key.startswith(('Letter','B05','Spring','LidHook')) else .48
        if key.startswith(('B13','B16')):metal.inputs['Clearcoat'].default_value=.55
        ob.data.materials.append(mat)
    lo=Vector([min(v[i] for v in coords) for i in range(3)])
    hi=Vector([max(v[i] for v in coords) for i in range(3)])
    camera.location=rot@((lo+hi)*.5+Vector((0,0,8)))
    scene.render.resolution_x=1920
    scene.render.resolution_y=910
    cam.ortho_scale=max(hi.x-lo.x,(hi.y-lo.y)*scene.render.resolution_x/scene.render.resolution_y)*1.06
    scene.render.filepath=str((p/('tail-'+name+'.png')).resolve())
    b.ops.render.render(write_still=True)
    for ob in list(scene.objects):
        if ob.type=='MESH':b.data.objects.remove(ob,do_unlink=True)
