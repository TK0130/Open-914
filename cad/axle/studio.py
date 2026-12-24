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
folder=Path('cad/axle')
groups=json.loads((folder/'parts.json').read_text())
susp={k for k,v in groups.items() if v[-1]=='Front suspension'}
steer={k for k,v in groups.items() if v[-1]=='Steering rack'}
column={k for k,v in groups.items() if v[-1]=='Steering column'}
wheel=set("Handwheel WheelNut HornPad SwitchShell SignalLever WiperLever ColumnTube MainShaft ColumnRace ColumnClip1 ColumnClip2 Guide".split())
brake={k for k,v in groups.items() if v[-1]=='Front calipers and shields' and k.endswith('L')}
plate={k for k in brake if k.startswith(('Splash','ShieldBolt','ShieldLock'))}
caliper=brake-plate
views={'Disc':((-.61,-1,.52),brake|{'FrontDiscL','HubCoverL'}),
       'Caliper':((-.9,-1,.52),caliper),
       'Spread':((-.88,-.49,.51),caliper),
       'Guard':((.32,-1,.5),plate),
       'Pivots':((-.52,-.76,1.2),{'WishboneL','FrontPivotBushL','RearPivotBushL','ArmClampL','TorsionL','AdjustL'}),
       'Front':((1.15,.55,.78),susp|steer|column|{'FrontDiscR','FrontDiscL'}),
       'Frame':((.61,-.28,1.4),susp|steer|{'FrontDiscR','FrontDiscL'}),
       'Wheel':((1,-.50,.55),wheel),
       'Post':((-.26,-1,.48),column),
       'Rack':((1,-.18,.70),steer),
       'Stub':((-.58,-1,.47),{'StrutL','WedgeL','BallL','BallNutL','HubNutL','ThrustL','HubCoverL'}),
       'Leg':((-.78,-1,.42),{k for k in susp if k.endswith('L') and not k.startswith(('Wishbone','ArmClamp','Torsion','Adjust'))}),
       'Arm':((-.52,-.76,1.2),{'WishboneL','ArmClampL','TorsionL','AdjustL','BallL','BallNutL'}),
       'Cross':((-.34,-1,.95),{k for k in column if k.startswith('CardanLower')})}
parts=json.loads(Path("cad/master/parts.json").read_text())
for name in sys.argv[sys.argv.index('--')+1:]:
    objects=[];coords=[]
    for row in parts:
        key=row['key'];col=row['color']
        if key not in views[name][1]:continue
        if key.startswith('Strut'):col='#576169'
        if key.startswith('FrontDisc'):col='#bdc4c7'
        if key in ('Handwheel','HornPad','SwitchShell'):col={'Handwheel':'#323436','HornPad':'#464a4e','SwitchShell':'#383d42'}[key]
        with np.load(p/'master-mesh'/(key+'.npz')) as d:vs,faces=d['v'],d['f'].tolist()
        delta=Vector()
        if name=='Spread':delta=Vector(row['offset'])*.48
        if name=='Pivots' and 'Bush' in key:delta=Vector(row['offset'])*.45
        if name=='Pivots' and key=='ArmClampL':delta=Vector((-154,17,-92))
        if name=='Pivots' and key=='TorsionL':delta=Vector((-140,14,-7))
        if name=='Cross':delta=Vector(row['offset'])*.26
        if name=='Stub':delta=Vector(row['offset'])*.32
        if name=='Arm' and key=='TorsionL':delta=Vector((-133,-14,-6))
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
        metal.inputs['Metallic'].default_value=.78 if key.startswith(('Insert','FrontDisc','Torsion','Strut','Cardan','Wedge','TopNut','LowerShaft','Rack','TieRod','ColumnTube','Thrust','Hub')) else .06
        metal.inputs['Roughness'].default_value=.19 if key.startswith(('Insert','FrontDisc','Torsion','Strut','Cardan','Wedge','TopNut','LowerShaft','Rack','TieRod','ColumnTube','Thrust','Hub')) else .48
        if key.startswith(('Caliper','BridgeBolt','Backing','Piston','PadPin','BoltLock','Splash')):
            metal.inputs['Metallic'].default_value=.56
            metal.inputs['Roughness'].default_value=.35
        if key.startswith(('Handwheel','HornPad')):metal.inputs['Clearcoat'].default_value=.14
        ob.data.materials.append(mat)
    lo=Vector([min(v[i] for v in coords) for i in range(3)])
    hi=Vector([max(v[i] for v in coords) for i in range(3)])
    camera.location=rot@((lo+hi)*.5+Vector((0,0,8)))
    scene.render.resolution_x=2100 if name in ('Frame','Front','Post','Rack') else 1100
    scene.render.resolution_y=1230
    w,h=scene.render.resolution_x,scene.render.resolution_y
    cam.ortho_scale=max((hi.x-lo.x)/w,(hi.y-lo.y)/h)*max(w,h)*1.06
    scene.render.filepath=str((p/('axleview-'+name+'.png')).resolve())
    b.ops.render.render(write_still=True)
    for ob in list(scene.objects):
        if ob.type=='MESH':b.data.objects.remove(ob,do_unlink=True)
