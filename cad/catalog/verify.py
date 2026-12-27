"""Audit every published catalog study without requiring FreeCAD or a network."""
from records import *
from xml.etree import ElementTree
from itertools import combinations
from math import pi, isclose, sqrt, atan2, cos
import zipfile, zlib, base64

expected=register()
progress=read(root/'bom/progress.json')
lines=(root/'viewer/pet.js').read_text(encoding='utf8').splitlines()
trays=json.loads(lines[0].removeprefix('const petTrays=')[:-1])
meta,data=[json.loads(l.split('push(...')[1][:-2]) for l in lines[1:]]
assert len(meta)==len(data)==len(expected)==len({r['number'] for r in meta})
index=(here/'index.md').read_text(encoding='utf8')
lamp_test=read(here/'lamp-check.json')
assert set(lamp_test)=={'L','R'}
for hand,entries in lamp_test.items():
    assert [abs(t['center'][1]) for t in entries]==[461,551,609,609,771]
    assert [t['key'] for t in entries]==['PET90063112790','PET90063110390','PET90063112890','PET99963111590','PET90063112790']
    for t in entries:
        s=expected[t['key']]['dimensions']
        assert (hand=='L')==(t['center'][1]<0)
        assert t['caseGap']>0 and t['lensGap']>0
        assert isclose(t['insertionRadial'],(t['aperture']-s['diameter'])/2)
        assert (t['insertionOverlap']>0)==(t['insertionRadial']<0)
    assert sum(t['insertionOverlap']>0 for t in entries)==4
clip_test=read(here/'clip-check.json')
clips=clip_test['grooves'].copy()
assert set(clip_test['headlampAlternatives'])=={k for k,t in expected.items() if t['dimensions'].get('groove')==8}
seat=expected['PET90011600701']['dimensions']
assert set(clip_test['headlamp'])=={'L05L','L05R','L06L','L06R'}
for pin,t in clip_test['headlamp'].items():
    assert t['bush']==('L09' if '05' in pin else 'L08')+pin[-1]
    assert t['pinOD']==7.9 and t['bushBore']==8 and t['overhang']==(1.5 if '05' in pin else 1.)
    assert isclose(t['shaftShortfall'],seat['shaftMin']-t['pinOD'])
    assert isclose(t['landShortfallBeforeWasher'],seat['grooveWidth']+seat['endLand']-t['overhang'])
members={}
occurrences=set()
for title in trays:
    details=read(here/(title+'.json'))
    assert set(details)=={k for k,r in expected.items() if r['group']==title}
    with zipfile.ZipFile(here/(title+'.FCStd')) as doc:
        assert doc.testzip() is None
        nodes=ElementTree.fromstring(doc.read('Document.xml')).findall('./Objects/Object')
        feature_names={k+role for k,r in details.items() for role in r.get('components',[''])}
        assert {node.get('name') for node in nodes if node.get('type')=='Part::Feature'}==feature_names
    products=re.findall(rb" = PRODUCT\(\s*'([^']*)'",(here/(title+'.step')).read_bytes())
    labels=[(k+'  '+role).encode() for k,r in details.items() for role in r.get('components',[r['name']])]
    assert products==([title.encode()] if len(labels)>1 else [])+labels
    for a,b in combinations(details.values(),2):
        assert any(min(ah, bh)+5.99<max(al, bl) for al,ah,bl,bh in zip(a['lo'],a['hi'],b['lo'],b['hi']))
    members.update(details)
