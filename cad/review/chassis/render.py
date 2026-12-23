import bpy as b,json,math,sys
from pathlib import Path
from mathutils import Vector
p=Path('build')

b.ops.wm.read_factory_settings(use_empty=True)
scene=b.context.scene
scene.render.engine='CYCLES'
scene.cycles.samples=8
scene.cycles.max_bounces=4
scene.cycles.use_denoising=True
scene.render.film_transparent=True
scene.view_settings.exposure=-.68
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
views={"Body":[-0.87,-1.58,1.08],"Upper":[0.7,-1.4,0.8],"Cowl":[-0.38,-0.44,1],"Screen":[-0.85,-0.4,1],"Targa":[0.76,-1.5,0.67],"PostsR":[0.86,1,0.32],"WheelhouseR":[0.42,1,0.58],"FenderR":[-0.28,1,0.28],"QuarterR":[0.38,1,0.34],"DoorR":[-0.46,-1,0.36],"CoverR":[0.27,1,-0.9],"PostsL":[0.86,-1,0.32],"WheelhouseL":[0.42,-1,0.58],"FenderL":[-0.28,-1,0.28],"QuarterL":[0.38,-1,0.34],"DoorL":[-0.46,1,0.36],"CoverL":[0.27,-1,-0.9],"Hood":[-0.15,-0.45,-1],"Deck":[0.4,0.3,-1],"Roof":[0.45,0.36,-1],"Bumper":[-1,0.48,0.46],"BackBumper":[1,-0.39,0.42],"Grille":[0.5,-0.26,1],"Rain":[-0.86,-0.46,-1.4],"Hatch":[0.74,-0.36,-1.27],"Windshield":[-0.89,0.65,1.14],"RearGlass":[1,0.4,0.53],"BarFinish":[0.42,-0.21,0.79],"Header":[-0.97,-0.33,1.3],"SideMeshR":[0.48,1,1.2],"SideMeshL":[0.48,-1,1.2],"SideVentR":[0.4,1,1],"SideVentL":[0.4,-1,1],"RegulatorR":[0.42,-1,0.38],"RegulatorL":[0.42,1,0.38],"SideGlassR":[0.36,1,0.39],"SideGlassL":[0.36,-1,0.39],"GuidesR":[0.34,1,0.42],"GuidesL":[0.34,-1,0.42],"ScrapersR":[0.48,1,0.54],"ScrapersL":[0.48,-1,0.54],"SailR":[0.49,1,0.44],"SailL":[0.49,-1,0.44],"DoorSealR":[0.46,1,0.32],"DoorSealL":[0.46,-1,0.32],"PodR":[-1,-0.58,0.55],"PodL":[-1,0.58,0.55],"LiftR":[-0.51,-1,0.38],"LiftL":[-0.51,1,0.38],"IndicatorR":[-0.66,-1,1.2],"IndicatorL":[-0.66,1,1.2],"MarkerR":[0.5,1,0.52],"MarkerL":[0.5,-1,0.52],"TailLampR":[1,0.48,0.42],"TailLampL":[1,-0.48,0.42],"MirrorR":[1,0.51,0.35],"MirrorL":[1,-0.51,0.35],"RearSides":[0.82,-1,0.69],"Engine":[1,-0.62,1.16],"RearModule":[1,-1.3,1.27],"Bay":[-1,-1.5,1.65],"Chassis":[-0.86,-1.45,1.15],"Frame":[-0.83,-1.67,1.3],"RearTower":[1,-0.65,0.83],"Carrier":[0.58,-1,0.82],"Closing":[-1.4,0.48,0.45],"Divider":[-1,0.47,0.47],"TowMount":[-0.58,-1,0.32],"ArchR":[-0.47,-1,0.96],"ArchL":[-0.53,1,0.84],"Front":[-1.25,-0.66,1.18],"LampBox":[-0.15,-1,0.89],"SeatTop":[0.57,-1,1.58],"Underbody":[-0.83,-1.57,1.4],"Earlier":[-0.83,-1.57,1.4],"Open":[-0.92,-1.57,1.53],"Reverse":[0.89,-1.48,-1.32],"ConsoleR":[-0.49,-1,-0.56],"Ear":[0.6,-1,0.49],"Pad":[0.46,-0.7,-1.1],"RailR":[0.45,-1,0.53],"RailL":[0.38,1,0.59],"Trunk":[1.34,-0.55,1.12],"Back":[1.75,-0.49,0.36],"Structure":[-0.95,-1.4,1.38],"Shell":[-0.85,-1.5,1.29],"Nose":[-0.74,-0.72,1.36],"Under":[0.34,-0.52,-1.2],"Battery":[-0.84,-1,0.75],"Tub":[0.8,-1,1.28],"SillsR":[0.47,-1,0.83],"SillsL":[-0.47,1,0.83],"Jack":[0.72,-0.95,0.77],"Seat":[-0.48,-1,0.77],"Pivot":[0.3,-1,0.65],"Tow":[0.25,-0.42,1],"Spare":[0.22,-1,0.37],"Arm":[0.2,-0.73,1.05],"Cross":[0.36,-1,0.95],"Tray":[0.6,-1,0.94],"Pans":[1,-0.68,1.52],"Hinge":[-0.62,-1,0.78],"Firewall":[0.29,-0.54,1],"Sills":[0.23,-1,0.7],"Beam":[0.3,-1,0.52],"Cabin":[0.58,-1,1.16],"Lids":[0.35,-0.85,1.18],"Rear":[0.96,-0.5,1.16],"Vehicle":[-1.1,-1.72,0.89],"Parts":[-0.87,-1.66,1.35],"RearView":[1.13,-1.4,0.77]}
for name in sys.argv[sys.argv.index('--')+1:]:
    data=json.loads((p/(('Vehicle' if name in ('Parts','RearView') else 'Seat' if name=='Hinge' else 'ConsoleR' if name in ('Ear','Pad') else 'Trunk' if name=='Back' else 'RearSides' if name=='RearTower' else 'Engine' if name=='Carrier' else 'Chassis' if name=='Frame' else 'RearModule' if name=='Bay' else 'ArchR' if name in ('LampBox','SeatTop') else 'Underbody' if name in ('Open','Reverse') else 'Structure' if name=='Shell' else 'Nose' if name=='Under' else 'Cabin' if name in ['Beam','Lids'] else name)+'-review.json')).read_text())
    objects=[]
    coords=[]
    for key,label,col,vs,faces,offset in data:
        if name=='Ear' and key!='R07R' or name=='Pad' and key!='R08R':continue
        if name=='LampBox' and key!='F07R' or name=='SeatTop' and key!='F06R':continue
        if name=='RearTower' and key!='R12R' or name=='Carrier' and key!='R09R':continue
        if name=='Lids':
            if key not in ['C11','C12']:continue
            vs=[[x+124-96 if key=='C11' else x-1238.80+96,y,z] for x,y,z in vs]
        if name=='Beam' and key!='C04':continue
        if name=='Hinge' and key[:3] in ('C13','C14'):continue
        factor={"PodR":0.58,"LiftR":0.33,"TailLampR":0.86,"MirrorR":0.86,"MarkerR":0.55,"IndicatorR":0.65,"RegulatorR":0.38,"Hatch":0.74,"Rain":0.42,"Bumper":0.58,"BackBumper":0.65,"SideGlassR":0.56,"GuidesR":0.69,"Windshield":0.68,"RearGlass":0.6,"DoorSealR":0.34,"ScrapersR":0.8,"Hood":0,"Deck":0,"DoorR":0.65,"Roof":0.56,"Cowl":0.45,"Targa":0.71,"WheelhouseR":0.9,"Screen":0.65,"Engine":0.51,"RearModule":0.41,"Frame":0.39,"ArchR":0.53,"ArchL":0.53,"Front":0.48,"TowMount":0.7,"Open":0.48,"RailR":0.82,"RailL":0.82,"Trunk":0.73,"Structure":0.5,"Nose":0.6,"Under":0.55,"Battery":0.8,"Tub":0.46,"SillsR":1.4,"SillsL":1.4,"Cabin":0.5,"Pans":0.45,"Arm":0,"Seat":0,"Hinge":0.8,"Jack":0.73,"Pivot":0.83,"Tray":0,"Cross":0.56,"Spare":0.35,"Parts":0.64}.get(name,0)
        if name=='Hinge' and key[:3]=='C17':offset=[0,-53,34]
        pts=[Vector(q)+Vector(offset)*factor for q in vs]
        if name.startswith('Sills'):pts=[Vector((v.x,-v.z,v.y)) for v in pts]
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
        me.use_auto_smooth=True;me.auto_smooth_angle=.39
        mat=b.data.materials.new('Steel');mat.use_nodes=True
        metal=mat.node_tree.nodes.get('Principled BSDF')
        metal.inputs['Base Color'].default_value=tuple((int(col[i:i+2],16)/255)**2.2*.64 for i in (1,3,5))+(1,)
        metal.inputs['Metallic'].default_value=.12 if key.startswith('B12') else .67
        metal.inputs['Roughness'].default_value=.46 if key.startswith('B12') else .36
        if name in ('Vehicle','RearView','Parts') and key.startswith(('G01','G07','G10','G11')):
            metal.inputs['Metallic'].default_value=.28
            metal.inputs['Alpha'].default_value=.62
            metal.inputs['Roughness'].default_value=.21
        if name in ('Vehicle','RearView','Parts') and col=='#bc5f36':
            metal.inputs['Metallic'].default_value=.24
            metal.inputs['Roughness'].default_value=.32
        ob.data.materials.append(mat)
    lo=Vector([min(v[i] for v in coords) for i in range(3)])
    hi=Vector([max(v[i] for v in coords) for i in range(3)])
    camera.location=rot@((lo+hi)*.5+Vector((0,0,8)))
    cam.ortho_scale=max((hi-lo)[:2])*1.09
    scene.render.resolution_x=scene.render.resolution_y=2250 if name in ('Vehicle','RearView','Parts') else 1980 if name in ('Body','Upper','Structure','Shell','Underbody','Open','Reverse','Earlier','Chassis','Frame','RearModule','Bay') else 1080 if name not in ('Pans','Firewall','Rear','Trunk','Back','Nose','Under','Battery','Tub','SillsR') else 1600
    scene.render.filepath=str((p/('check-'+name+'.png')).resolve())
    b.ops.render.render(write_still=True)
    for ob in list(scene.objects):
        if ob.type=='MESH':b.data.objects.remove(ob,do_unlink=True)
