"""Static spare, saddle and floor registration. Leave the earlier F04 available as a control."""
from front_comparison import *
from front_bay_check import planar
from spare_fit import wheel,tilt,bolt_x,eye_x
def inspect():
    parts=read_set(dest/'SpareFit.FCStd')
    base=read_set(dest/'FrontBayFit.FCStd')
    keys=['F05R','F05L','F08R','F08L','BayTube','BayWire','BayBraceR','BayBraceL','TroughNose']
    ref={k:base[k] for k in keys+['NoseCap'+str(i) for i in range(1,10)]}
    ref.update(read_set(dest/'LampMount.FCStd',{'LiftNose','LiftWellR','LiftWellL'}))
    ref.update(read_set(dest/'HoodFit.FCStd',{'FitE05','HoodWeb','TankDivider'}))
    ref.update(read_set(dest/'Release.FCStd',{'ReleaseCase'}))
    pose=data(dest/'body-pose.json')
    for k in ['B01','B09','F09L','F09R','CrossTube','ColumnBoot','LowerShaft','Rack',
              'RubberFR','RubberFL','SportFL','SportFR']:
        ref[k]=moved(shape(k),pose.get(k,0)*X)
    print('saved references',len(ref),flush=True)
    pads={}
    for k,j in [('StowSaddle','StowEye'),('StowSaddle','StowPan'),('StowBridge','StowPan'),
                ('StowNut','StowBridge'),('StowRim','StowCup'),('StowCup','StowBolt'),
                ('StowDivider','StowPan'),('StowPan','LiftNose')]:
        pads[k+' '+j]=planar(parts[k],{**parts,**ref}[j])
        print(k,j,pads[k+' '+j],flush=True)
    q=parts['StowPan']
    gaps={}
    for k in ('StowTire','StowRim'):
        for zone,tool in [('front',box(-1120,-400,0,445,800,220)),('shelf',box(-675,-400,0,420,800,220))]:
            gap,points,_=parts[k].distToShape(q.common(tool))
            gaps[k+' '+zone]=round(gap,5)
            print(k,zone,gap,points[:1],flush=True)
    for j in ['StowDivider','LiftNose','NoseCap5','BayBraceR']:
        gaps['StowTire '+j]=round(parts['StowTire'].distToShape({**parts,**ref}[j])[0],5)
    print('gaps',gaps,flush=True)
    old={k:volume(parts[k],base['F04']) for k in ['StowTire','StowRim']}
    print('old',old,flush=True)
    results=check(parts,ref)
    def bores(s):
        return sorted({tuple(round(v,4) for v in (*f.Surface.Center,*f.Surface.Axis,f.Surface.Radius)) for f in s.Faces
                      if isinstance(f.Surface,Part.Cylinder)
                      and min(abs(f.Surface.Radius-r) for r in [5.75,7,39])<1e-5})
    report=dict(wheel_center=list(wheel),tilt_deg=tilt,bolt_x=bolt_x,eye_x=eye_x,
            contacts_mm2=pads,gap_mm=gaps,original_divider_mm3=old,
            pan_bores=bores(q),references=list(ref),tested_mm3=results)
    (dest/'spare-contact.json').write_text(json.dumps(report,indent=2)+'\n')
    model={**parts,**{k:ref[k] for k in list(ref)[:21]},'F04':base['F04']}
    save('SpareBay',model,['frontbay','sparefit','lampmount','nosepanel','gutter'],
         'front-tow-bracket-and-spare-wheel',{'F04'})
    print(len(results),'pairs tested',flush=True)
if __name__=='__main__':inspect()
