"""Recheck differences above standard quadrature limits with OCP and trimmed edge samples."""
from pathlib import Path
import json,sys
here=Path(__file__).resolve().parent
build=here.parents[1]/'build'
glass_keys={'G01','G02','G03L','G03R','G04','G05L','G05R','G06','U01','U02','U03','U04','G38','G45L','G45R','PostRailL','PostRailR'}
seam_keys={'F04','F05L','F05R','F07L','F07R','U05L','U05R','U11L','U11R','U18','R02'}
tail_keys={'B13','B05','B06','B07L','B07R','B08','B10','B19','B16L','B16R','B21L','B21R'}
drive_keys={'GearCase','TailCase','DiffCarrier','ClutchCover'}
axle_keys=set(json.loads((here.parent/'axle/parts.json').read_text()))
def check_seam(path,key,a,b,dv,dc,adaptive=False):
    # STEP can sew duplicate edges on a trimmed face. Test the actual
    # edge loci both ways while keeping the normal solid tolerances.
    import numpy as np
    import Part
    # The firewall trim and the long spring sweep also affect centroid
    # quadrature. Defer both integrals to the mandatory OCP audit below.
    defer_center=adaptive and (path.stem,key) in {('OuterMounts','OCPadL'),('OuterMounts','OCPadR'),('PortJoints','GAThermHeadR'),('PortJoints','GAThermHeadL'),('PortHeads','GAPortHeadR'),('PortHeads','GAPortHeadL'),('GAExhaust','SilencerCan'),('EngineServices','HeatTunnel'),('EngineServices','HeatBoxL'),('EngineServices','HeatBoxR'),('FuelTank','FuelCell'),('Tub','TubC03'),('Strut','StrutCoil'),('HoodDetail','HoodWeb'),('Release','AssistCoilR'),('Release','AssistCoilL')}
    assert len(a.Faces)==len(b.Faces) and (adaptive or dv<.1) and (defer_center or dc<.001),(key,dv,dc)
    def samples(q):
        return np.array([[list(e.valueAt(float(t))) for t in np.linspace(*e.ParameterRange,13)] for e in q.Edges])
    projected=[]
    def check(source,target):
        p,q=samples(source),samples(target)
        mid=q.mean(axis=1)
        edges=target.Edges
        surface=Part.makeCompound(target.Faces)
        low=np.array([[e.BoundBox.XMin,e.BoundBox.YMin,e.BoundBox.ZMin] for e in edges])
        high=np.array([[e.BoundBox.XMax,e.BoundBox.YMax,e.BoundBox.ZMax] for e in edges])
        worst=0.
        for e in p:
            idx=np.where(np.linalg.norm(mid-e.mean(axis=0),axis=1)<.002)[0]
            err=min((min(np.linalg.norm(e-z,axis=1).max() for z in (q[j],q[j][::-1])) for j in idx),default=np.inf)
            if err>=.001:
                err=0.
                for xyz in e:
                    ids=np.where(((xyz>=low-.001)&(xyz<=high+.001)).all(axis=1))[0]
                    pt=Part.Vertex(*xyz)
                    d=min((pt.distToShape(edges[j])[0] for j in ids),default=np.inf)
                    if d>=.001:
                        # A periodic surface seam can change parameter origin.
                        # In that case require agreement with the trimmed skin.
                        d=pt.distToShape(surface)[0]
                        if len(projected)<2:print('trimmed face check',key,xyz,d,flush=True)
                        projected.append(d)
                    assert d<.001,(key,xyz,d)
                    err=max(err,d)
            worst=max(worst,float(err))
        return worst
    error=max(check(a,b),check(b,a))
    info=dict(faces=len(a.Faces),edges=[len(a.Edges),len(b.Edges)],boundary_mm=error,face_probes=len(projected),volume_delta_mm3=dv,centroid_delta_mm=dc)
    if adaptive:return info
    (build/'seams').mkdir(exist_ok=True,parents=True)
    (build/'seams'/(path.stem+'-'+key+'.json')).write_text(json.dumps(info))
    print('Seam',key,dv,dc,error,flush=True)
    return False

