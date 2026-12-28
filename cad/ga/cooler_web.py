"""Attach separate GA studies to the browser, outside the installed master."""
import json,sys,zlib,base64
from pathlib import Path
import numpy as np
here=Path(__file__).resolve().parent
root=here.parents[1]
sys.path.insert(0,str(here.parent/'master'))
from webmesh import split_creases
catalog={r['id']:r['number'] for f in ("1","2","3","4","5","6","7","8","9") for r in map(json.loads,(root/"bom"/(f+".jsonl")).read_text(encoding='utf8').splitlines())}
def thermal_data():
    def read(name):return json.loads((here/('thermal-'+name+'.json')).read_text())
    def export(name,items):return 'const '+name+'='+json.dumps(items,separators=(',',':'))+';\n'
    crossing=read('crossing')
    pulls={}
    for tag,checks in crossing.items():
        report=read(tag)
        samples=report['samples']
        rows=[dict(samples[r['sample']],hits=r['hits']) for r in report['witness']]
        # The late ring crossing is inside the last straight leg. Use its
        # exact rigid pose, not the nearest position on the original slider.
        peak=max(checks,key=lambda r:r['overlap_mm3'])
        if peak['overlap_mm3']>.001:
            a,b=samples[64],samples[72]
            u=(peak['mm']-a['mm'])/(b['mm']-a['mm'])
            v=[x+(y-x)*u for x,y in zip(a['shift'],b['shift'])]
            rows.insert(-2,dict(a,mm=peak['mm'],shift=v,ring=True,hits=['GASlopeSealInner'+tag,peak['seal']]))
        pulls[tag]=rows
    return (export('thermalPulls',pulls)+export('thermalBails',read('release'))+
            export('thermalFixed',read('fit')['kept']))

def pivot_data():
    def read(name):return json.loads((here/(name+'.json')).read_text())
    def export(name,items):return 'const '+name+'='+json.dumps(items,separators=(',',':'))+';\n'
    poses=read('pivot-motion')['banks']['L']['poses']
    meshes={}
    for lift in sorted(set(row['lift_mm'] for row in poses)):
        if not lift:continue
        with np.load(root/'build'/'ga'/('pivot-'+str(lift)+'.npz')) as mesh:
            v,f=split_creases(mesh['v'],mesh['f'])
        low=v.min(0)
        span=np.ptp(v,axis=0)
        assert len(v)<65536
        raw=np.rint((v-low)*65535/span).astype('<u2').tobytes()+f.astype('<u2').tobytes()
        meshes[lift]=dict(count=len(v),faces=len(f),lo=low.tolist(),span=span.tolist(),
                           payload=base64.b64encode(zlib.compress(raw,6)).decode())
    paths={}
    for tag,rows in read('access-witness').items():
        samples=read('access-'+tag)['samples']
        paths[tag]=[dict(samples[r['sample']],hits=sorted({k for pair,v in r['checks_mm3'].items()
                       if v>.001 for k in pair.split()})) for r in rows]
    return (export('pivotMeshes',meshes)+export('pivotPoses',poses)+export('accessTrials',paths)
           +export('accessContext',read('pivot-fit')['context']))

