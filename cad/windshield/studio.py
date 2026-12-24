import bpy as b,json,math,sys
from pathlib import Path
from mathutils import Vector
p=Path('build')

b.ops.wm.read_factory_settings(use_empty=True)
scene=b.context.scene
scene.render.engine='CYCLES'
scene.cycles.samples=10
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
sys.path.insert(0,str(Path("cad/master").resolve()))
from finishing import normals
scale=.0016
for name in sys.argv[sys.argv.index('--')+1:]:
    prior=name=='PostOld'
    detail=name in ('PostOld','PostNew','Surround','Rail')
    fit=name=='Installed'
    parts=json.loads(Path('cad/master/parts.json').read_text())
    legacy=json.loads(Path('cad/master/body-display.json').read_text())
    cowl=name in ('Cowl','Intake')
    focus=Vector((656,0,870) if fit else (330,0,854))
    rot=Vector((-.42,-1,.93) if fit else (-1,-.69,.38)).to_track_quat('Z','Y')
    if cowl:
        focus=Vector((-40,0,635))
        rot=Vector((-1,-.45,1.15) if name=='Cowl' else (-1,-.56,.86)).to_track_quat('Z','Y')
    if detail:
        focus=Vector((583,-608,1016))
        direction=(-.90,-.88,.96)
        if name=='Surround':
            focus=Vector((333,0,858))
            direction=(-1,-.49,1.02)
        if name=='Rail':
            focus=Vector((486,-667,883))
            direction=(1,-.32,-.65)
        rot=Vector(direction).to_track_quat('Z','Y')
    camera.rotation_euler=rot.to_euler()
    camera.location=rot@Vector((0,0,8))
    for row in parts:
        key=row['key'];col=row['color']
        pane=key=='G01'
        trim=key.startswith(('G03','G04','G05','G06'))
        if detail:
            if key not in ('U03','U04','G38','G45L','G45R','PostRailL','PostRailR','G01','G02') and not trim:continue
            if name=='Rail' and key in ('G38','G45L','G45R','G01'):continue
        elif cowl:
            if key not in ('U01','U02'):continue
            if key=='U02':col='#64777e'
        elif not (trim or pane or key=='G02' or (fit and key in ('E10','U01','U03','U04','G38','G45L','G45R','PostRailL','PostRailR','E11'))):continue
        folder='glass-old' if name=='Before' else 'master-mesh'
        if prior:
            if key.startswith('PostRail'):continue
            col=legacy[key][0]
            if key in ('U03','G38','G45L','G45R'):folder='frame-before'
        with np.load(p/folder/(key+'.npz')) as data:vs,faces=data['v'],data['f']
        me=b.data.meshes.new(key)
        me.from_pydata(((vs-np.array(focus))*scale).tolist(),[],faces.tolist());me.update()
        ob=b.data.objects.new(key,me);scene.collection.objects.link(ob)
        for f in me.polygons:f.use_smooth=True
        me.use_auto_smooth=True;me.auto_smooth_angle=.37
        if not prior and key.startswith(('U03','G38','G45')):
            me.normals_split_custom_set_from_vertices(normals(vs,faces).tolist())
        mat=b.data.materials.new('Studio');mat.use_nodes=True
        shader=mat.node_tree.nodes.get('Principled BSDF')
        if pane:col='#376277'
        trim=trim or key.startswith('PostRail')
        shader.inputs['Base Color'].default_value=tuple((int(col[i:i+2],16)/255)**2.2 for i in (1,3,5))+(1,)
        shader.inputs['Metallic'].default_value=.79 if trim else .22
        shader.inputs['Roughness'].default_value=.16 if trim else .36
        if pane:
            # Opaque inspection material. The same directional bands on both
            # versions reveal how reflections curve with the surface normal.
            nodes=mat.node_tree.nodes;link=mat.node_tree.links.new
            tex=nodes.new('ShaderNodeTexCoord')
            dot=nodes.new('ShaderNodeVectorMath');dot.operation='DOT_PRODUCT'
            dot.inputs[1].default_value=(.58,.83,-.25)
            link(tex.outputs['Reflection'],dot.inputs[0])
            ramp=nodes.new('ShaderNodeValToRGB')
            colors=ramp.color_ramp
            colors.interpolation='EASE'
            colors.elements[0].color=(.012,.054,.078,1)
            colors.elements[1].color=(.12,.26,.31,1)
            for z,c in [(.09,(.025,.095,.13)),(.16,(.12,.29,.34)),(.19,(.40,.62,.67)),(.215,(.07,.18,.23)),(.32,(.025,.09,.14)),(.45,(.13,.26,.29))]:
                colors.elements.new(z).color=(*c,1)
            link(dot.outputs['Value'],ramp.inputs[0])
            link(ramp.outputs[0],shader.inputs['Base Color'])
            shader.inputs['Roughness'].default_value=.22
        ob.data.materials.append(mat)
    cam.ortho_scale=4.45 if fit else 2.76
    scene.render.resolution_x=1540
    scene.render.resolution_y=1080
    if cowl:
        cam.ortho_scale=2.54 if name=='Cowl' else 1.17
        scene.render.resolution_x=2200 if name=='Cowl' else 1400
        scene.render.resolution_y=1240 if name=='Cowl' else 950
    if detail:
        cam.ortho_scale=2.95 if name=='Surround' else .62
        scene.render.resolution_x=1640 if name=='Surround' else 1080
        scene.render.resolution_y=928 if name=='Surround' else 720
    scene.render.filepath=str((p/('glass-'+name+'.png')).resolve())
    b.ops.render.render(write_still=True)
    for ob in list(scene.objects):
        if ob.type=='MESH':b.data.objects.remove(ob,do_unlink=True)