for o,blob in zip(meta,data):
    k=o['key']
    r=members.pop(k)
    assert all(r[n]==val for n,val in expected[k].items())
    assert r['group']==o['tray'] and o['group']==trays[o['tray']][0]
    assert o['category']=='image reference CAD' and not o['base'] and o['name']==r['name']
    assert r['number']==o['number'] and o['row']==r['rows'][0] and o['occurrences']==r['rows']
    drilled=o['tray'] in ('MainSets','MainJournals')
    max_volume,max_center=(.08,.0002) if o['tray']=='RearBearing' else (.03,.000025) if drilled else (.001,.00001)
    if k=='PET90133280600':
        # Helical slot intersections change the quadrature on reimport.
        assert r['difference']==[0,0]
        max_volume,max_center=.005,.00002
    assert r['volume']>0 and 0<=r['exchange'][0]<max_volume
    assert 0<=r['exchange'][1]<max_center
    for rid in r['rows']:
        assert rid not in occurrences and rows[rid]['number']==o['number']
        occurrences.add(rid)
        p=progress[rid]
        assert p['state']=='Study' and k in p['note'] and p['path']=='cad/catalog/'+o['tray']+'.step'
        assert f'[{rid}]({pet}#page={int(rid[1:4])})' in index
    d=r['dimensions']
    if o['tray']=='HexBolts':
        f=d['flats']
        extent=[2*f/sqrt(3),d['height']+d['length'],f]
    elif o['tray'] in ('SplitRings','WaveRings'):
        extent=[d['outside']]*2+[d['height']]
        angle=1-d.get('gapDegrees',0)/360
        assert 0<d['thickness']<d['height'] and d['nominal']<d['bore']<d['outside']
        assert isclose(r['volume'],pi*(d['outside']**2-d['bore']**2)*d['thickness']*angle/4,rel_tol=1.e-4)
    elif o['tray']=='RearSupport':
        extent=[2*d['flange'],d['length'],d['flat']+d['flange']]
        assert d['bore']==16 and r['checks']['split']==[.273333,.566667]
        for side in 'LR':
            contact=r['checks'][side]
            assert contact['shoulder']==.2
            assert contact['contact']==dict(Bar=0,Bow=0,Base=0,Bolt1=5.49445,Bolt2=5.49445)
    elif o['tray']=='RearBearing':
        extent=[d['outside']]*2+[d['width']]
        assert [d['bore'],*extent]==[42,75,75,37] and d['rows']==2
        assert r['difference']=={'CageA':[0,0],'CageB':[0,0]}
        assert r['bearingFaces']==o['bearingFaces'] and sum(o['bearingFaces'])==o['faces']
        assert len(r['bearingFaces'])==11 and min(r['bearingFaces'])>0
        assert r['components']==['Outer']+[name+x for name in ('Inner','Seal','Shield','Cage') for x in 'AB']+[
            'Ball'+x+f'{i+1:02d}' for x in 'AB' for i in range(d['perRow'])]
        for bank in 'AB':
            chk=r['stepCheck'][bank]
            assert chk['count']==d['perRow'] and chk['maxRaceGap']<1.e-5
            assert isclose(chk['minimumPocket'],d['pocketGap'],abs_tol=1.e-5)
            assert max(chk['sealContacts'])<1.e-5 and min(chk['clearances'])>.01
    elif o['tray']=='AxleHardware':
        if 'drive' in d:
            assert r['checks']==dict(points=12,profileSamples=20)
            extent=[d['head'],d['length']+d['height'],d['head']]
        else:
            assert r['checks']==dict(slots=6,leadSamples=27)
            extent=[2*d['flats']/sqrt(3),d['flats'],d['height']]
    elif o['tray']=='LocatingPins':
        D=d['diameter']
        L=d['length']
        c=r['checks']
        assert D in c['diameters']
        if 'slot' in d:
            assert isclose(c['gap'],d['slot']) and c['radialClosure']==.2
            assert c['diameters']==[2.8,4.4] and d['slot']>pi*(D-d['hole'])
            extent=[D/2+sqrt((D/2)**2-(d['slot']/2)**2),D,L]
        elif 'crown' in d:
            assert c['land']==L
            extent=[D,D,L+2*(d['crown']-sqrt(d['crown']**2-D**2/4))]
        elif 'head' in d:
            assert c['diameters']==[3.5,5,7.5] and c['underhead']==10
            extent=[d['head']]*2+[L+d['rise']]
        else:
            extent=[D,D,L]
            assert isclose(r['volume'],pi*(D**2*L/4-D*d['lead']**2+2*d['lead']**3/3))
    elif o['tray']=='MainSets':
        chk=r['stepCheck']
        assert chk['splitOverlap']==0 and chk['shells']==5
        assert r['components']==['Main1','Main2','Main2B','Main3','Main4']
        assert set(r['difference'])==set(r['components']) and max(max(a) for a in r['difference'].values())<1.e-6
        assert r['bearingFaces']==o['bearingFaces'] and len(o['bearingFaces'])==5
        assert sum(o['bearingFaces'])==o['faces'] and min(o['bearingFaces'])>0
        assert d['numbers']==list(main_numbers[main_kits.index(k[3:])])
        assert chk['grades']==[60-d['undersize']]*3+[40-d['undersize']]
        extent=[322,78,26.1]
    elif o['tray'] in ('MainJournals','RodShells'):
        main=o['tray']=='MainJournals'
        D=d.get('flange',d['housing'])
        assert r['checks']['minimumWall']>1.36
        assert isclose(r['checks']['diametral'],.09 if main else .06)
        if main:assert max(r['difference'])<1.e-6
        extent=[D+d.get('tabHeight',0),D/2 if d['split'] else D,d['width']]
    elif o['tray']=='CompressionRings':
        D=d['outside']
        extent=[D/2+sqrt((D/2)**2-(d['gap']/2)**2),D,d['height']]
        assert r['measuredGap']==d['gap'] and d['taperMinutes']==30
    elif o['tray'] in ('OilControl','RingPack'):
        chk=r['stepCheck']
        assert r['bearingFaces']==o['bearingFaces'] and sum(o['bearingFaces'])==o['faces']
        assert min(o['bearingFaces'])>0 and len(o['bearingFaces'])==len(r['components'])
        if o['tray']=='RingPack':
            assert d['contents']==list(ring_lines[93])
            assert len(chk)==4 and len(r['components'])==20
            assert all(t['Top']==t['Second']==.4 and t['waves']==48 for t in chk)
            extent=[d['standPitch']+93]*2+[d['levels'][0]+2]
        else:
            if d['form']=='712':
                assert len(r['components'])==3 and chk['waves']==d['waves']
                assert max(map(abs,chk['railContacts']))<1.e-5
            else:
                assert len(r['components'])==2 and chk['slots']==24
                assert isclose(chk['gap'],d['gap']) and max(chk['coilOverlap'],chk['coilGap'])<1.e-5
            D=d['outside']
            extent=[D if d['form']=='712' else D/2+sqrt((D/2)**2-(d['gap']/2)**2),D,d['height']]
    elif o['tray']=='ClevisForks':
        if 'clipRadius' in d:
            extent=[2*(d['clipRadius']+d['stock']),d['height'],d['overall']]
            assert isclose(d['arm']+d['strap']/2,d['overall'])
        else:
            extent=[d['body'],d['body'],d['apex']-d['slot']/2/sqrt(3)]
            g=r['checks']['gauges']
            assert max(g[::2])<1.e-5 and min(g[1::2])>1 and r['checks']['leadSamples']==59
    elif o['tray']=='WoodruffKeys':
        radius=d['cutter']/2
        half=sqrt(d['height']*(2*radius-d['height']))
        offset=radius-d['height']
        extent=[2*half,d['width'],d['height']]
        assert abs(2*half-d['chord'])<.005 and abs(radius-r['stepRadius'])<1.e-6
        assert isclose(r['volume'],d['width']*(radius**2*atan2(half,offset)-half*offset))
        assert isclose(d['shaftDepth']+d['hubDepth']-d['height'],.2,abs_tol=1.e-5)
    elif o['tray']=='HoseStock':
        extent=[d['outside']]*2+[d['sample']]
        assert r['stepDiameters']==[d['bore'],d['outside']]
        assert isclose(r['volume'],pi*d['sample']*d['wall']*(d['bore']+d['wall']))
    elif o['tray']=='MatStock':
        extent=[d['length'],d['width'],d['height']]
        assert len(r['rows'])==12 and extent==[1000,500,2.6]
        assert d['replacementHeight']==2.3 and isclose(r['volume'],1300000)
    elif o['tray']=='ServiceRubber':
        assert d['bore'] in r['gauges']
        if 'length' in d:
            extent=[d['length'],d['width'],d['height']]
            assert isclose(r['volume'],(d['length']*d['width']-pi*d['bore']**2/4)*d['height'])
        else:
            extent=[d['outside']]*2+[d['height']]
            assert r['gauges']==[d['bore'],d['outside']]
            assert 0<d['edge']<d['height']/4
    elif o['tray']=='RadialSeals' and d['profile']=='G':
        extent=[d['outside']]*2+[d['height']]
        assert r['components']==['Lip','Insert'] and k=='PETPCG20130100'
        assert r['bearingFaces']==o['bearingFaces'] and len(o['bearingFaces'])==2
        assert sum(o['bearingFaces'])==o['faces'] and min(o['bearingFaces'])>0
        assert r['stepCheck']['lands']==5 and r['audit']['grooves']==4
        pairs=r['stepCheck']['pairs']
        assert len(pairs)==3 and max(abs(t[1]) for t in pairs)<1.e-6
        assert max(t[0] for t in pairs[:2])<1.e-5 and isclose(pairs[2][0],1.09)
    elif o['tray']=='RadialSeals':
        extent=[d['outside']]*2+[d['height']]
        assert r['components']==['Lip','Insert','Spring']
        assert len(o['bearingFaces'])==3 and min(o['bearingFaces'])>0
        assert r['bearingFaces']==o['bearingFaces'] and sum(o['bearingFaces'])==o['faces']
        chk=r['stepCheck']
        assert chk['dust']==(d['profile']=='AS')==(k=='PET477405641')
        pairs=chk['pairs']
        assert len(pairs)==6 and max(abs(t[1]) for t in pairs)<1.e-5
        assert max(t[0] for t in pairs[:3])<1.e-5 and min(t[0] for t in pairs[3:])>.1
        assert isclose(pairs[4][0],(r['audit']['springPitchDiameter']-r['audit']['springOD']-d['bore'])/2,abs_tol=1.e-5)
    elif o['tray']=='GeneratorBearings':
        n=d['count']
        assert r['components']==['Inner','Outer','Front','Back','Upper','Lower']+[
            t+'%02d'%i for t in ('Rivet','Ball') for i in range(1,n+1)]
        assert r['bearingFaces']==o['bearingFaces'] and sum(o['bearingFaces'])==o['faces']
        assert len(o['bearingFaces'])==8 and min(o['bearingFaces'])>0
        chk=r['stepCheck']
        assert chk['balls']==n and chk['maxRaceGap']<.00001
        assert min(chk['cageToRings']+[chk['cageToSeal'],chk['rivetToBall'],chk['neighbor']])>.01
        for lim in ('minPocket','maxPocket'):assert abs(chk[lim]-d['pocketGap'])<1.e-5
        assert abs(r['volume']*.00785-d['referenceGrams'])<.05*d['referenceGrams']
        extent=[d['outside']]*2+[d['width']]
    elif o['tray']=='CarrierBearings':
        assert r['components']==['Cone','Cup','Cage']+['Roller%02d'%i for i in range(1,24)]
        assert r['bearingFaces']==o['bearingFaces'] and sum(o['bearingFaces'])==o['faces']
        assert len(o['bearingFaces'])==4 and min(o['bearingFaces'])>0
        chk=r['stepCheck']
        assert chk['rollers']==d['count']==23 and chk['maxRaceGap']<.00001
        assert min(chk['cageRingGaps'])>.015 and min(chk['minPocket'],chk['minNeighbor'])>.02
        assert d['metric']==[50,80,20,15.5,20] and .35<r['volume']*7.85e-6<.45
        extent=[80,80,22.5]
    elif o['tray']=='ToothedWashers':
        di,od,t,n=(d[x] for x in ('bore','outside','thickness','teeth'))
        band,tip=(od/2,di/2) if d['form']=='J' else (di/2,od/2)
        rc=tip+(band-tip)*d['rFraction']
        wall=t*sqrt(2) if d['cone'] else t
        ideal=pi*wall*(abs(rc**2-band**2)+d['fill']*abs(tip**2-rc**2))
        assert isclose(r['volume'],ideal,rel_tol=.00001) and r['checkedTeeth']==n
        if d['cone']:
            assert n==14 and d['cone']==90
            extent=[od,od*cos((1-d['fill'])*pi/n),(od-di)/2+wall+d['tipRise']/2]
        else:
            assert n==8 and d['tipRise']==t
            extent=[od,od,2*t]
    elif o['tray']=='FormedWashers':
        h,t,a,b=d['height'],d['thickness'],d['bore']/2,d['outside']/2
        extent=[2*b,2*b,h]
        assert isclose(h,(d['low']+d['high'])/2) and r['sections']==48
        if d['form']=='A':
            # Integrate the vertical separation of the cylindrical skins
            # on two projected disks, subtracting the central aperture.
            from math import sin,cos
            c=(b*b+(h-t)**2)/(2*(h-t))
            def disk_volume(rad):
                delta=pi/512
                total=0
                for i in range(256):
                    angle=(i+.5)*delta
                    x2=(rad*sin(angle))**2
                    total+=(rad*cos(angle))**2*(sqrt((c+t)**2-x2)-sqrt(c*c-x2))
                return total*4*delta
            volume=disk_volume(b)-disk_volume(a)
            assert d['waves']==0
        else:
            assert d['form']=='B' and d['waves']==3
            volume=pi*(b*b-a*a)*t
        assert isclose(volume,r['volume'],rel_tol=.00002)
    elif o['tray']=='RoadLamps':
        zones=o['lampFaces']
        assert len(zones)==4 and sum(zones)==o['faces'] and min(zones)>0
        kind=d['series']
        assert d['length']-d['rear']=={'F2':49.5,'H1':44,'H3':32,'H4':55,'R2':46}[kind]
        assert d['lightCenter']=={'F2':30,'H1':27.5,'H3':18,'H4':28.5,'R2':28.5}[kind]
        if kind=='H3':
            assert d['wireLength']==110 and d['flange']==22.2
            relief=(11.1**2+10.4**2-2.5**2)/(2*10.4)
            extent=[42.45,32+7.95+7+7+19+1.3,relief+sqrt(11.1**2-2.075**2)]
        elif kind=='R2':
            flange=d['flange']/2
            extent=[2*sqrt(flange**2-1.83**2+.75**2),75,flange+sqrt(flange**2-1.45**2)]
        elif kind=='H4':
            assert d['lightCenter']-d['driveSpan']-d['gap']==22.3
            extent=[43,82,21.5+25.9]
        else:
            width=d.get('flange',d['diameter'])
            extent=[width,d['length'],width]
    elif o['tray']=='SignalLamps':
        zones=o['lampFaces']
        assert len(zones)==4 and sum(zones)==o['faces'] and min(zones[0],zones[2],zones[3])>0
        if d['base']=='W2x4.6d':
            assert d['wire']==.3 and d['pressWidth']==4.6 and d['pressThickness']<2 and d['cec']=='2721'
            extent=[5,19.1,5]
        elif d['base']=='SV8.5-8':
            assert d['length']==41 and d['capDiameter']==8.5
            extent=[d['diameter'],d['length'],d['diameter']]
        else:
            assert zones[1]>0 and (d['contacts']==2)==(d['stagger']>0)==bool(d['secondary'])
            assert d['length']-d['reference']=={'P21W':45,'P21/5W':45,'32/3 CP':43.3,'T4W':21.5,'R5W':30}[d['series']]
            assert d['capLength']+d['solder']<d['reference']+d['lightCenter']<d['length']-d['wall']
            w=max(d['diameter'],d['lipDiameter'])
            extent=[max(w,d['capDiameter']+2*d['pinProjection']),d['length'],w]
    elif o['tray']=='Cotters':
        c,b,g,l,a=[d[k] for k in ('eyeWidth','eyeLength','gap','length','extension')]
        wire=(d['shank']-g)/2
        eye=c/2-wire
        assert d['shank']<d['hole']<c
        extent=[c,b+l+a,2*wire]
        h=b-c/2
        rho=(h*h+(g/2)**2-eye**2)/(2*eye-g)
        angle=atan2(h,rho+g/2)
        length=2*l+a+2*angle*(rho+eye)+pi*eye+4*wire/3
        assert isclose(r['volume'],length*pi*wire*wire/2,rel_tol=1.e-6)
    elif o['tray']=='Retainers':
        c=clips.pop(k)
        height=r['hi'][1]-r['lo'][1]
        extent=[d['outside'],height,d['thickness']]
        assert .86*d['outside']<height<.94*d['outside']
        assert d['throat']<d['groove']<d['shaftMin']<d['shaftMax']<d['outside']
        assert isclose(c['axialPlay'],d['grooveWidth']-d['thickness'])
        assert isclose(c['entryInterference'],d['groove']-d['throat'])
        assert isclose(c['massGrams'],r['volume']*.00785,abs_tol=.000001)
        assert isclose(c['massGrams'],d['referenceGrams'],rel_tol=.03)
    elif o['tray'] in ('PanelScrews','TrimScrews'):
        # Intersect the nearest diagonal of the tapered cross with the sphere.
        # The recess removes the pole so the actual height is smaller than k.
        rf,m,p,l,y=d['crown'],d['mouth'],d['pitch'],d['length'],d['lead']
        if o['tray']=='TrimScrews':
            assert d['angle']==80 and d['black']==(k in ('PET90014510401','PETN0140875'))
            assert isclose(d['rise'],rf-sqrt(rf**2-(d['head']/2)**2))
            assert isclose(d['height'],d['rise']+d['seatDepth'])
            assert isclose(l,d['threadLength']+d['seatDepth'])
            l=d['threadLength']
        assert (d['form']=='BZ')==(0<d['pilot']<d['minor'])
        assert d['minor']<d['major']<d['head'] and d['gauge']<d['height']
        sag=0
        for _ in range(6):
            t=.105*m+.05*(rf-sqrt(rf*rf-(m/2)**2)-sag)
            sag=rf-sqrt(rf*rf-(2.55*t)**2/2)
        extent=[d['head'],l+d['height']-sag,d['head']]
        assert r['leadSamples']==sum(y+.05*p<=.46*p+p*i/8<=l-1.05*p for i in range(1,128))
        assert r['leadSamples']>=8
    elif o['tray'] in ('EngineStuds','RepairStuds'):
        a,b=d['tap'],d['nutEnd']
        D=a['diameter']
        assert d['threadLengthsEstimated'] and r['profileSamples']==40
        assert (D>b['diameter'])==(o['tray']=='RepairStuds')
        assert d['length']-a['length']-b['length']>=2
        for t in (a,b):
            p={6:1,8:1.25,10:1.5,12:1.5,14:1.5}[t['diameter']]
            assert p==t['pitch'] and t['length']>5*p
            assert isclose(t['diameter']-t['major'],{1:.026,1.25:.028,1.5:.032}[p])
        extent=[D,d['length'],D]
    elif o['tray']=='MachineScrews':
        D,p=d['diameter'],d['pitch']
        assert d['major']=={3:2.98,4:3.978,5:4.976,6:5.974}[D]
        assert p=={3:.5,4:.7,5:.8,6:1}[D]
        assert r['profileSamples']==20
        if d['standard']=='DIN84' and d['length']!=15:
            grams={(4,6):1.17,(4,8):1.33,(4,10):1.47,(4,12):1.63,(5,10):2.55,(6,10):3.92,(6,30):7.45}
            assert isclose(r['volume']*.00785,grams[D,d['length']],rel_tol=.025)
        sag=0
        if d['standard']=='DIN7985':
            rf,m=d['crown'],d['mouth']
            assert d['drive']=={3:1,4:2,5:2,6:3}[D]
            for _ in range(6):
                t=.105*m+.05*(rf-sqrt(rf*rf-(m/2)**2)-sag)
                sag=rf-sqrt(rf*rf-(2.55*t)**2/2)
        else:
            assert d['standard'] in ('DIN84','DIN85') and 0<d['depth']<d['height']
        extent=[d['head'],d['length']+d['height']-sag,d['head']]
    elif o['tray'] in ('HexNuts','DriveNuts'):
        f=d['flats']
        extent=[2*f/sqrt(3),f,d['height']]
        assert isclose(d['minor'],d['diameter']-1.082531755*d['pitch'],abs_tol=1e-8)
        assert r['leadSamples']==sum(1 for n in range(8,96) if 1.55*d['pitch']<=d['pitch']*(n/8-1.22)<=d['height']-1.05*d['pitch'])
    elif o['tray']=='SocketHeads':
        extent=[d['head'],d['diameter']+d['length'],d['head']]
        assert d['depth']+d['flats']*.28<d['diameter']
    elif o['tray']=='Pins':
        dia=d['diameter']
        if d['form']=='ball':
            extent=[dia]*3
            assert isclose(r['volume'],pi*dia**3/6)
        elif d['form']=='coil':
            extent=[d['outside'],d['length'],d['outside']]
            assert k=='PET90030900200' and 6.18<=d['outside']<=6.4
        elif d['form']=='split':
            od=d['outside']
            gap=pi*(od-dia)+.08*dia
            extent=[od,d['length'],(od+sqrt(od*od-gap*gap))/2]
            assert od-2*d['wall']<dia<od
        else:extent=[dia,d['length'],dia]
    elif o['tray'] in ('ORings','KitRings'):
        t=d['section']
        extent=[d['bore']+2*t]*2+[t]
        assert isclose(r['volume'],pi**2*(d['bore']+t)*t*t/4)
    elif o['tray']=='ShaftSeals':
        extent=[d['outside']]*2+[d['height']]
        assert d['dust']==(k=='PET021105247A') and d['outside']-d['bore']==20
    elif o['tray'] in ('SealRings','Washers','WideWashers', 'EndFloat','CarrierRings','CylinderRings'):
        extent=[d['outside']]*2+[d['height']]
        assert isclose(r['volume'],pi*(d['outside']**2-d['bore']**2)*d['height']/4)
    else:raise ValueError(o['tray'])
    for i,length in enumerate(extent):
        assert abs(r['hi'][i]-r['lo'][i]-length)<1e-5
        assert abs(o['span'][i]-length)<.05 and abs(o['lo'][i]-r['lo'][i])<.025
    raw=zlib.decompress(base64.b64decode(blob,validate=True))
    assert len(raw)==6*o['count']+o['faces']*(12 if o['wide'] else 6)
    assert max(memoryview(raw)[o['count']*6:].cast('I' if o['wide'] else 'H'))<o['count']