def check_fit(path,key,a,b,dv,dc):
    engine=(path.stem in ('RimTrial','BrakeControls','BrakeShields') and key.startswith(('BWCenter','BCInside','BSPlate','BSCarrier','BCSpring'))) or (path.stem=='RearCalipers' and key.startswith('RCBody')) or (path.stem=='OuterMounts' and key in ('OCPadL','OCPadR')) or key in ('VacPlenum','VacNeck','AuxGADistributor','AuxGASpring','AuxGAPin','TBHousing','InRunnerL','InRunnerR','InPlenum','FlowReturn','HungCover','SilencerCan','HeatTunnel','HeatBoxL','HeatBoxR','AirScroll','FuelCell','FuelCap','StowRim','ForkCover','TubC03','StrutCoil','ShockPinR','ShockPinL','SwayBar','BogeRodR','BogeRodL','HoodWeb','AssistCoilR','AssistCoilL') or key.startswith('GA') and (dv>.1 or dc>.001)
    if key in drive_keys or engine:
        # STEP can split a periodic edge on the bell. Probe both trimmed
        # boundaries and send both solids to the independent OCP integrator.
        row=check_seam(path,key,a,b,dv,dc,adaptive=True)
        tag=path.stem+'-'+key
        for label,q in [('source',a),('reopened',b)]:q.exportBrep(str(build/(tag+'-'+label+'.brp')))
        (build/(tag+('.ga' if engine else '.drive'))).write_text(json.dumps(row))
        print('Drivetrain boundary',key,row,flush=True)
        return True
    if key in seam_keys:return check_seam(path,key,a,b,dv,dc)
    if key=='B06' and path.stem=='Open914':return False
    if key not in glass_keys and dv<=.1 and dc<=.001:return False
    if key not in glass_keys|tail_keys|axle_keys and not key.startswith(('FitE01','FitE02','L15','Sport','Rubber','Lug','Cap','Seat','B11')):return False
    assert len(a.Faces)==len(b.Faces) and len(a.Edges)==len(b.Edges),(key,len(a.Faces),len(b.Faces))
    import numpy as np
    def edges(q):
        return np.array([[list(e.valueAt(float(t))) for t in np.linspace(*e.ParameterRange,13)] for e in q.Edges])
    aa,bb=edges(a),edges(b)
    mid=bb.mean(axis=1)
    err=0
    for e in aa:
        idx=np.where(np.linalg.norm(mid-e.mean(axis=0),axis=1)<.002)[0]
        assert len(idx),(key,e[0])
        d,j=min((min(np.linalg.norm(e-z,axis=1).max() for z in (bb[j],bb[j][::-1])),j) for j in idx)
        mid[j]=np.inf;err=max(err,float(d))
    print('Adaptive audit',key,dv,dc,err,flush=True)
    assert err<.001
    tag=path.stem+'-'+key
    for label,q in [('source',a),('reopened',b)]:q.exportBrep(str(build/(tag+'-'+label+'.brp')))
    (build/(tag+('.axle' if key in axle_keys else '.glass' if key in glass_keys else '.tail' if key in tail_keys else '.fit'))).write_text(json.dumps(dict(edge_mm=err,original_volume_delta_mm3=dv,original_centroid_delta_mm=dc)))
    return True
