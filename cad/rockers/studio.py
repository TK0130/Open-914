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
folder=Path('cad/rockers')
left={k for k in json.loads((folder/'parts.json').read_text()) if k.endswith('L')}
left.update(('C06L','C08L','C09L'))
views={'Cover':((-.33,-1,-.54),{'B11L'}),
       'Back':((-.18,-1,-1.1),{'B11R'}),
       'Explode':((-.34,-1,.62),left),
       'Receiver':((-1.55,-1,.56),{'C08L','C09L','B12L'}),
       'End':((-.73,-1,.42),{'SillClip1L','SillTapping1L','SillSmallFlat1L','SillSpacer1L'}),
       'Bolt':((-.65,-1,-.58),{'SillLower1L','SillLargeFlat1L','SillTooth1L'}),
       'Rivet':((-.58,-1,-.30),{'SillDrive1L','SillRivet1L'})}
parts=json.loads(Path("cad/master/parts.json").read_text())
for name in sys.argv[sys.argv.index('--')+1:]:
    objects=[];coords=[]
    for row in parts:
        key=row['key'];col=row['color']
        if key not in views[name][1]:continue
        if key.startswith('B11'):col='#484c50'
        if name=='Back':col='#737e83'
        with np.load(p/'master-mesh'/(key+'.npz')) as d:vs,faces=d['v'],d['f'].tolist()
        delta=Vector((0,0,0))
        if name=='Explode':
            delta=Vector((0,{'C06L':160,'C07L':0,'C09L':-35,'C08L':-98,'C10L':0,'B12L':-429}.get(key,-295),110 if key=='C10L' else row['offset'][2]*1.13))
        if name=='Receiver':delta=Vector((0,{'C09L':0,'C08L':-51,'B12L':-126}[key],0))
        if name in ('Rivet','Bolt','End'):delta.z=row['offset'][2]*{'End':.38,'Rivet':.51,'Bolt':.46}[name]
        pts=[Vector(q)+delta for q in vs]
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
        metal.inputs['Metallic'].default_value=.78 if key.startswith(('SillTooth','SillLower','SillLarge','SillSmall','SillTapping','SillClip','C08')) else .06
        metal.inputs['Roughness'].default_value=.19 if key.startswith(('SillTooth','SillLower','SillLarge','SillSmall','SillTapping','SillClip','C08')) else .48
        if key.startswith(('B11','B12')):metal.inputs['Clearcoat'].default_value=.16
        ob.data.materials.append(mat)
    lo=Vector([min(v[i] for v in coords) for i in range(3)])
    hi=Vector([max(v[i] for v in coords) for i in range(3)])
    camera.location=rot@((lo+hi)*.5+Vector((0,0,8)))
    scene.render.resolution_x=2350 if name in ('Cover','Back','Explode') else 890
    scene.render.resolution_y=950 if name in ('Cover','Back','Explode') else 1180
    w,h=scene.render.resolution_x,scene.render.resolution_y
    cam.ortho_scale=max((hi.x-lo.x)/w,(hi.y-lo.y)/h)*max(w,h)*1.08
    scene.render.filepath=str((p/('rocker-'+name+'.png')).resolve())
    b.ops.render.render(write_still=True)
    for ob in list(scene.objects):
        if ob.type=='MESH':b.data.objects.remove(ob,do_unlink=True)