axle=read(here/'axle-check.json')
assert set(axle)=={'L','R'}
for trial in axle.values():
    assert trial['hubDiameter']==42
    assert len(trial['clampAreas'])==9 and min(trial['clampAreas'].values())>1
    contacts=trial['contacts']
    assert len(contacts)==9 and all(volume==0 for gap,volume in contacts.values())
    for k in ('Outer-WESeat','Outer-WEPlate'):assert contacts[k][0]==0
    for k in ('InnerA-RearHub','InnerB-RearHub','InnerB-RearStub'):assert contacts[k][0]==0
    for k in ('SealA-WEPlate','SealB-WESeat'):assert contacts[k][0]==.32
    nut=trial['nut']
    assert all(nut[key]==0 for key in ('pinOverlap','gaugeOverlap','threadOverlap','washerOverlap',
                                       'boreOverlap','installedGaugeOverlap'))
    assert nut['slotFloor']==743.4 and nut['pinAxis']==747 and nut['washer']==733.4
    assert [nut[k] for k in ('floorMargin','sideMargin','topMargin','stubBeyondNut')]==[1.6,.25,.4,5.1]
    witness=nut['threadWitness']
    assert 0<witness['minAxialGap']<.03
    for part in ['male','female']:
        spans=witness[part]
        # The first interval can start on the probe boundary or the entry
        # chamfer. Only compare starts of turns beyond that interruption.
        assert len(spans)>=5 and all(abs(b[0]-a[0]-1.5)<.001 for a,b in zip(spans[1:],spans[2:]))
        assert all(.69<b-a<.75 for a,b in spans[1:-1])
    assert set(trial['cv'])=={end+str(j) for end in ('In','Out') for j in range(1,5)}
    for joint in trial['cv'].values():
        assert joint['bore']==[8.56,8.6,8.6,8.16] and joint['stack']==36.9
        assert joint['reach']==[8.1,11.1] and joint['radial']==.094
        assert joint['neckOverlap']==joint['installedSeatGap']==0
        assert isclose(joint['headArea'],pi*(6.5**2-4.6**2),abs_tol=.00001)
