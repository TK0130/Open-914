import bpy as b,json,math,sys
from pathlib import Path
from mathutils import Vector
p=Path('build')

b.ops.wm.read_factory_settings(use_empty=True)
scene=b.context.scene
scene.render.engine='CYCLES'
scene.cycles.samples=5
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
views={'Before':(1.08,-1.38,.62),'After':(1.08,-1.38,.62),'OldSide':(.1,-1,.14),'Side':(.1,-1,.14),
       'OldTail':(1,-.72,.34),'Tail':(1,-.72,.34),'Plan':(0,-.001,1),'Frame':(.6,-.45,-1)}
for name in sys.argv[sys.argv.index('--')+1:]:
    source='rear-before.json' if name in ('Before','OldSide','OldTail') else 'rear-after.json'
    data=json.loads((p/source).read_text())
    objects=[];coords=[]
    for key,label,col,vs,faces,offset in data:
        if name=='Frame' and key not in ('E08','E09'):continue
        if name in ('Side','OldSide') and key!='E02L':continue
        pts=[Vector(q) for q in vs]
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
        metal.inputs['Metallic'].default_value=.12 if key.startswith('B12') else .67
        metal.inputs['Roughness'].default_value=.46 if key.startswith('B12') else .36
        if name in ('Vehicle','RearView','Parts') and key.startswith(('G01','G07','G10','G11')):
            metal.inputs['Metallic'].default_value=.28
            metal.inputs['Alpha'].default_value=.62
            metal.inputs['Roughness'].default_value=.21
        if key.startswith(('E0','B1','R04')):
            metal.inputs['Metallic'].default_value=.24
            metal.inputs['Roughness'].default_value=.245
        if key in ('B05',):
            metal.inputs['Metallic'].default_value=.9
            metal.inputs['Roughness'].default_value=.22
            metal.inputs['Base Color'].default_value=(.62,.68,.73,1)
        if key in ('B06','B07L','B07R','B10'):
            metal.inputs['Base Color'].default_value=(.014,.017,.021,1)
            metal.inputs['Metallic'].default_value=.04
            metal.inputs['Roughness'].default_value=.49
        ob.data.materials.append(mat)
    lo=Vector([min(v[i] for v in coords) for i in range(3)])
    hi=Vector([max(v[i] for v in coords) for i in range(3)])
    camera.location=rot@((lo+hi)*.5+Vector((0,0,8)))
    cam.ortho_scale=max((hi-lo)[:2])*1.09
    scene.render.resolution_x=1320
    scene.render.resolution_y=955 if name not in ('Side','Plan') else 735
    cam.ortho_scale=max(hi.x-lo.x,(hi.y-lo.y)*scene.render.resolution_x/scene.render.resolution_y)*1.06
    if name in ('Tail','OldTail'):
        camera.location=(Vector((2550,-682,480))-mid)*scale+rot@Vector((0,0,8))
        cam.ortho_scale=810*scale
    scene.render.filepath=str((p/('rear-'+name+'.png')).resolve())
    b.ops.render.render(write_still=True)
    for ob in list(scene.objects):
        if ob.type=='MESH':b.data.objects.remove(ob,do_unlink=True)