def publish(title):
    data=json.loads((here/(title+'.json')).read_text())
    rows=[];chunks=[]
    used={};indices=[]
    for k,(name,row,col,offset,group) in data.items():
        if title=='rearhardware':
            # All duplicate hardware has identical orientation on the bench.
            template=k[:-1].rstrip('12')
            if template in used:
                ref,index=used[template]
                with np.load(root/'build'/'ga'/(k+'.npz')) as m:
                    lo=m['v'].min(0)
                    assert np.max(abs(np.ptp(m['v'],axis=0)-ref['span']))<.002
                rows.append(dict(ref,key=k,name=name,offset=offset,lo=lo.tolist()))
                indices.append(index)
                continue
        if title=='wheelends' and k.startswith(('WEFix','WERing')):
            # Reuse one mesh per part and hand. Keep individual placements.
            template=k[:-2]+'1'+k[-1]
            if template in used:
                ref,index=used[template]
                with np.load(root/'build'/'ga'/(k+'.npz')) as m:
                    lo=m['v'].min(0)
                    assert np.max(abs(np.ptp(m['v'],axis=0)-ref['span']))<.002
                rows.append(dict(ref,key=k,name=name,offset=offset,lo=lo.tolist()))
                indices.append(index)
                continue
        if title=='shimkit':
            # The three sets on either side are exact translations.
            # Preserve separate labels, IDs, explosion and selection.
            template=k if k.startswith('CamShim') else k[:-1]+'1'
            if template in used:
                ref,index=used[template]
                lo=[ref['lo'][0]+118*(int(k[-1])-1),*ref['lo'][1:]]
                with np.load(root/'build'/'ga'/(k+'.npz')) as m:
                    assert np.max(abs(m['v'].min(0)-lo))<.02
                    assert np.max(abs(m['v'].max(0)-lo-ref['span']))<.02
                rows.append(dict(ref,key=k,name=name,offset=offset,lo=lo))
                indices.append(index)
                continue
        with np.load(root/'build'/'ga'/(k+'.npz')) as mesh:
            v,f=mesh['v'],mesh['f']
            if title in ('gutter','boge','dashseal','inclinedgear','axlepivots') and len(f)>22000:
                sys.path.insert(0,str(root/'build'/'viewer-deps'))
                import fast_simplification as fs
                target=36000 if title=='axlepivots' else 84000 if title=='dashseal' else 14000 if title=='inclinedgear' else 22000
                v,f=fs.simplify(v,f,target_count=target,agg=8)
                assert np.isfinite(v).all() and len(f)>10000
            v,f=split_creases(v,f)
        low=v.min(0)
        span=np.ptp(v,axis=0)
        assert span.min()>0
        wide=len(v)>65535
        pos=np.rint((v-low)*65535/span).astype('<u2')
        payload=pos.tobytes()+np.asarray(f,dtype='<u4' if wide else '<u2').tobytes()
        chunks.append(base64.b64encode(zlib.compress(payload,6)).decode())
        if title=='cooler':
            dx=(low[0]+span[0]/2+37.5)*1.3
            if k.startswith('CoolSeal'):dx=125
            offset=[dx,0,40 if 'Foam' in k else 0]
        number='' if k in ('AuxGAStand','VacLine11','VacLine13','VacLine14','VacLine15') or row in ('P104-09','P104-47','S24','S25','S26') else catalog[row]
        rows.append(dict(key=k,name=name,row=row,number=number,color=col,offset=offset,
                         group=group,base=False,scan=False,category='image reference CAD',evidence='cad/ga/README.md',
                         size=span.round(1).tolist(),lo=low.tolist(),span=span.tolist(),faces=len(f),count=len(v),wide=wide))
        if title in ('shimkit','wheelends','rearhardware'):
            indices.append(len(chunks)-1)
            used[template if title=='rearhardware' else k]=(rows[-1],indices[-1])
    def compact(v):return json.dumps(v,separators=(',',':'))
    script='catalog.push(...'+compact(rows)+');\nchunks.push(...'+compact(chunks)+');\n'
    if title=='shimkit':
        script='catalog.push(...'+compact(rows)+');\nconst kitMeshes='+compact(chunks)+';\n'
        script+='chunks.push(...'+compact(indices)+'.map(i=>kitMeshes[i]));\n'
    if title=='wheelends':
        script='catalog.push(...'+compact(rows)+');\nconst endMeshes='+compact(chunks)+';\n'
        script+='chunks.push(...'+compact(indices)+'.map(i=>endMeshes[i]));\n'
    if title=='rearhardware':
        script='catalog.push(...'+compact(rows)+');\nconst hardwareMeshes='+compact(chunks)+';\n'
        script+='chunks.push(...'+compact(indices)+'.map(i=>hardwareMeshes[i]));\n'
    if title=='rearsway':
        # Reuse the two shock pin meshes with a quarter turn about Z.
        # Quantized coordinates are permuted before expanding the new bounds.
        study=json.loads((here/'sway-check.json').read_text())
        with (root/'viewer/rearhardware.js').open(encoding='utf8') as f:
            pins=json.loads(f.readline().strip().removeprefix('catalog.push(...').removesuffix(');'))
        for s,n in [('R',1),('L',-1)]:
            old=next(p for p in pins if p['key']=='ShockPin'+s)
            x,y,z=study[s]['lower_center']
            l,b,h=old['lo']
            dx,dy,dz=old['span']
            lo=[x+n*(b-42*n)-(dy if n<0 else 0),
                y-n*(l-91)-(dx if n>0 else 0),z+h]
            rows.append(dict(old,key='SwayPin'+s,row='P246-03',group='Sway pin comparison',
                name='Lower pin reference '+s,lo=lo,span=[dy,dx,dz],size=[round(v,1) for v in (dy,dx,dz)],
                offset=[0,158*n,0],turnZ=-n))
        script='catalog.push(...'+compact(rows)+');\nchunks.push(...'+compact(chunks)+');\n'
        script+="for(const side of ['R','L'])chunks.push(chunks[catalog.findIndex(o=>o.key==='ShockPin'+side)]);\n"
    if title=='portjoints':script+=thermal_data()
    if title=='pivotbox':script+=pivot_data()
    if title=='clipset':
        path=json.loads((here/'clip-path.json').read_text())['samples']
        bail=json.loads((here/'clip-bail.json').read_text())['L']['poses']
        for p in bail:
            p['hits']=['GAClipBailL'] if any(p[k]>.001 for k in ('head_mm3','seal_mm3','cover_mm3')) else []
        script+='const clipPath='+compact(path)+';\nconst clipBail='+compact(bail)+';\n'
    if title=='railbox':
        script+='const railPull='+compact(json.loads((here/'rail-service.json').read_text()))+';\n'
    if title=='linkgear':
        for var,name in [('linkTraces','traces'),('linkPull','service'),('linkContact','contact')]:
            script+='const '+var+'='+compact(json.loads((here/('link-'+name+'.json')).read_text()))+';\n'
    if title=='inclinedheads':
        fit=json.loads((here/'inclined-fit.json').read_text())
        dims={k:fit[k] for k in ('shaft_shift_mm','rail_shift_mm','angle_deg','face_z_mm')}
        dims['pull']=json.loads((here/'inclined-service.json').read_text())
        script+='const slopeData='+compact(dims)+';\n'
    if title=='headfix':
        travel=json.loads((here/'grid-travel.json').read_text())
        script+='const gridPull='+compact(travel)+';\n'
    if title=='portheads':
        script+='const tubePull='+compact(json.loads((here/'port-pull.json').read_text()))+';\n'
    if title=='boxcable':
        omitted=json.loads((here/'box-context.json').read_text())['replaced']
        script+='const priorBankParts='+compact(omitted)+';\n'
    if title=='cyclecam':
        for k,file in [('cycleKeys','keys'),('cycleTraces','traces'),('cycleCover','cover')]:
            script+='const '+k+'='+compact(json.loads((here/('cycle-'+file+'.json')).read_text()))+';\n'
    if title=='bankcooling':
        offsets=json.loads((here/'bank-service-offsets.json').read_text())
        script+='const serviceOffsets='+compact(offsets)+';\n'
    if title=='bankcore':
        offsets=json.loads((here/'bank-offsets.json').read_text())
        script+='const bankOffsets='+compact(offsets)+';\n'
    if title=='skins':
        pose=json.loads((here/'body-pose.json').read_text())
        probes=json.loads((here/'returns-joints.json').read_text())['sections']
        script+='const bodyPose='+compact(pose)+',fitRailGaps='+compact(probes)+';\n'
    if title=='strut':
        gaps=json.loads((here/'rear-sections.json').read_text())['rail_gap_at_z400']
        script+='const rearRailGaps='+compact(gaps)+';\n'
    if title=='tub':
        def read(name):return json.loads((here/(name+'.json')).read_text())
        assembly=read('tub-assembly')
        pose=read('tub-placement')
        omit=read('datums-space')['replaced']+[k[3:] for k in data]
        script+='const cabinPose='+compact(pose)+',cabinKeys=new Set('+compact(assembly)+'),cabinOmit=new Set('+compact(omit)+');\n'
    if title=='transmission':
        contact=json.loads((here/'transmission-contact.json').read_text())
        script+='const forkContact='+compact(contact)+';\n'
    if title=='carrier':
        trial=json.loads((here/'carrier-space.json').read_text())
        rim=next(p for p in trial['probes'] if p['y']==110)
        script+='const carrierTravel='+compact(dict(dx=trial['trial_shift_x'],gap=rim['revised_gap']))+';\n'
    if title in ('hungexhaust','pumphardware'):
        check='hanger-check' if title=='hungexhaust' else 'pump-fitting-check'
        mapping=json.loads((here/(check+'.json')).read_text())['replacements']
        script+='const '+title+'Originals='+compact(list(mapping.values()))+';\n'
    if title=='fuelloop':
        report=json.loads((here/'loop-check.json').read_text())
        script+='const fuelPose='+compact({k:report[k] for k in ['removed','regulator']})+';\n'
    if title=='induction':
        script+='const jetPose='+compact(json.loads((here/'intake-check.json').read_text())['poses'])+';\n'
    if title=='heatguides':
        fit=json.loads((here/'branch-check.json').read_text())
        script+='const guidePose='+compact({h:d['shift_mm'] for h,d in fit.items()})+';\n'
    if title=='rearconnections':
        script+='const shiftMotion='+compact(json.loads((here/'shift-motion.json').read_text()))+';\n'
    if title=='supportdetails':
        check=json.loads((here/'supports-check.json').read_text())
        script+='const supportSet='+compact({k:check[k] for k in ('omitted','engine','gearbox')})+';\n'
    if title=='wipersweep':
        script+='const bladeMotion='+compact(json.loads((here/'blade-motion.json').read_text()))+';\n'
    if title=='cowlservices':
        script+='const wiperMotion='+compact(json.loads((here/'wipe-motion.json').read_text()))+';\n'
    if title=='lampmount':
        script+='const lampMotion='+compact(json.loads((here/'lamp-motion.json').read_text()))+';\n'
    if title=='hingetrace':
        script+='const traceMotion='+compact(json.loads((here/'trace-motion.json').read_text()))+';\n'
    if title=='release':
        script+='const hoodMotion='+compact(json.loads((here/'hood-motion.json').read_text()))+';\n'
    (root/'viewer'/(title+'.js')).write_text(script,encoding='utf8')