adjusters=read(here/'adjuster-check.json')
assert set(adjusters)=={i+j+k for i in 'IE' for j in 'AB' for k in 'RL'}
for tag,t in adjusters.items():
    assert t['adjuster']==10 and t['oldBore']==10.12 and t['center'][2]==219
    assert t['center'][1]==(345.7 if tag[-1]=='R' else -345.7)
    assert isclose(t['minimumOverlap'],pi*(4.95**2-4.4**2)*6.4,abs_tol=.00001)
loc=read(here/'locating-check.json')
assert loc['plate']['landOverhang']==12.7 and loc['plate']['thickness']==37.3
assert min(abs(d-10) for d in loc['plate']['axialDiameters'])>1
assert len(loc['bearing'])==5 and all(q==dict(original=[4.8],kit=[4]) for q in loc['bearing'].values())
plain=read(here/'plain-check.json')
assert plain['originalThrust']==20 and set(plain['rods'])=={'RF','RA','LF','LA'}
assert all(r==dict(eye=54,oldShell=53.94,target=52.8,bush=24.08,pin=24,excess=1.2) for r in plain['rods'].values())
assert set(plain['kitTrials'])=={'PET'+k for k in main_kits}
assert set(plain['repair'])=={'PET'+k for k in rod_numbers}
for k,r in plain['repair'].items():
    assert isclose(r['radialOnStandard'],.03-expected[k]['dimensions']['undersize']/2)
