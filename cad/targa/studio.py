import bpy as b,json,math,sys
from pathlib import Path
from mathutils import Vector
p=Path('build')

b.ops.wm.read_factory_settings(use_empty=True)
scene=b.context.scene
scene.render.engine='CYCLES'
scene.cycles.samples=9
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
views={'Before':(1.24,-.71,.63),'After':(1.24,-.71,.63),'Under':(-1.,-.25,-1.58),
       'OldUnder':(-1.,-.25,-1.58),'Detail':(-.55,-.54,-.74),'Profile':(.18,-1,.055),
       'Corner':(1,-.45,.36),'Stack':(-1,-.62,-.81)}
for name in sys.argv[sys.argv.index('--')+1:]:
    source='targa-old.json' if name in ('Before','OldUnder') else 'targa-new.json'
    data=json.loads((p/source).read_text())
    objects=[];coords=[]
    for key,label,col,vs,faces,offset in data:
        delta=Vector((0,0,0))
        if name=='Stack':
            delta.z={'E10':235,'E11':-44,'E12':93,'E13':-19,'E14':95,'G39':-72}[key[:3]]
            if key[-1] in 'LR':delta.y=(-1 if key[-1]=='L' else 1)*(100 if key[:3]=='E13' else 48)
        pts=[Vector(q)+delta for q in vs]
        coords.extend(pts)
        objects.append((key,col,pts,faces))
    lo=Vector([min(v[i] for v in coords) for i in range(3)])
    hi=Vector([max(v[i] for v in coords) for i in range(3)])
    mid=(lo+hi)*.5;scale=2.55/(hi-lo).length
    rot=Vector(views[name]).to_track_quat('Z','Y');camera.rotation_euler=rot.to_euler()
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
        metal.inputs['Metallic'].default_value=.78 if key[:3] in ('E12','E14') else .06
        metal.inputs['Roughness'].default_value=.32 if key[:3] in ('E12','E14') else .48
        if key in ('E10','E11'):
            # Fine stipple is a presentation material only.
            nodes=mat.node_tree.nodes;links=mat.node_tree.links
            noise=nodes.new('ShaderNodeTexNoise');noise.inputs['Scale'].default_value=390
            bump=nodes.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.22
            bump.inputs['Distance'].default_value=.0007
            links.new(noise.outputs['Fac'],bump.inputs['Height'])
            links.new(bump.outputs['Normal'],metal.inputs['Normal'])
        ob.data.materials.append(mat)
    lo=Vector([min(v[i] for v in coords) for i in range(3)])
    hi=Vector([max(v[i] for v in coords) for i in range(3)])
    camera.location=rot@((lo+hi)*.5+Vector((0,0,8)))
    cam.ortho_scale=max((hi-lo)[:2])*1.09
    scene.render.resolution_x=1320
    scene.render.resolution_y=955 if name not in ('Side','Plan') else 735
    cam.ortho_scale=max(hi.x-lo.x,(hi.y-lo.y)*scene.render.resolution_x/scene.render.resolution_y)*1.06
    if name in ('Before','After','Under','OldUnder'):
        camera.location=(Vector((1088,0,1070))-mid)*scale+rot@Vector((0,0,8))
        cam.ortho_scale=1660*scale
    if name in ('Detail','Corner'):
        camera.location=(Vector((1294,-526,1062))-mid)*scale+rot@Vector((0,0,8))
        cam.ortho_scale=465*scale
    scene.render.filepath=str((p/('targa-'+name+'.png')).resolve())
    b.ops.render.render(write_still=True)
    for ob in list(scene.objects):
        if ob.type=='MESH':b.data.objects.remove(ob,do_unlink=True)