if __name__=='__main__':
    publish('cooler')
    publish('cooling')
    publish('carrier')
    publish('transmission')
    publish('datums')
    publish('tub')
    publish('strut')
    publish('skins')
    publish('returns')
    publish('arches')
    publish('shimkit')
    publish('wheelends')
    publish('arms')
    publish('mounts')
    publish('axlepivots')
    publish('outermounts')
    publish('crownends')
    publish('rearbrakes')
    publish('rearcalipers')
    publish('rimtrial')
    publish('brakeshields')
    publish('brakecontrols')
    publish('parkingcables')
    publish('handrelease')
    publish('brakehydraulics')
    publish('brakecircuit')
    publish('koni')
    publish('rearhardware')
    publish('rearsway')
    publish('gutter')
    publish('hooddetail')
    publish('release')
    publish('nosepanel')
    publish('frontbay')
    publish('lampmount')
    publish('sparefit')
    publish('fueltank')
    publish('cowlservices')
    publish('wipersweep')
    publish('frontcircuits')
    publish('supportdetails')
    publish('engineservices')
    publish('gaexhaust')
    publish('rearconnections')
    publish('hungexhaust')
    publish('pumphardware')
    publish('dashseal')
    publish('fuelrails')
    publish('injection')
    publish('heatguides')
    publish('heaterflow')
    publish('induction')
    publish('throttle')
    publish('fuelloop')
    publish('airbox')
    publish('aircontrols')
    publish('ignition')
    publish('plugleads')
    publish('vacuumunits')
    publish('vacuumlines')
    publish('plugseats')
    publish('sparkplugs')
    publish('oilfiller')
    publish('vaporcontrol')
    publish('breatherpad')
    publish('breatherintake')
    publish('bankcore')
    publish('bankheads')
    publish('bankintake')
    publish('bankexhaust')
    publish('bankcylinders')
    publish('portjoints')
    publish('heatshell')
    publish('portsection')
    publish('pivotbox')
    publish('clipset')
    publish('tubesection')
    publish('railbox')
    publish('railarms')
    publish('linkgear')
    for k in ('inclinedcase','inclinedgear','inclinedtubes','inclinedheads'):publish(k)
    for k in ('gridcase','gridbarrels','gridheads','headfix'):publish(k)
    publish('portheads')
    publish('shaftbench')
    publish('pressedbox')
    publish('cuparms')
    publish('rimheads')
    publish('boxcable')
    publish('cyclecam')
    publish('bankcooling')
    publish('bankrods')
    publish('bankleads')
    publish('bankfuel')
    publish('hingetrace')
    publish('boge')