for k,trials in plain['kitTrials'].items():
    assert set(trials)==set(plain['mains'])=={'Main1','Main2','Main2B','Main3','Main4'}
    assert all(isclose(c,.045-expected[k]['dimensions']['undersize']/2) for c in trials.values())
for r in plain['mains'].values():
    assert r['GACrank']==r['GACaseL']==r['GACaseR']==0 and isclose(r['oldBore']-r['newBore'],.03)
stack=read(here/'cylinder-check.json')
assert set(stack)=={'RF','RA','LF','LA'}
base=expected['PET021101341A']['dimensions']
upper=expected['PET039101343B']['dimensions']
for code,g in stack.items():
    assert g['caseSeat']==g['bottom']==110 and isclose(g['headSeat']-g['deck'],.10)
    assert g['barrelDelta']==base['height'] and isclose(g['headDelta'],base['height']+upper['height']-.1)
    assert all(v==0 for v in g['trial'].values())
    for key,r1,r2 in [('baseCase',50.13,54.5),('baseBarrel',50,54.5),
                      ('headBarrel',47.3,52.1),('headCasting',47.2,52.3)]:
        assert isclose(g['contactMm2'][key],pi*(r2*r2-r1*r1),abs_tol=.00001)
    for key,face,h in [('baseIntoBarrel','baseBarrel',.14),('headIntoCasting','headCasting',.6)]:
        assert isclose(g['initial'][key],g['contactMm2'][face]*h,abs_tol=.00001)
