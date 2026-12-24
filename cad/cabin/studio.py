import bpy as b,json,math,sys
from pathlib import Path
from mathutils import Vector
p=Path('build')

b.ops.wm.read_factory_settings(use_empty=True)
scene=b.context.scene
scene.render.engine='CYCLES'
scene.cycles.samples=15
scene.render.threads_mode="FIXED"
scene.render.threads=6
scene.cycles.max_bounces=4
scene.cycles.use_denoising=True
scene.render.film_transparent=True
scene.view_settings.exposure=.32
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
parts=json.loads(Path('cad/master/parts.json').read_text())
keys={o['key']:o for o in parts}
cabin=json.loads(Path('cad/cabin/parts.json').read_text())
controls=json.loads(Path('cad/controls/parts.json').read_text())
def group(*names):
    return [k for k in controls if controls[k][-1] in names]
dash=[k for k in cabin if cabin[k][-1]!='Door furniture']
def door(s):
    return [k for k in cabin if k.endswith(s) and cabin[k][-1]=='Door furniture']+['G33'+s,'G34'+s,'WinderKnob'+s,'WinderScrew'+s]
frames={
    'Pedals':([k for k in group('Pedal cluster','Footboards') if k!='FootBlock'],(0,-315,135),(1,.30,.35),575,1000,680),
    'Tower':([k for k in group('Gearshift') if not k.startswith(('ClutchTube','ThrottleTube','TubeSupport','SelectorRod'))],(333,-18,224),(.24,-1,.32),545,1000,805),
    'PedalBack':(group('Pedal cluster'),(0,-315,127),(-1,.45,.35),525,1000,680),
    'Tracks':([k for k in group('Seat runners') if k.endswith('L')]+['C%dL%s'%(i,s) for i in range(13,18) for s in 'IO'],(724,-344,57),(-.6,-.9,.75),731,1000,690),
    'Brake':(group('Parking brake'),(672,-592,117),(-.25,1,.38),492,1000,480),
    'Tunnel':(['C03','C11','C12']+group('Gearshift'),(558,0,94),(.39,-1,.6),1890,1960,860),
    'Release':([k for k in door('L') if k.startswith('Release')],(323,-655,341),(.35,1,.35),151,1000,640),
    'Grab':(['DoorPullR','PassengerBinR'],(684,625,389),(.42,-1,.32),755,1000,640),
    'Winder':([k for k in door('L') if k.startswith(('G3','Winder'))],(272,-636,478),(.55,1,.27),202,1000,640),
    'Panel':(dash,(181,0,586),(1,.19,.235),1430,2000,686),
    'Left':(door('L'),(617,-641,416),(.18,1,.23),1100,1000,512),
    'Right':(door('R'),(617,641,416),(.18,-1,.23),1100,1000,512),
    'Bench':(dash,(166,0,590),(1,.17,.44),1520,1970,1100),
    'Instruments':([k for k in cabin if cabin[k][-1]=='Instruments'],(181,-378,647),(1,.32,.185),415,1420,695)
}
modes=sys.argv[sys.argv.index('--')+1:]
shifts={}
drive={}
if any(mode not in frames for mode in modes):
    import runpy
    study='ga' if modes[0].startswith('GA') else 'drive'
    extra=runpy.run_path('cad/'+study+'/views.py')
    drive=extra['meta']
    keys.update({k:dict(color=r[2],offset=r[3]) for k,r in drive.items()})
    frames.update(extra['frames'])
    shifts=extra['shifts']
for mode in modes:
    selected,focus,direction,width,rx,ry=frames[mode]
    rot=Vector(direction).to_track_quat('Z','Y')
    camera.rotation_euler=rot.to_euler()
    camera.location=rot@Vector((0,0,8))
    cam.ortho_scale=3.35
    scene.render.resolution_x=rx
    scene.render.resolution_y=ry
    for key in selected:
        row=keys[key]
        with np.load(p/('cabin' if key in cabin else 'controls' if key in controls else study if key in drive else 'master-mesh')/(key+'.npz')) as data:
            vs,faces=data['v'],data['f']
        if mode in shifts and key in shifts[mode]:vs=vs+np.array(shifts[mode][key])
        if mode=='Bench':vs=vs+np.array(row['offset'])*1.82
        me=b.data.meshes.new(key)
        me.from_pydata(((vs-np.asarray(focus))*(3.35/width)).tolist(),[],faces.tolist());me.update()
        ob=b.data.objects.new(key,me);scene.collection.objects.link(ob)
        for f in me.polygons:f.use_smooth=True
        me.use_auto_smooth=True;me.auto_smooth_angle=.4
        mat=b.data.materials.new('Finish');mat.use_nodes=True
        shader=mat.node_tree.nodes.get('Principled BSDF')
        col=row['color']
        shader.inputs['Base Color'].default_value=tuple((int(col[i:i+2],16)/255)**2.2 for i in (1,3,5))+(1,)
        shader.inputs['Metallic'].default_value=.67 if col in ('#aeb4b4','#60676a','#939891') else .05
        shader.inputs['Roughness'].default_value=.41
        if key in drive and col not in ('#25282c','#a56947','#594c42'):
            shader.inputs['Metallic'].default_value=.68
            shader.inputs['Roughness'].default_value=.20 if 'Ball' in key or col=='#c3caca' else .33 if col!='#928e83' else .49
        if key.startswith(('ReleaseLever','ReleaseLock','ReleasePivot','GearLever')):
            shader.inputs['Metallic'].default_value=.88
            shader.inputs['Roughness'].default_value=.235
        if key.endswith('Lens'):
            shader.inputs['Transmission'].default_value=1
            shader.inputs['Roughness'].default_value=.015
            shader.inputs['Base Color'].default_value=(1,1,1,1)
            shader.inputs['IOR'].default_value=1.29
            # Reduce softbox glare for the inspection view of the graduations.
            tree=mat.node_tree
            clear=tree.nodes.new('ShaderNodeBsdfTransparent')
            mix=tree.nodes.new('ShaderNodeMixShader')
            mix.inputs[0].default_value=.12
            tree.links.new(clear.outputs[0],mix.inputs[1])
            tree.links.new(shader.outputs[0],mix.inputs[2])
            tree.links.new(mix.outputs[0],tree.nodes.get('Material Output').inputs[0])
            ob.visible_shadow=False
        if key.startswith('DoorSkin') or key in ('DashFacing','RadioBlank','GloveFace','KneeRoll','CrashPad','DoorRailL','DoorRailR'):
            nt=mat.node_tree
            texture=nt.nodes.new('ShaderNodeTexNoise')
            texture.inputs['Scale'].default_value=width/3.35*(.48 if key.startswith('DoorSkin') else .9)
            texture.inputs['Detail'].default_value=2
            bump=nt.nodes.new('ShaderNodeBump')
            bump.inputs['Strength'].default_value=.32
            bump.inputs['Distance'].default_value=.0018
            coords=nt.nodes.new('ShaderNodeTexCoord')
            nt.links.new(coords.outputs['Object'],texture.inputs['Vector'])
            nt.links.new(texture.outputs['Fac'],bump.inputs['Height'])
            nt.links.new(bump.outputs['Normal'],shader.inputs['Normal'])
        ob.data.materials.append(mat)
    scene.render.filepath=str((p/(study if mode in shifts else 'cabin')/(mode+'.png')).resolve())
    b.ops.render.render(write_still=True)
    for ob in list(scene.objects):
        if ob.type=='MESH':b.data.objects.remove(ob,do_unlink=True)