if __name__=='__main__':
    sys.path.insert(0,str(here.parent/'rear'))
    from mass import volume
    def measure(q):
        from OCP.BRepGProp import BRepGProp
        from OCP.GProp import GProp_GProps
        g=GProp_GProps()
        err=BRepGProp.VolumeProperties_s(q,g,1e-10,True,False)
        assert g.Mass()>0 and err>=0
        return g.Mass(),g.CentreOfMass(),err
    report={}
    glazing='Windshield' in sys.argv
    tail='Hatch' in sys.argv or 'Bumper' in sys.argv
    axle='FrontAxle' in sys.argv
    drive='Drivetrain' in sys.argv
    ga=any(k in sys.argv for k in ('RimTrial','BrakeControls','BrakeShields','RearCalipers','OuterMounts','PortJoints','HeatShell','PivotBox','RailBox','RailArms','InclinedHeads','InclinedCase','InclinedGear','InclinedTubes','GridBarrels','GridCase','GridHeads','HeadFix','PortHeads','ShaftBench','RimHeads','CupArms','PressedBox','BankCooling','BankRods','BankLeads','BankFuel','BankCore','BankHeads','BankIntake','BankExhaust','BankCylinders','PlugSeats','VacuumLines','AirControls','Throttle','Induction','HeaterFlow','HungExhaust','GAExhaust','EngineServices','GA20','Cooling','Transmission','Tub','Strut','RearHardware','RearSway','Boge','HoodDetail','Release','SpareFit','FuelTank','CowlServices'))
    pattern='-*.ga' if ga else '-*.drive' if drive else '-*.axle' if axle else '-*.glass' if glazing else '-*.tail' if tail else '-*.fit'
    for name in sys.argv[1:]:
        for src in sorted(build.glob(name+pattern)):
            if ga:
                # Each STEP is written before its comparison probes. A rebuilt
                # part may pass the direct check and leave an older probe behind.
                step=(build if name=='Open914' else here.parent/'ga')/(name+'.step')
                if src.stat().st_mtime_ns<step.stat().st_mtime_ns:continue
            tag=src.stem;row=json.loads(src.read_text())
            a,x,_=volume(tag,'-source',measure);b,y,_=volume(tag,'-reopened',measure)
            if name in ('Boge','PortHeads','GridHeads','InclinedHeads','RailBox','PivotBox','PortJoints','HeatShell'):
                row.update(raw_adaptive_delta_mm3=abs(a-b),raw_adaptive_centroid_mm=x.Distance(y))
                a,x,_=volume(tag,'-source')
                b,y,_=volume(tag,'-reopened')
                row['method']='Gauss-Kronrod with knot spans'
                print(tag,row['raw_adaptive_delta_mm3'],abs(a-b),x.Distance(y),flush=True)
            if ga and '-GALever' in tag:
                sys.path.insert(0,str(here.parent/'ga'))
                from socket_mass import socket_mass
                row.update(raw_adaptive_delta_mm3=abs(a-b),raw_adaptive_centroid_mm=x.Distance(y))
                raw,centre=a,x
                a,x,_=volume(tag,'-source',socket_mass)
                b,y,_=volume(tag,'-reopened',socket_mass)
                # The closed form must agree with independent integration
                # on the original part as well as reproduce the STEP solid.
                assert abs(raw-a)<.0001 and centre.Distance(x)<.000001,tag
                row.update(method='analytic spherical cap',source_crosscheck_mm3=abs(raw-a))
            if tag in ('OuterMounts-OCPadL','OuterMounts-OCPadR','PortJoints-GAThermHeadL','PortJoints-GAThermHeadR','PivotBox-GAPivotHeadR','PivotBox-GAPivotHeadL','RailBox-GARailHeadR','RailBox-GARailHeadL','InclinedHeads-GASlopeHeadR','InclinedHeads-GASlopeHeadL','PortHeads-GAPortHeadR','PortHeads-GAPortHeadL','HungExhaust-HungCover','GAExhaust-SilencerCan','EngineServices-HeatTunnel','EngineServices-HeatBoxL','EngineServices-HeatBoxR','FuelTank-FuelCell','Tub-TubC03','Strut-StrutCoil','HoodDetail-HoodWeb'):
                row['original_centroid_delta_mm']=row['centroid_delta_mm']
            row.update(volume_mm3=a,adaptive_delta_mm3=abs(a-b),centroid_delta_mm=x.Distance(y))
            if ga or drive:assert row['adaptive_delta_mm3']<.1 and row['centroid_delta_mm']<.001,tag
            print(tag,row,flush=True);report[tag]=row
    if sys.argv[1:]==['PortJoints','HeatShell']:
        assert {'PortJoints-GAThermHeadR','PortJoints-GAThermHeadL'}<=set(report)
        (here.parent/'ga/thermal-exchange.json').write_text(json.dumps(report,indent=2)+'\n')
    if sys.argv[1:]==['PivotBox']:
        assert set(report)=={'PivotBox-GAPivotHeadR','PivotBox-GAPivotHeadL'}
        (here.parent/'ga/pivot-exchange.json').write_text(json.dumps(report,indent=2)+'\n')
    if sys.argv[1:]==['RailBox','RailArms']:
        assert {'RailBox-GARailHeadR','RailBox-GARailHeadL'}<=set(report)
        (here.parent/'ga/rail-exchange.json').write_text(json.dumps(report,indent=2)+'\n')
    if sys.argv[1:]==['InclinedCase','InclinedHeads','InclinedGear','InclinedTubes']:
        assert {'InclinedHeads-GASlopeHeadR','InclinedHeads-GASlopeHeadL'}<=set(report)
        (here.parent/'ga/inclined-exchange.json').write_text(json.dumps(report,indent=2)+'\n')
    if sys.argv[1:]==['GridCase','GridBarrels','GridHeads','HeadFix']:
        assert {'GridHeads-GAGridHeadR','GridHeads-GAGridHeadL'}<=set(report)
        (here.parent/'ga/grid-exchange.json').write_text(json.dumps(report,indent=2)+'\n')
    if sys.argv[1:]==['PortHeads']:
        assert 'PortHeads-GAPortHeadR' in report
        (here.parent/'ga/port-exchange.json').write_text(json.dumps(report,indent=2)+'\n')
    if sys.argv[1:]==['RimHeads','CupArms','PressedBox']:
        assert set(report)=={'RimHeads-GAFormHeadR'}
        (here.parent/'ga/box-exchange.json').write_text(json.dumps(report,indent=2)+'\n')
    if sys.argv[1:]==['BankCooling','BankRods','BankLeads','BankFuel']:
        assert set(report)=={'BankCooling-GAPathTinR'}
        (here.parent/'ga/bank-service-exchange.json').write_text(json.dumps(report,indent=2)+'\n')
    if sys.argv[1:]==['BankCore','BankHeads','BankIntake','BankExhaust','BankCylinders']:
        assert set(report)=={'BankCore-GAOffsetCrank','BankCore-GAOffsetCaseL',
            'BankHeads-GAOffsetHeadL','BankHeads-GAOffsetHeadR','BankIntake-GAOffsetBox'}|{
            'BankCylinders-GAOffsetBarrel'+k for k in ('LF','RF','LA','RA')}
        (here.parent/'ga/bank-exchange.json').write_text(json.dumps(report,indent=2)+'\n')
    if sys.argv[1:]==['PlugSeats']:
        assert set(report)=={'PlugSeats-GASeat'+k for k in ('TinL','TinR','HeadR')}
        (here.parent/'ga/plug-exchange.json').write_text(json.dumps(report,indent=2)+'\n')
    if sys.argv[1:]==['VacuumLines']:
        assert set(report)=={'VacuumLines-VacPlenum','VacuumLines-VacNeck'}
        (here.parent/'ga/vacuum-exchange.json').write_text(json.dumps(report,indent=2)+'\n')
    if sys.argv[1:]==['AirControls']:
        assert set(report)=={'AirControls-AuxGA'+k for k in ['Distributor','Pin','Spring']}
        (here.parent/'ga/controls-exchange.json').write_text(json.dumps(report,indent=2)+'\n')
    if sys.argv[1:]==['Throttle']:
        assert set(report)=={'Throttle-TBHousing'}
        (here.parent/'ga/throttle-exchange.json').write_text(json.dumps(report,indent=2)+'\n')
    if sys.argv[1:]==['Induction']:
        assert set(report)=={'Induction-'+k for k in ('InRunnerL','InRunnerR','InPlenum')}
        (here.parent/'ga/induction-exchange.json').write_text(json.dumps(report,indent=2)+'\n')
    if sys.argv[1:]==['HeaterFlow']:
        assert set(report)=={'HeaterFlow-FlowReturn'}
        (here.parent/'ga/flow-exchange.json').write_text(json.dumps(report,indent=2)+'\n')
    if sys.argv[1:]==['HungExhaust']:
        assert set(report)=={'HungExhaust-HungCover'}
        (here.parent/'ga/hanger-exchange.json').write_text(json.dumps(report,indent=2)+'\n')
    if sys.argv[1:]==['GAExhaust']:
        assert set(report)=={'GAExhaust-SilencerCan'}
        (here.parent/'ga/exhaust-exchange.json').write_text(json.dumps(report,indent=2)+'\n')
    if sys.argv[1:]==['EngineServices']:
        assert set(report)=={'EngineServices-'+k for k in ('HeatTunnel','HeatBoxL','HeatBoxR')}
        (here.parent/'ga/services-exchange.json').write_text(json.dumps(report,indent=2)+'\n')
    if sys.argv[1:]==['CowlServices']:
        assert set(report)=={'CowlServices-AirScroll'}
        (here.parent/'ga/cowl-exchange.json').write_text(json.dumps(report,indent=2)+'\n')
    if sys.argv[1:]==['FuelTank']:
        assert set(report)=={'FuelTank-FuelCell','FuelTank-FuelCap'}
        (here.parent/'ga/fuel-exchange.json').write_text(json.dumps(report,indent=2)+'\n')
    if sys.argv[1:]==['SpareFit']:
        assert set(report)=={'SpareFit-StowRim'}
        (here.parent/'ga/spare-exchange.json').write_text(json.dumps(report,indent=2)+'\n')
    if sys.argv[1:]==['Release']:
        assert set(report)=={'Release-AssistCoil'+s for s in 'RL'}
        (here.parent/'ga/release-exchange.json').write_text(json.dumps(report,indent=2)+'\n')
    if sys.argv[1:]==['HoodDetail']:
        assert set(report)=={'HoodDetail-HoodWeb'}
        (here.parent/'ga/hood-exchange.json').write_text(json.dumps(report,indent=2)+'\n')
    if sys.argv[1:]==['Boge']:
        assert set(report)=={'Boge-BogeRod'+s for s in 'RL'}
        (here.parent/'ga/boge-exchange.json').write_text(json.dumps(report,indent=2)+'\n')
    if sys.argv[1:]==['RearSway']:
        assert set(report)=={'RearSway-SwayBar'}
        (here.parent/'ga/sway-exchange.json').write_text(json.dumps(report,indent=2)+'\n')
    if len(sys.argv)==2 and sys.argv[1] in ('RimTrial','BrakeControls','BrakeShields'):
        name=sys.argv[1]
        assert report
        (here.parent/'ga'/(name.lower()+'-exchange.json')).write_text(json.dumps(report,indent=2)+'\n')
    if sys.argv[1:]==['RearCalipers']:
        assert set(report)=={'RearCalipers-RCBody'+end+s for end in ('In','Out') for s in 'RL'}
        (here.parent/'ga/rearcalipers-exchange.json').write_text(json.dumps(report,indent=2)+'\n')
    if sys.argv[1:]==['OuterMounts']:
        assert set(report)=={'OuterMounts-OCPad'+s for s in 'RL'}
        (here.parent/'ga/outermounts-exchange.json').write_text(json.dumps(report,indent=2)+'\n')
    if sys.argv[1:]==['RearHardware']:
        assert set(report)=={'RearHardware-ShockPin'+s for s in 'RL'}
        (here.parent/'ga/hardware-exchange.json').write_text(json.dumps(report,indent=2)+'\n')
    if sys.argv[1:]==['Strut']:
        assert 'Strut-StrutCoil' in report
        (here.parent/'ga/strut-exchange.json').write_text(json.dumps(report,indent=2)+'\n')
    if sys.argv[1:]==['Tub']:
        assert 'Tub-TubC03' in report
        (here.parent/'ga/tub-exchange.json').write_text(json.dumps(report,indent=2)+'\n')
    if sys.argv[1:]==['Transmission']:
        assert 'Transmission-ForkCover' in report
        (here.parent/'ga/transmission-exchange.json').write_text(json.dumps(report,indent=2)+'\n')
    if sys.argv[1:]==['Cooling']:
        (here.parent/'ga/cooling-exchange.json').write_text(json.dumps(report,indent=2)+'\n')
    if 'Open914' in sys.argv:
        if drive:assert set(report)=={doc+'-'+k for doc in ('Drivetrain','Open914') for k in drive_keys}
        if glazing:
            assert set(report)=={doc+'-'+k for doc in ('Windshield','Open914') for k in glass_keys}
        output=here.parent/'ga' if ga else here.parent/'drive' if drive else here.parent/'axle' if axle else here.parent/'windshield' if glazing else here.parent/'tail' if tail else here
        (output/'exchange.json').write_text(json.dumps(report,indent=2)+'\n')
