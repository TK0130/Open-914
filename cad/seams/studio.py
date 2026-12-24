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
parts=json.loads(Path('cad/master/parts.json').read_text())
changed={r['key'] for r in parts if r['evidence']=='cad/seams/README.md'}
assert len(changed)==11
frames={
 'Front':((-714,0,262),(-.8,-.21,2.35),1910,'F01 F02 F02N F03 F04 F05L F05R F06L F06R F07L F07R F08L F08R F09L F09R U18'),
 'Rear':((2310,0,420),(.91,-.16,2.1),1780,'R02 R03 R04 R12L R12R R13L R13R'),
 'Foot':((-73,-505,128),(.88,.57,.47),600,'F01 C01 F05L U18 C06L C07L U05L C10L'),
 'Post':((15,-661,167),(.83,.94,.27),350,'C01 C06L C07L U05L C10L'),
 'Tank':((-585,408,304),(-.68,-1,.76),790,'F01 F04 F05R F06R')
}
for view in sys.argv[sys.argv.index('--')+1:]:
    focus,direction,width,keys=frames[view]
    rot=Vector(direction).to_track_quat('Z','Y')
    camera.rotation_euler=rot.to_euler()
    camera.location=rot@Vector((0,0,8))
    cam.ortho_scale=3.35
    scene.render.resolution_x=1150
    scene.render.resolution_y=785
    for status in ['before','after']:
        for key in keys.split():
            folder=p/'master-mesh'
            if status=='before' and key in changed:folder=p/'seams/previous'
            with np.load(folder/(key+'.npz')) as data:vs,faces=data['v'],data['f']
            me=b.data.meshes.new(key)
            me.from_pydata(((vs-np.asarray(focus))*(3.35/width)).tolist(),[],faces.tolist());me.update()
            ob=b.data.objects.new(key,me);scene.collection.objects.link(ob)
            for f in me.polygons:f.use_smooth=True
            me.use_auto_smooth=True;me.auto_smooth_angle=.42
            mat=b.data.materials.new('Paint');mat.use_nodes=True
            shader=mat.node_tree.nodes.get('Principled BSDF')
            col='#408b94' if key in changed else '#aab7be'
            if key in ('F04','U18'):col='#da8551'
            shader.inputs['Base Color'].default_value=tuple((int(col[i:i+2],16)/255)**2.2 for i in (1,3,5))+(1,)
            shader.inputs['Metallic'].default_value=.21
            shader.inputs['Roughness'].default_value=.43
            ob.data.materials.append(mat)
        scene.render.filepath=str((p/'seams'/(view+status+'.png')).resolve())
        b.ops.render.render(write_still=True)
        for ob in list(scene.objects):
            if ob.type=='MESH':b.data.objects.remove(ob,do_unlink=True)