stud_pairs=read(here/'stud-pairs.json')
assert set(stud_pairs)=={'PETN0145452','PETN0143979'}
for k,checks in stud_pairs.items():
    assert set(checks)=={'tap','nutEnd'}
    for end,t in checks.items():
        s=expected[k]['dimensions'][end]
        n=expected[t['nut']]['dimensions']
        for field in ('diameter','pitch'):assert s[field]==n[field]==t[field]
        assert t['rays']==64 and t['halfPitchHits']==8
        assert isclose(t['minimumNominalRadial'],(s['diameter']-s['major'])/2)
ports=read(here/'stud-ports.json')
assert len(ports)==len({tuple(t['axis']) for t in ports})==8
assert sorted(t['ear'] for t in ports)==['AL','AL','AR','AR','BL','BL','BR','BR']
stud=expected['PETN0143979']['dimensions']
for trial in ports:
    assert trial['tip']==trial['tapStart']+stud['tap']['length']-stud['length']
    assert trial['threadTop']==trial['tip']+stud['nutEnd']['length']
    assert trial['sleeve']==[74,93] and trial['head']==trial['flange']==trial['pipe']==0
    assert isclose(trial['threadRadialGap'],(8.3-stud['tap']['major'])/2)
    hit=trial['ear'][0]=='A' and abs(trial['axis'][1])==269
    assert (trial['circumscribed']>0)==hit and trial['inscribed']==0
    for shape in ('oldHex','reducedHex'):
        assert (trial[shape]>0)==hit
        if hit:
            phase=trial[shape+'Mm3ByDegree']
            assert len(phase)==60 and min(phase)==0 and 0<max(phase)<trial[shape]
