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
views={'Mould':(-1.4,-.95,.63),'Padding':(-1.4,-.95,.63),'Seat':(-1.4,-.95,.63),'Scan':(-1.4,-.95,.63),'Loose':(-1.3,-1,.63),
       'Wheel':(-.44,-1,.24),'Signal':(-.42,-1,.37),'SignalFace':(-1,-.29,.53)}
parts=json.loads(Path("cad/master/parts.json").read_text())
for name in sys.argv[sys.argv.index('--')+1:]:
    objects=[];coords=[]
    for row in parts:
        key=row['key'];col=row['color']
        if name=='Scan':use=key=='Fullseat'
        elif name=='Mould':use=key=='SeatShellL'
        elif name=='Padding':use=key=='SeatShellL' or key.endswith('FoamL')
        elif name in ('Seat','Loose'):use=row['group']=='Seats' and key.endswith('L')
        elif name=='Wheel':use=key.endswith('FL') or key=='FrontDiscL'
        else:use=key in ('L14L','L15L','L16L') if name=='SignalFace' else key=='L15L'
        if not use:continue
        with np.load(p/'master-mesh'/(key+'.npz')) as d:vs,faces=d['v'],d['f'].tolist()
        if name=='Scan':
            x,y,z=vs.T.copy()
            t=np.deg2rad(19)
            vs=np.c_[(z-118)*np.cos(t)+(x+390)*np.sin(t),y+47,(x+390)*np.cos(t)-(z-118)*np.sin(t)]
            col='#999fa2'
        delta=Vector(row['offset']) if name=='Loose' else Vector((0,0,0))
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
        metal.inputs['Metallic'].default_value=.78 if key.startswith(('Sport','Lug','FrontDisc')) else .06
        metal.inputs['Roughness'].default_value=.32 if key.startswith(('Sport','Lug','FrontDisc')) else .48
        if key.startswith('L15'):
            metal.inputs['Roughness'].default_value=.21
            metal.inputs['Clearcoat'].default_value=.6
        if key.startswith('Seat'):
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
    scene.render.resolution_y=1100
    cam.ortho_scale=max(hi.x-lo.x,(hi.y-lo.y)*scene.render.resolution_x/scene.render.resolution_y)*1.06
    scene.render.filepath=str((p/('fit-'+name+'.png')).resolve())
    b.ops.render.render(write_still=True)
    for ob in list(scene.objects):
        if ob.type=='MESH':b.data.objects.remove(ob,do_unlink=True)
