"""Extract axial sections and principal interface dimensions from the saved solid model."""
from layout import *
doc=App.openDocument(str(dest/'Drivetrain.FCStd'))
meta=json.loads((dest/'parts.json').read_text())
car={o.Name:o.Shape for o in doc.Objects}
bounds={k:q.optimalBoundingBox(False) for k,q in car.items()}
b=bounds
datums={
    'rear_axle_X':b['RearHubR'].Center.x,
    'rear_axle_Z':b['RearHubR'].Center.z,
    'metal_output_span':b['DriveFlangeR'].YMax-b['DriveFlangeL'].YMin,
    'inboard_joint_span':b['CVRaceInR'].YMin-b['CVRaceInL'].YMax,
    'shaft_across_races':b['CVRaceOutR'].YMax-b['CVRaceInR'].YMin,
    'pilot_projection':b['GearCase'].XMin-b['InputEnd'].XMin,
    'release_depth':b['ReleaseBearing'].XMin-b['GearCase'].XMin,
    'bell_to_output_axis':b['DriveFlangeR'].Center.x-b['GearCase'].XMin,
    'input_above_output':b['InputEnd'].Center.z-b['DriveFlangeR'].Center.z,
    'disc_diameter':b['Friction1'].YLength,
    'wheel_bearing_width':b['RBOuterR'].YLength,
    'wheel_bearing_od':b['RBOuterR'].XLength,
}
print(datums,flush=True)
(dest/'interfaces.json').write_text(json.dumps({k:round(v,5) for k,v in datums.items()},indent=2)+'\n')
paths={}
for key,shape in car.items():
    bb=bounds[key]
    if bb.YMax<0 or not bb.XMin<1940<bb.XMax:continue
    curves=[]
    for wire in shape.slice(X,1940):
        assert wire.isClosed(),key
        pts=wire.discretize(Deflection=.018)
        curves.append([[round(pt.y,4),round(pt.z-150,4)] for pt in pts])
    if curves:paths[key]=curves
(stage/'cut.json').write_text(json.dumps(paths))
print('Sectioned',len(paths),'solids',flush=True)
App.closeDocument(doc.Name)