for shape in ('oldHex','reducedHex'):
    left,right=[t[shape+'Mm3ByDegree'] for t in ports if t[shape]>0]
    assert max(abs(a-right[-i]) for i,a in enumerate(left))<1.e-5
carrier=read(here/'carrier-check.json')
assert set(carrier)=={k for k,t in expected.items() if t['group']=='CarrierBearings'}
for bearing in carrier.values():
    assert bearing['cageSetback']==.5 and bearing['reversedCageOverlap']>0
    assert set(bearing['trials'])=={'PET'+n for n in ring_options}
    for k,t in bearing['trials'].items():
        d=expected[k]['dimensions']
        assert t['journalGap']==(d['bore']-50)/2==.5
        assert isclose(t['contact'],pi*(31**2-26.02**2),abs_tol=.00001)
        assert isclose(t['ringFace'],pi*(31**2-25.5**2),abs_tol=.00001)
        if k!='PET91533226300':assert isclose(t['bothOrders'],d['height']+.25)
bumper=read(here/'bumper-washers.json')
assert bumper['radial']==.1 and bumper['fillet']==.4 and bumper['wideOnly']>0
assert isclose(bumper['clearanceLift'],.4-sqrt(.4**2-.3**2),abs_tol=1.e-7)
for mode,height in [('free',3.6),('half',3.2),('flat',2.8)]:
    trial=bumper['trials'][mode]
    assert trial['stack']==height and trial['lockBolt']>0
    assert trial['wideBolt']==trial['lockWide']==0
column=read(here/'column-washer.json')
steering=expected['PETN0122391']['dimensions']
assert column['gap']==2 and column['thickness']==steering['thickness']
for name,t in column['trials'].items():
    contact=t['overlap']
    assert contact['HornPad']==0 and contact['MainShaft']>0
    for k in ('Handwheel','WheelNut'):assert (contact[k]>0)==(t['height']>column['gap'])
limit=column['flatAtNut']
assert limit['overlap']>0 and isclose((limit['shaftDiameter']-steering['bore'])/2,limit['radialConflict'])
assert limit['radialConflict']==.28
washers=read(here/'washer-check.json')
assert {'PET'+k for k in washers}=={k for k,t in expected.items() if t['group']=='WideWashers'}
assert sum(map(len,washers.values()))==8
for number,tests in washers.items():
    ws=expected['PET'+number]['dimensions']
    for bolt,t in tests.items():
        b=expected['PET'+bolt]['dimensions']
        gap=(ws['bore']-b.get('major',b.get('diameter')))/2
        rad=b.get('rootRadius',0)
        lift=rad-sqrt(rad**2-(rad-gap)**2) if rad>gap else 0
        assert isclose(t['radial'],gap) and isclose(t['axialLift'],lift,abs_tol=1e-7)
        assert (t['flushMm3']>0)==(lift>0)
pairs=read(here/'machine-check.json')
assert {p['diameter'] for p in pairs.values()}=={4,5,6} and len(pairs)==3
for key,pair in pairs.items():
    s,n=[expected[i]['dimensions'] for i in (key,pair['nut'])]
    for field in ('diameter','pitch'):assert s[field]==n[field]==pair[field]
    assert pair['rays']==64 and pair['halfPitchHits']==8 and pair['probe']==.003
    assert isclose(pair['minimumNominalRadial'],(n['diameter']-s['major'])/2)
    assert pair['minimumNominalRadial']>2*pair['probe']
fixture=read(here/'shaft-check.json')
assert abs(fixture['start_x']-1691)<.001 and abs(fixture['flywheel_x']-1721.1)<.001
assert set(fixture['trials'])=={k for k,v in expected.items() if v['group']=='EndFloat'}
for k,pairs in fixture['trials'].items():
    d=expected[k]['dimensions']
    overlap=pi*(60**2-d['bore']**2)*d['height']/4
    assert all(abs(pairs[key]-overlap)<.001 for key in ('GACrank','GAOffsetCrank'))
    assert pairs['GAMain1']==pairs['GAFlywheel']==0
grooves=read(here/'piston-check.json')
assert set(grooves)=={'RF','LF','RA','LA'}
for group in grooves.values():
    assert [s['key'][3:] for s in group]==list(ring_lines[94])
    for q,limits in zip(group,([.40,.15],[.40,.15],[.15,.15])):
        assert q['sidePlay']==limits and min(limits)>q['upperReference']
        assert q['centerOffset']<1.e-5 and q['pistonOverlap']<1.e-5
        assert q['heights'][0]==expected[q['key']]['dimensions']['height']
        assert all(isclose(q['width']-h,g) for h,g in zip(q['heights'],limits))
forks=read(here/'fork-check.json')
assert set(forks)=={'PET90016600201','PET90016600202'}
for fit in forks.values():
    assert fit['nominal']<1.e-5 and all(5<t<5.1 for t in fit['offset']) and 6.6<fit['rigidPull']<6.8
key_checks=read(here/'key-seats.json')
assert set(key_checks)=={k for k,v in expected.items() if v['group']=='WoodruffKeys'}
for k,test in key_checks.items():
    d=expected[k]['dimensions']
    t=d['shaftDepth']
    assert isclose(test['contactChord'],2*sqrt(t*(d['cutter']-t)))
    assert isclose(test['flatRadius'],test['radius']+d['height']-t)
    lo,hi=test['journal']
    margin=test['contactChord']/2
    assert lo+margin<hi-margin and len(test['trial'])==3
    small=k=='PETN0127082'
    for s,x in zip(test['trial'],(lo+margin,(lo+hi)/2,hi-margin)):
        assert isclose(s['station'],x)
        a=s['overlap']
        assert a['GACrank']==a['GAOffsetCrank']>0 and a['GAMain3']==0
        assert (a['GAFanHub']>0)==small and (a['GATimingPinion']>0)!=small
        assert round(a['GAFanSeal'],2)==(9.71 if small else 0)
        assert round(a['GAMain4'],2)==(0 if small else 280.86)
hose=read(here/'hose-check.json')
assert {s['row'] for s in hose['lengths'].values()}==set(hose_lengths)
with zipfile.ZipFile(here/'HoseLengths.FCStd') as doc:
    assert doc.testzip() is None
    nodes=ElementTree.fromstring(doc.read('Document.xml')).findall('./Objects/Object')
    assert {n.get('name') for n in nodes if n.get('type')=='Part::Cut'}==set(hose['lengths'])
cuts=(here/'HoseLengths.step').read_bytes()
for k,s in hose['lengths'].items():
    rid=s['row']
    assert cut_info(rid).items()<=s.items() and max(s['exchange'])<.001
    assert f"{rid}  {s['stock']}  {s['length']} mm".encode() in cuts
    if rows[rid]['number']:continue
    assert rid not in occurrences and progress[rid]['state']=='Study'
    assert progress[rid]['path']=='cad/catalog/HoseLengths.step' and k in progress[rid]['note']
    occurrences.add(rid)
assert len(hose['routes'])==10
for key,t in hose['routes'].items():
    assert t['cylindricalDiameters'][-1]==t['od']
    assert t['boreIncrease']==(1.24 if key=='RouteTee' else .3 if key in ('RouteBranch','RouteRail','RouteRegulator') else 0)
    assert t['difference']==(-178.4 if key=='VaporLine3' else 0)
    assert isclose(t['developed'],t['reference']+t['difference'])
assert not clips and not members and occurrences=={rid for rid,item in progress.items() if item['path'].startswith('cad/catalog/')}
print(f'Catalog checked {len(meta)} distinct numbers, {len(occurrences)} PET positions and {len(trays)} review groups.')
