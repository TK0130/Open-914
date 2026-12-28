"""Nominal dimensions in mm. Each selection must identify the exact Porsche number."""
from pathlib import Path
import json, re

here=Path(__file__).resolve().parent
root=here.parents[1]
def read(path):
    return json.loads(path.read_text(encoding='utf8'))

def save(path,value):
    path.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n',encoding='utf8',newline='\n')

pet='https://files.porsche.com/f/332100/837641e74f/kat570-usa-914-76-katalog.pdf'
rows={r['id']:r for i in range(10)
      for r in map(json.loads,(root/f'bom/{i}.jsonl').read_text(encoding='utf8').splitlines())
      if r['scope']!='outside'}
def compact(r):
    return r['number'].replace(' ','')
def parts(numbers):
    return [r for r in rows.values() if compact(r) in numbers.split()]

# DIN 931 head dimensions and radius. Retain the earlier across-flats sizes.
# Pitch, flats, height, underhead radius, partial thread length through 125 mm.
hex_data={5:(.8,8,3.5,.2,16),6:(1,10,4,.25,18),8:(1.25,13,5.3,.4,22),
          10:(1.5,17,6.4,.4,26),12:(1.75,19,7.5,.6,30)}
bolts="""N0103732 N0103872 N0103614 N01036113 N0103901 90007412902 N0103455
N01024411 N01024425 N0103465 90007508302 N0102167 N0102056 N0103512 N0102412
90007437501 90007505703 N0102336 90007513603 N0102478 90007501402 90007501403
N01023911 N01023930 N0105003 90008211801 90008202002 90007504002 90007551701
N0102311 90007504202 N0103771 N0103776 90007413502 N0103406 90007507902
N0102754 N0103355 90007503203 90007508702 N01020717 N0102644 N0103404
90007401502 90007401503 N0103475 N0143391 90007519308 90037803009 N0102203
N0102477 N01024718 90007413402 90007515902 90007503502"""
def bolt(r):
    assert r['name']=='Hexagon-head bolt',r
    # A missing line, the 22 mm variant and self-locking hardware stay open.
    if not r['detail'] or r['id']=='P304-33':return
    m=re.fullmatch(r'B?M\s*(\d+)\s*X\s*(?:(1,5) X )?(\d+)(?: X (22))?(?: F .*| Not for .*)?',r['detail'])
    assert m,r
    d,length=int(m[1]),int(m[3])
    pitch,flat,height,radius,b=hex_data[d]
    if m[2]:pitch=1.5
    assert length<=125
    # This is a nominal external envelope. Only report a thread length where printed.
    return dict(diameter=d,length=length,pitch=pitch,flats=flat,height=height,
                rootRadius=radius,threadLength=int(m[4]) if m[4] else None)

# DIN 125 A nominal normal series. No substitution for large or small series.
washer_data={4.3:(9,.8),5.3:(10,1),6.4:(12,1.6),7.4:(14,1.6),8.4:(16,1.6),10.5:(20,2)}
washers="""N01152427 N0115274 90002500809 90002500804 90002500703 90002500203
N0115332 90002503402 90002502802 99915102202 N0116521"""
def washer(r):
    assert r['name']=='Washer',r
    if compact(r)=='N0116521':
        assert r['detail'] in ('7','')
        return dict(bore=7,outside=12,height=1.2,bevel=0)
    if compact(r)=='99915102202':
        assert r['detail']=='20 X 8,4 X 2'
        return dict(bore=8.4,outside=20,height=2,bevel=0)
    match=re.fullmatch(r'([AB] )?(\d+,\d)',r['detail'])
    if not match or match[1]=='B ' or (compact(r)=='N01152427' and match[2]!='6,4'):return
    bore=float(match[2].replace(',','.'))
    outside,height=washer_data[bore]
    return dict(bore=bore,outside=outside,height=height,bevel=0)

o_rings="""99970112440 99970159640 99970159840 99970113550 99970129840
99970108450 99970135940 99970128640 99970135240 99970134340 99970105350 021105279 99970100640"""
def torus(r):
    supplemental={'021105279':(58.6,3),'99970100640':(8,2)}
    if compact(r) in supplemental:
        assert r['name']=='O-ring' and r['detail'] in ('','for Flywheel')
        bore,section=supplemental[compact(r)]
        return dict(bore=bore,section=section)
    if not r['detail'] or r['id']=='P221-20':return
    assert r['name']=='O-ring' or compact(r)=='99970105350'
    dims=[float(a.replace(',','.')) for a in re.findall(r'\d+(?:,\d+)?',r['detail'])]
    assert len(dims)==2 or len(dims)==3 and abs(dims[0]+2*dims[2]-dims[1])<1e-6
    return dict(bore=dims[0],section=dims[-1])

# ID, OD, height. Third value from PET where available, else see README.
flat_sizes={'90110099001':(10,14,1),'90110099500':(10,14,.25),'90110099600':(10,14,.5),
            '021101343E':(93,104,1),'021101343G':(93,104,1.2),
            '90012301130':(22,27,1.5),'90012300830':(14,20,1.5),'90012300500':(12,16,1.5),
            '90012304430':(18,22,1.5),'90012304330':(12,15.5,1.5),'90012306630':(10,16,1),
            'N0138481':(16,22,1.5),'N0138302':(8,12,1),'N0138042':(6,10,1)}
def flat(r):
    assert r['name']=='Sealing ring'
    a,b,h=flat_sizes[compact(r)]
    dims=[float(x.replace(',','.')) for x in re.findall(r'\d+(?:,\d+)?',r['detail'])]
    assert dims==[a,b] or dims==[a,b,h],r
    return dict(bore=a,outside=b,height=h,bevel=0)

def family(title,numbers,parser):
    result={}
    for r in parts(numbers):
        spec=parser(r)
        if not spec:continue
        key='PET'+compact(r)
        item=result.setdefault(key,dict(number=r['number'],group=title,dimensions=spec,rows=[]))
        assert spec==item['dimensions'] and r['number']==item['number'],r
        item['rows'].append(r['id'])
    assert {k[3:] for k in result}==set(numbers.split()),set(numbers.split())-{k[3:] for k in result}
    return result


sockets="""90006700902 90006742901 90006706302 90006705702 90006705703
90006705102 90006711102 90006711101 90006708102 90006710202 90006700802 90006700803"""
def socket(r):
    assert r['name']=='Pan-head screw'
    if r['id']=='P238-30':
        # Repeated without size on this sheet. Sandelplan identifies this exact number.
        assert compact(r)=='90006705702' and not r['detail']
        d,l=8,20
    else:
        m=re.fullmatch(r'M (\d+) X (\d+)',r['detail'])
        assert m,r
        d,l=map(int,m.groups())
    od,af,depth,radius,pitch={5:(8.5,4,2.5,.2,.8),6:(10,5,3,.25,1),
        8:(13,6,4,.4,1.25),10:(16,8,5,.4,1.5)}[d]
    return dict(diameter=d,length=l,head=od,flats=af,depth=depth,rootRadius=radius,pitch=pitch)

pins="""90030900400 90030900300 90030900800 90030900100 90030900200
113101111 N0131971 N0256672 90009501001 90009501901 N0133091"""
def pin(r):
    if compact(r)=='90030900200':
        assert r['detail']=='S 6 X 28' or r['id']=='P281-13'
        return dict(form='coil',diameter=6,length=28,outside=6.29,wall=.62,lead=1.5)
    if not r['detail']:return
    if r['name']=='Ball':
        assert r['detail']=='9 MM'
        return dict(form='ball',diameter=9)
    match=re.fullmatch(r'(?:S )?(\d+(?:,5)?) X (\d+)',r['detail'])
    assert match,r
    d,l=float(match[1].replace(',','.')),int(match[2])
    if d.is_integer():d=int(d)
    if r['name']=='Straight pin':
        return dict(form='dowel',diameter=d,length=l,chamfer={6:.9,8:1.2}[d])
    assert r['name'] in ('Roll pin','Tensioning sleeve')
    # DIN 1481. Midpoint of the free OD limits, before compression into the bore.
    od,wall,lead={3:(3.4,.6,.5),3.5:(3.9,.75,.6),4.5:(5,1,.8),5:(5.5,1,.9),6:(6.55,1.25,1.2)}[d]
    return dict(form='split',diameter=d,length=l,outside=od,wall=wall,lead=lead)

shim_numbers='021105281 021105283 021105285 021105287 021105289 021105291'
def flyshim(r):
    assert r['name']=='Spacer' and r['plate']=='112-00'
    h=float(r['detail'].split(' ')[0].replace(',','.'))
    assert h==dict(zip(shim_numbers.split(),[.30,.32,.34,.36,.38,.24]))[compact(r)]
    return dict(bore=58.6,outside=75.4,height=h)

def crankseal(r):
    assert r['name']=='Sealing ring'
    fan=compact(r)=='021105247A'
    od=62 if fan else 95
    assert r['detail']==f'$ {od} MM'
    return dict(bore=42 if fan else 75,outside=od,height=10,dust=fan)

nut_numbers="""9000760100B 90007602502 90007606402 90007602702 90007600401
90007600402 N0110046 N011004G"""
drive_nuts={
    'N0110106':('M 10',10,1.5,17,8),
    'N10155210':('M 10',10,1.5,17,8),
    '90007801100':('M 8 X 1',8,1,13,6.5),
    '90007800501':('M 14 X 1,5',14,1.5,22,11)}

def drive_nut(r):
    call,d,pitch,flat,height=drive_nuts[compact(r)]
    assert r['name']=='Hexagon nut' and r['detail']==call
    return dict(diameter=d,pitch=pitch,flats=flat,height=height,minor=d-5*3**.5*pitch/8)

def nut(r):
    assert r['name'] in ('Nut','Hexagon nut')
    if r['id']=='P116-17' or not r['detail']:return
    m=re.match(r'M *(\d+)(?: F |$)',r['detail'])
    assert m,r
    d=int(m[1])
    pitch,flat,height={4:(.7,7,3.2),5:(.8,8,4),6:(1,10,5),8:(1.25,13,6.5)}[d]
    return dict(diameter=d,pitch=pitch,flats=flat,height=height,minor=d-5*3**.5*pitch/8)

split_numbers="""N0120042 N0120053 N0120064 90002701402 N0120271 90002701602 90002701603 90002701702"""
wave_numbers="""N0122243 N0122241 N0122252 90002800702 90002800801 N0122411 N0122421 N0122423 N0122301 90002802601"""
def spring(r):
    assert r['name'] in ('Spring washer','Lock ring'),r
    if not r['detail']:return
    m=re.match(r'(?:B )?(\d+)(?:,4)?(?: X (\d+))?(?: |$)',r['detail'])
    assert m,r
    d=int(m[1])
    if compact(r) in split_numbers.split():
        bore,width,t,h={4:(4.1,1.5,.9,1.95),5:(5.1,1.8,1.2,2.6),6:(6.4,2.5,1.6,3.5),
           8:(8.1,3,2,4.35),10:(10.2,3.5,2.2,4.8),12:(12.2,4,2.5,5.45)}[d]
        return dict(nominal=d,bore=bore,outside=bore+2*width,thickness=t,height=h,gapDegrees=6)
    bore,od,t,h={4:(4.3,9,.5,1.5),5:(5.3,11,.5,1.65),6:(6.4,12,.5,1.95),
      8:(8.4,15,.8,2.25),10:(10.5,21,1,3.15),14:(15,28,1.6,4.5)}[d]
    if m[2]:od=int(m[2])
    return dict(nominal=d,bore=bore,outside=od,thickness=t,height=h,waves=3)

# July 1970 DIN 7970, pitch, major, root, pilot, crest, B and BZ leads.
# Head dimensions in the order dk, k, rf, H-recess number, m and gauge depth.
tapping_data={
    2.9:(1.06,2.90,2.18,2.0,.10,2.6,2.1, 5.6,2.20,4.4,1,3.0,1.575),
    3.5:(1.27,3.53,2.64,2.4,.10,3.2,2.5, 6.9,2.60,5.4,2,4.2,1.715),
    3.9:(1.34,3.91,2.92,2.7,.10,3.5,2.7, 7.5,2.80,5.8,2,4.4,1.945),
    4.2:(1.41,4.22,3.10,2.9,.10,3.7,2.8, 8.2,3.05,6.2,2,4.6,2.130),
    4.8:(1.59,4.80,3.58,3.3,.15,4.3,3.2, 9.5,3.55,7.2,2,5.0,2.565),
    5.5:(1.81,5.46,4.17,3.9,.15,5.0,3.6,10.8,3.95,8.2,3,6.5,2.820)}
# Other head series, ambiguous B/BZ assignments and unspecified points stay open.
pan_taps="""90014300702 90007350701 N0139575 N0139754 90014302902 90014307302
90014306302 90014307002 N0139593 90014301601 N0139532 90014305101
90014305802 N0139567 90014304602 90014304601 N0139481 N0139681 N0139705
90014301602 90014303302"""
def tapping(r):
    assert r['name']=='Oval-head sheetmetal screw' or compact(r)=='90014305802',r
    m=re.fullmatch(r'(BZ?) (\d,\d) X (\d+(?:,\d)?)(?: F .*)?',r['detail'])
    assert m,r
    d,l=(float(a.replace(',','.')) for a in m.groups()[1:])
    p,major,minor,pilot,c,y1,y2,head,k,rf,ph,width,depth=tapping_data[d]
    pointed=m[1]=='B'
    return dict(nominal=d,length=l,form=m[1],pitch=p,major=major,minor=minor,
                pilot=0 if pointed else pilot,crest=c,lead=y1 if pointed else y2,
                head=head,height=k,crown=rf,drive=ph,mouth=width,gauge=depth)

# DIN 7983 H. The nominal length ends at the rim plane, excluding the dome.
# Diameter over rim, cone depth limit, crown rise, cross opening.
trim_sizes={2.9:(5.5,1.7,.9,3.4),3.5:(6.8,2.1,1.2,4.6),3.9:(7.5,2.3,1.3,4.7),
            4.2:(8.1,2.5,1.4,4.9),4.8:(9.5,3.,1.5,5.4)}
trim_numbers="""N0140875 90014501601 90014503002 90014504100 90014510401 90014500602
90014502302 90014506202 90014502202 90014506002 90014505000 90014500402"""
def trim_tap(r):
    assert r['name']=='Rais. counters. h. tap. s.' or (compact(r)=='N0140875' and r['id']=='P339-62')
    m=re.fullmatch(r'B (\d,\d) X (\d+)( Black)?(?: F .*)?',r['detail'])
    assert m,r
    d,l=float(m[1].replace(',','.')),int(m[2])
    p,major,minor,_,c,y,_,_,_,_,ph,_,depth=tapping_data[d]
    head,k,f,mouth=trim_sizes[d]
    return dict(nominal=d,length=l,threadLength=l-k,form='B',pitch=p,major=major,
                minor=minor,pilot=0,crest=c,lead=y,head=head,angle=80,seatDepth=k,rise=f,
                height=k+f,crown=((head/2)**2+f*f)/(2*f),drive=ph,mouth=mouth,
                gauge=depth,black=bool(m[3]))

clip_numbers='N0124321 90011600302 90011600309 N0124351 90011600701 N0124391 N0124392'
def e_clip(r):
    assert r['name']=='Lock washer'
    d=float(r['detail'].replace(',','.'))
    a,od,h,width,end,small,large,weight={
        2.3:(1.94,6.30,.60,.64,1.,3,4,.069),
        4.0:(3.34,9.30,.70,.74,1.2,5,7,.158),
        5.0:(4.11,11.30,.70,.74,1.2,6,8,.236),
        8.0:(6.52,16.30,1.,1.05,1.8,9,12,.660)}[d]
    return dict(groove=d,throat=a,outside=od,thickness=h,grooveWidth=width,
                endLand=end,shaftMin=small,shaftMax=large,referenceGrams=weight)

cotters='N0125211 90002101300 N0125151 90002100800 9000210080A 90002101500 90002100202'
def cotter(r):
    assert r['name']=='Cotter pin'
    if not r['detail']:
        assert r['id'] in ('P281-10','P281-11') and compact(r) in ('90002100800','9000210080A')
        d,l=2,15
    else:
        dia,length=r['detail'].split(' X ')
        d,l=float(dia.replace(',','.')),int(length)
    # The old 1.5 and 3 PET designations have their own nominal hole labels.
    shank,width,eye,offset={1.5:(1.35,2.6,3.2,1.875),2:(1.75,3.4,4,1.875),
                            3:(2.8,5.45,6.4,2.4)}[d]
    return dict(hole=d,length=l,shank=shank,eyeWidth=width,eyeLength=eye,
                extension=offset,gap=.02)

# 12 V catalog codes, OSRAM substitutes and R37 cap reference planes.
# Overall, glass diameter, cap length before solder, seat to contact,
# seat to principal filament, transverse filament span, offset key height.
signal_bulbs={
    '90063112990':None,'99963111590':None,
    '90063112790':('RL','P21W','7506','BA15s',52.5,26.5,19,7.5,31.8,6.,0),
    '90063112890':('SL','P21/5W','7528','BAY15d',52.5,26.5,19,7.5,31.8,7.,3.2),
    '90063110490':('G','R5W','5007','BA15s',37.5,16.,19,7.5,19.,4.,0),
    '90063110390':('HL','T4W','3893','BA9s',27.4,8.8,13.1,5.9,15.,3.6,0),
    '90063110690':('K','10W','6411','SV8.5-8',41.,11.,8.,None,None,None,None)}
def signal_lamp(r):
    if compact(r)=='99963111590':
        assert r['name']=='Bulb' and r['detail'].replace(' ','')=='12V,32/3CP'
        return dict(series='32/3 CP',cec='1157',volts=12,base='BAY15d',diameter=26.5,length=50.8,
                    capDiameter=15.24,lipDiameter=16.25,capLength=19.,pinDiameter=2.,
                    pinProjection=.7,stagger=3.2,reference=7.5,lightCenter=31.75,span=7.,
                    solder=1.5,contacts=2,contactPitch=7.5,button=4.75,secondary=[2.8,2.8],wall=.65)
    if compact(r)=='90063112990':
        assert r['name']=='Bulb' and '12 V' in r['detail'] and '1,2 W' in r['detail']
        assert 'W 2 X 4,6 D' in r['detail'] or r['id']=='P377-27'
        return dict(series='1.2W',osram=None,cec='2721',volts=12,base='W2x4.6d',
                    diameter=5.,length=19.1,reference=4.3,lightCenter=10.2,wire=.30,
                    pressWidth=4.6,pressThickness=1.48,capLength=5.95,wall=.32)
    code,series,model,cap,total,d,h,ref,focus,width,stagger=signal_bulbs[compact(r)]
    data=r['detail'].split(' Not for')[0].replace(',','').replace('-','').replace(' ','').replace('W/','/')
    assert r['name'] in ('Bulb','Linolite lamp') and data==code+'12V'+series.lstrip('PRT'),r
    s=dict(series=series,osram=model,volts=12,base=cap,length=total,diameter=d,capLength=h,
           wall=.45 if d<12 else .65)
    if cap=='SV8.5-8':return dict(**s,capDiameter=8.5,tipAngle=82.5)
    small=cap=='BA9s'
    return dict(**s,capDiameter=9.2 if small else 15.05,lipDiameter=9.5 if small else 16.25,
                pinDiameter=1.6 if small else 2.,pinProjection=.7,stagger=stagger,
                reference=ref,lightCenter=focus,span=width,solder=1.6 if small else 1.5,
                contacts=2 if stagger else 1,secondary=[2.8,2.8] if stagger else None)

# Station zero on each flange (BA20s on the forward face of the keys).
# Lengths describe the lamp body. The H3 flexible tail is separately gauged.
road_bulbs={
    '90063113090':dict(series='F2',watts='35',flosser='3329',base='BA20s',diameter=36.,
        length=67.,rear=17.5,lightCenter=30.,capDiameter=20.1,capLength=24.5,
        solder=1.5,wall=.65,keyWidths=[4.5,3.],projection=2.,span=9.),
    '90063112590':dict(series='H1',watts='55',osram='64150',base='P14.5s',diameter=8.5,
        length=62.5,rear=18.5,lightCenter=27.5,span=5.,flange=24.,pitch=14.4,
        press=[11.75,4.2],wall=.65,blade=6.3),
    '90063112690':dict(series='H3',watts='55',osram='64151',base='PK22s',diameter=11.5,
        length=42.,rear=10.,lightCenter=18.,span=5.,flange=22.2,
        press=[14.,4.9],wall=.7,blade=6.3,wireLength=110.),
    '99963120290':dict(series='H4',watts='60/55',osram='64193',base='P43t',diameter=17.,
        length=82.,rear=27.,lightCenter=28.5,span=5.5,driveSpan=4.5,gap=1.7,wall=.8,
        flange=43.,register=38.,hub=22.02,step=7.2,keyWidths=[7.95,6.],blade=8.),
    '90063110990':dict(series='R2',watts='45/40',flosser='3940',base='P45t',diameter=41.,
        length=75.,rear=29.,lightCenter=28.5,span=5.5,gap=1.8,wall=.7,
        flange=47.,register=44.8,upper=41.3,hub=22.02,step=10.,rim=4.7,blade=8.)}
def road_lamp(r):
    s=road_bulbs[compact(r)]
    assert r['name'] in ('Bulb','Halogen bulb')
    tag={'H4':'H 4','H1':'H 1 VA','H3':'H 3 YC','R2':'A 12 V - 45/40','F2':'D 12 V - 35 W'}
    assert r['detail'].startswith(tag[s['series']]) or (r['id']=='P460-53' and s['series']=='H4')
    return dict(**s,volts=12)

machine_numbers="""N0106971 N0106981 N0106951 N0107032 N0107042 N0107108 N0107152
N0107271 N0108022 N0108111 N0141274 N0141387 N0141405 N0141423 N0141453
90014601102 90014602102 90014604402"""
def metric_screw(r):
    n=compact(r)
    if n in ('N0108022','N0108111'):
        assert not r['detail'] and r['id'] in ('P428-15','P428-19')
        d,l=(3,6) if n=='N0108022' else (5,8)
        style='DIN85'
    else:
        style='DIN84' if n.startswith('N010') else 'DIN7985'
        assert r['name']==('Pan-head screw' if style=='DIN84' else 'Oval-head screw')
        line=r['detail']
        if n=='N0107032' and r['id']=='P396-44':
            assert line=='AM 4,8'
            line='AM 4 X 8'  # P124-19 and VW Type 3 standard hardware list N-2
        m=re.fullmatch(r'[AB]?M (\d) X (\d+)',line)
        assert m,r
        d,l=map(int,m.groups())
    p,major={3:(.5,2.980),4:(.7,3.978),5:(.8,4.976),6:(1.,5.974)}[d]
    s=dict(standard=style,diameter=d,length=l,pitch=p,major=major,rootRadius={3:.1,4:.2,5:.2,6:.25}[d])
    if style=='DIN84':
        head,h,slot,depth={4:(7,2.6,1.26,1.1),5:(8.5,3.3,1.26,1.3),6:(10,3.9,1.66,1.6)}[d]
    elif style=='DIN85':
        head,h,slot,depth={3:(6,1.8,.8,.7),5:(10,3.,1.2,1.2)}[d]
    else:
        head,h,drive,mouth,depth={3:(6,2.4,1,3,1.85),4:(8,3.1,2,4.4,2.29),
              5:(10,3.8,2,4.9,3.02),6:(12,4.6,3,6.9,3.28)}[d]
        return dict(**s,head=head,height=h,drive=drive,mouth=mouth,gauge=depth,crown=head*.8)
    return dict(**s,head=head,height=h,slot=slot,depth=depth)

wide_sizes={'N0116631':(3.7,11,.8),'90015102802':(4.3,12,1),'90015102801':(4.3,12,1),
            '90015102702':(5.3,15,1.2),'90015102703':(5.3,15,1.2),'90015100802':(8.4,24,2)}
def wide_washer(r):
    bore,d,h=wide_sizes[compact(r)]
    assert r['name']=='Washer' and re.fullmatch(r'(?:[AB] )?\d,\d',r['detail'])
    assert float(r['detail'].split()[-1].replace(',','.'))==bore
    return dict(bore=bore,outside=d,height=h,bevel=0)

# Form, nominal thread, bore, outside, section, minimum and maximum free H.
formed_sizes={
    '90002803001':('A',7,7.4,12,.5,1.2,2.4),
    '90002800401':('A',8,8.4,15,.5,1.7,3.4),
    'N0122293':('A',8,8.4,15,.5,1.7,3.4),
    '90002800601':('B',3,3.2,8,.5,.8,1.6),
    'N0122418':('B',8,8.4,15,.8,1.5,3.0),
    '90002801401':('B',12,13,24,1.2,2.5,5.),
    'N0122391':('B',18,19,33,1.6,3.3,6.5)}
def formed(r):
    form,d,di,od,t,low,high=formed_sizes[compact(r)]
    assert r['name'] in ('Lock ring','Spring washer','Washer')
    if r['detail']:assert r['detail'].replace(' ','')==form+str(d)
    else:assert r['id'] in ('P238-17','P227-63')
    return dict(form=form,nominal=d,bore=di,outside=od,thickness=t,
                height=round((low+high)/2,4),low=low,high=high,waves=3 if form=='B' else 0)

# Tooth rows. OD and ID refer to the projected envelope, not the root circle.
# rFraction is the share of radial width occupied by the cut fingers.
tooth_specs={
    'N0121212':('A',4.3),'90011401401':('A',4.3),'90011400601':('A',4.3),
    'N0421213':('A',6.4),'N0121322':('A',8.4),
    'N0421211':('J',6.4),'90011402101':('J',8.2),'90011501101':('V',5.3)}
def tooth(r):
    form,bore=tooth_specs[compact(r)]
    assert r['name'] in ('Shake-proof washer','Spring washer')
    if r['detail']:
        code,d=r['detail'].split()[:2]
        assert code==form and float(d.replace(',','.'))==bore
    else:assert r['id']=='P442-09' and compact(r)=='90011401401'
    od,t,mass={
        ('A',4.3):(8,.5,.095),('A',6.4):(11,.7,.217),('A',8.4):(15,.8,.450),
        ('J',6.4):(11,.7,.250),('J',8.2):(14,.8,.550),('V',5.3):(9.8,.3,.142)}[form,bore]
    fraction,fill={'A':(.57,.47),'J':(.5,.51),'V':(.44,.92)}[form]
    return dict(form=form,bore=bore,outside=od,thickness=t,teeth=14 if form=='V' else 8,
                rFraction=fraction,fill=fill,tipRise=.22 if form=='V' else t,
                cone=90 if form=='V' else 0,referenceGrams=mass)

# US PET 305-00 positions 6, 7 and 8, repeated for 305-05 as 16, 15 and 17.
# Use the Timken service cross section for both numbers, pending original markings.
def taper(r):
    assert r['name']=='Taper roller bearing' and r['pos'] in ('8','17')
    return dict(pair='X32010X-Y32010X',metric=[50,80,20,15.5,20],count=23,
        axis_deg=14.347,small_zr=[2.2135,30.7047],small_radius=2.9255,roller_length=14.0733,
        ribs=[29.3524,32.6408],corner=1.02,cup_corner=1.02,front_corner=.255,
        cage_front=-2.5,cage_setback=.5,cage_back_radius=35.126,cage_stock=.805,lip=.33,window_radius=.18)

ring_options=['91533226300']+['915332265%02d'%i for i in range(14)]
def diff_ring(r):
    assert r['name']=='Adjusting ring'
    n=compact(r)
    fine=n=='91533226300'
    h=.25 if fine else (24+int(n[-2:]))/10
    assert r['pos'].strip('()') in (('7','15') if fine else ('6','16'))
    if r['detail']:assert float(r['detail'].split()[0].replace(',','.'))==h
    else:assert r['id']=='P197-49'
    # ID from AASE on 263 only, transferred to 265 as a working hypothesis.
    # 62 OD is a reported setup shim OD. Both outlines follow the 914 plate.
    return dict(bore=51,outside=62,height=h,trialOD=True,trialID=not fine)

# Rear axle alternatives on PET plates 501 and 502.
def axle_hardware(r):
    if compact(r)=='893407237':
        assert r['name']=='Pan-head screw' and r['detail']=='M 8 X 45'
        return dict(**stud_end(8,45),grip=2,head=13,height=8,drive=8,depth=4.65,
                    fillet=.35,profileEstimated=True)
    assert r['name']=='Castle nut' and compact(r)=='90133280600'
    return dict(diameter=20,pitch=1.5,minor=20-5*3**.5*1.5/8,flats=30,height=16,
                floor=10,slot=4.5,crown=28,slots=6,standard='DIN 979 trial',profileEstimated=True)

def rear_support(r):
    assert compact(r)=='90133379304' and r['pos']=='24' and r['name']=='Rubber mounting'
    return dict(bore=16,length=37,waist=30.4,flat=12,radius=14,flange=17,
                corner=3.4,endCorner=4.7,gap=.20,mouth=.86,profileEstimated=True)

def hub_bearing(r):
    assert r['name']=='Ball bearing' and r['detail']=='Two-row' and r['pos']=='10'
    return dict(bore=42,outside=75,width=37,rows=2,perRow=14,ball=9.8,pitch=58.4,
                spacing=17.5,angle=25,osculation=.52,pocketGap=.14,internalEstimated=True)

# PET generator plate 902. SKF service boundaries with NSK ball complement.
def alternator_bearing(r):
    assert r['name']=='Deep-groove ball bearing'
    index={'021903221':('6201',12,32,10,16.2,27.34,7,5.953,37),
           '021903221A':('6203',17,40,12,21.75,34.98,8,6.747,67)}
    code,d,D,b,d2,D2,n,ball,mass=index[compact(r)]
    return dict(series=code,bore=d,outside=D,width=b,recesses=[d2,D2],corner=.6,
                count=n,ball=ball,pitch=(d+D)/2,referenceGrams=mass,
                osculation=.52,cageStock=.3 if n==7 else .35,pocketGap=.09)

# Per-number trial end lengths. The VW AM callout is taken as the full
# end-to-end length, not the projecting length in a DIN 835 designation.
ordinary_studs={
    'N0143942':(16,22),'N0143953':(16,20),'N0145551':(16,22),
    'N0144285':(16,22),'N0145561':(16,22),'N0144174':(16,22),
    'N0145361':(12,18),'N0145391':(12,18),'N0143983':(12,12),
    'N0145421':(9,10),'N0145452':(12,18),'N0145571':(20,26),
    'N0144434':(16,16),'N0143979':(16,22)}

def stud_end(d,l):
    p={6:1,8:1.25,10:1.5,12:1.5,14:1.5}[d]
    return dict(diameter=d,major=d-{1:.026,1.25:.028,1.5:.032}[p],pitch=p,length=l)

def ordinary_stud(r):
    a,b=ordinary_studs[compact(r)]
    m=re.fullmatch(r'AM (6|8|10)(?: A)? X (\d+)(?: .*)?',r['detail'])
    assert r['name']=='Stud' and m,r
    d,l=map(int,m.groups())
    assert l-a-b>=2
    return dict(tap=stud_end(d,a),nutEnd=stud_end(d,b),length=l,threadLengthsEstimated=True)

# Oversize replacements are alternatives to the standard studs, not added
# fasteners. Leave P077-61 (12 mm total?) and P078-52 (pitch conflict) open.
repair_studs={
    'N0145771':(16,22),'N0145601':(16,20),'N0145801':(16,22),
    'N0144845':(16,22),'N0144862':(16,22),'N0145891':(16,22),
    'N0145851':(12,18),'N0145651':(12,18),'N0145841':(16,20),
    'N0144781':(9,10),'N0145911':(12,18),
    'N0215701':(20,32),'N0215741':(20,45),'N0145881':(20,26)}

def repair_stud(r):
    a,b=repair_studs[compact(r)]
    m=re.fullmatch(r'CM (8|10|12|14)( X 1,5)? A/M (6|8|10) X (\d+) Oversize(?: .*)?',r['detail'])
    assert r['name']=='Stud' and m,r
    tap,end,l=[int(m[i]) for i in (1,3,4)]
    assert bool(m[2])==(tap>=12) and l-a-b>(tap-end)/2+.24
    return dict(tap=stud_end(tap,a),nutEnd=stud_end(end,b),length=l,threadLengthsEstimated=True)

# Catalog shorthand is retained alongside measured service-part diameters.
cylinder_sizes={
    '021101341A':(100,109,100,109,.14),
    '021101343':(90,99,90.4,99.6,.7),
    '021101343A':(93,104,93.4,104.6,.7),
    '039101343B':(94,105,94.4,104.6,.7)}
def cylinder_seal(r):
    a,b,di,od,h=cylinder_sizes[compact(r)]
    assert r['detail'].startswith('%d X %d '%(a,b)) and r['name']=='Sealing ring'
    return dict(bore=di,outside=od,height=h,catalog=[a,b],
                location='base' if compact(r)=='021101341A' else 'head')

# Nominal journal, housing and width. Section codes describe the trial topology.
rubber_calls={
    '99970417350':('26 X 19,5 X 8,5',dict(outside=26,bore=19.5,height=8.5,edge=.42)),
    '99902510650':('10 X 3,8 X 4',dict(outside=10,bore=3.8,height=4,edge=.12)),
    '00004312900':('25 X 20 X 2',dict(length=25,width=20,height=2,bore=6.4))}
def soft_part(r):
    if compact(r)=='PCG55690200':
        assert r['name']=='Damping mat' and r['detail']=='1000X500X2,6 It is necessary to rework'
        return dict(length=1000,width=500,height=2.6,replacementHeight=2.3)
    call,spec=rubber_calls[compact(r)]
    assert r['detail']==call and r['name'] in ('Rubber washer','Sealing ring','Sealing strap')
    return spec

radials={
    'PCG20130100':(12,18,3,'G','Sportomatic G'),
    '99911305752':(65,85,10,'A','Crank flywheel'),
    '99911304952':(30,50,10,'A','Crank pulley'),
    '99911303650':(10,18,6,'A','Speedometer drive'),
    '90011202950':(14,24,7,'A','Selector shaft'),
    '99911305850':(45,65,10,'A','Output kit'),
    '477405641':(45,62,10,'AS','Six front hub'),
    'PCG11307150':(25,35,6,'A','Gearbox kit'),
    '99911328640':(22,35,7,'A','Gearbox kit'),
    '99911318940':(45,60,7,'A','Sportomatic freewheel')}
def radial(r):
    a,b,h,style,application=radials[compact(r)]
    assert r['name'] in ('Radial sealing ring','Radial shaft seal','Shaft sealing ring')
    assert not r['detail'] or r['detail'].removeprefix('BA ')==f'{a} X {b} X {h}'
    return dict(bore=a,outside=b,height=h,profile=style,application=application,
                sectionEstimated=True)

def kit_ring(r):
    assert r['name']=='Sealing ring'
    if compact(r)=='021109349':
        assert '23,5 MM' in r['detail'] and 'Red' in r['detail']
        return dict(bore=23.5,section=3.5)
    assert r['detail']=='A 50 X 4'
    return dict(bore=50,section=4)

# ID x OD. Most PET vacuum lines specify ID x wall instead.
hose_sections={
    'N0203491':(21,26,'Breather'),
    'N0203431':(18,23,'Breather'),
    'N0203441':(20,25,'Breather'),
    'PCG0203535':(3.5,7.5,'Vacuum'),
    'N0203711':(14,19,'Air'),
    'N0203592':(9,14,'Air'),
    'N0203751':(4.5,9.5,'Vacuum'),
    'N0203761':(9,15,'Hose'),
    '99918114540':(15,19,'PVC overflow'),
    '99918130840':(3.15,5,'Vent tube trial'),
    'N0203591':(9,15,'Intake'),
    '99918003050':(7,12,'Fuel'),
    '9991800305A':(7,12,'Fuel')}
def hose(r):
    number=compact(r)
    a,b,usage=hose_sections[number]
    assert r['name'] in ('Hose','Fuel hose','Breather hose')
    if r['detail']:
        dims=[float(t.replace(',','.')) for t in re.findall(r'\d+(?:,\d+)?',r['detail'])]
        if number=='99918130840':assert dims==[b,a]
        elif r['detail'].startswith('C ') or 'PVC' in r['detail']:assert dims[:2]==[a,b]
        else:assert dims[:2]==[a,(b-a)/2]
    else:assert r['id'] in ('P099-61','P100-03','P100-05')
    return dict(bore=a,outside=b,wall=(b-a)/2,sample=32,usage=usage)

# Unnumbered lengths have separate IDs in the PET extraction. The 5 m roll
# belongs to the original PCG number. No new numbered part for a cut length.
hose_lengths={
    'P149-39':('N0203612',290),'P149-41':('N0203612',540),
    'P149-48':('99918114540',140),'P149-56':('99918114540',560),
    'P149-59':('99918114540',880),'P150-11':('N0203612',280),
    'P150-14':('99918130840',3550),'P124-48':('PCG0203535',5000)}
def cut_info(rid):
    pn,length=hose_lengths[rid]
    r=rows[rid]
    if pn=='N0203612':
        assert rows['P150-09']['detail']=='4 X 2,5'
        a,b=4,9
    else:a,b,_=hose_sections[pn]
    if not r['number']:assert r['name']==f'{length} MM'
    else:assert compact(r)==pn and r['detail'].endswith('x '+str(length))
    return dict(stock=pn,position=r['pos'],bore=a,outside=b,length=length,
                quantity=int(r['qty']),row=rid)

# DIN 6888. Width, segment height, cutter OD, chord, shaft and hub depths.
def woodruff(r):
    assert r['name']=='Woodruff key'
    if compact(r)=='111105213':
        assert r['detail']=='for Gear wheel'
        return dict(width=8,height=13,cutter=32,chord=31.43,shaftDepth=10.2,hubDepth=3)
    assert r['detail']=='4 X 5'
    return dict(width=4,height=5,cutter=13,chord=12.65,shaftDepth=3.5,hubDepth=1.7)

def fork(r):
    assert r['name']=='Clevis' and r['detail']=='G 6 X 24'
    return dict(body=12,pin=6,slot=6,apex=43,gap=24,axis=36,shank=10,neck=9,
                face=.5,diameter=6,pitch=1,minor=6-5*3**.5/8,fullThread=10)

def spring_pin(r):
    assert r['name']=='Bolt' and r['pos'] in ('56','-')
    return dict(pin=6,gap=24,grip=14,height=16,overall=40,arm=35,
                clipWidth=6.5,strap=10,stock=.8,clipRadius=5.05,halfAngle=124)

# PET 139-140 lists the components separately from the complete sets.
ring_lines={
    90:('021107351B','021107361','021107371'),
    90.5:('021107355B','021107365','021107375'),
    91:('021107359B','021107369','021107379'),
    93:('021107351F','021107361A','021107371B'),
    94:('039107351C','039107361A','022107371A')}
def ring_spec(bore,i):
    h,code={
        90:((2,2,5),('005 IF','026','236')),
        93:((2,2,4),('005 IF','026','712')),
        94:((1.5,1.75,4),('005 IW','005 IW','231'))
    }[bore if bore>=93 else 90]
    spec=dict(outside=bore,height=h[i],form=code[i],gap=.4,wall=3.26 if i<2 else 3.86,
              location=('Top','Second','Oil')[i],sectionEstimated=True,oversizeTrial=bore in (90.5,91))
    if i<2:spec.update(taperMinutes=30)
    elif bore==93:spec.update(rail=.46,waves=48,strip=.28)
    else:spec.update(slots=24,springRadius=.96 if bore==94 else 1.14)
    return spec

def piston_ring(r):
    (b,i),=[(b,ids.index(compact(r))) for b,ids in ring_lines.items() if compact(r) in ids]
    assert r['name']==('Oil scraper ring' if i==2 else 'Piston ring')
    if i<2:assert r['detail'].startswith(('Upper','Lower')[i])
    return ring_spec(b,i)
def piston_set(r):
    assert r['name']=='Piston ring' and r['id'] in ('P087-15','P140-31')
    return dict(contents=list(ring_lines[93]),count=4,standPitch=103,
                levels=[12,7,0],pieces=[ring_spec(93,i) for i in range(3)])

pin_calls={
    '111101123':('for Crankshaft bearing',dict(diameter=4.98,length=8,lead=.3)),
    '90001202800':('10 M 6 X 50',dict(diameter=10,length=50,crown=10,limits=[10.006,10.015])),
    '90019700200':('4 X 28',dict(diameter=4.4,length=28,hole=4,stock=.8,slot=1.4,lead=.65,end=3.8)),
    '90012101720':('B 5 X 0,75 X 10',dict(diameter=5,length=10,stock=.75,head=7.5,rise=1,root=.4))}
def locating_pin(r):
    call,spec=pin_calls[compact(r)]
    assert r['detail']==call and r['name'] in ('Straight pin','Tensioning sleeve','Tubular rivet')
    return spec

# Type 4. Housing and reground journal sizes are distinct dimensions.
main_numbers=[
    ('021105501B','021105531E','021105561A','021105591'),
    ('021105507B','021105537E','021105567A','021105597'),
    ('021105513B','021105543E','021105573A','021105603'),
    ('021105519A','021105549E','021105579A','021105609')]
main_kits=['021198481A','021198483A','021198485A','021198487A']
rod_numbers={'021105701A':0,'021105707A':1,'021105713A':2,'021105719A':3,
             '039105707':1,'039105713':2,'039105719':3}

def cut_size(r):
    s=r['detail'].replace(',','.').lower()
    return float(re.search(r'undersize (0\.\d+) mm',s)[1]) if 'undersize' in s else 0.

def main_spec(idx,grade):
    od=50 if idx==4 else 70
    journal=od-10-grade*.25
    spec=dict(position=idx,journal=journal,housing=od,undersize=grade*.25,
              bore=round(journal+.09,2),width=[26.10,24,22,15][idx-1],split=idx==2,
              feed=4.0,grooveWidth=5.4,grooveDepth=1.05)
    if idx==1:spec.update(flange=78,thrust=22.10)
    return spec

def main_bush(r):
    grade,pos=next((i,seq.index(compact(r))+1) for i,seq in enumerate(main_numbers) if compact(r) in seq)
    assert r['name']==('Bearing shell' if pos==2 else 'Crankshaft bearing')
    d=main_spec(pos,grade)
    if 'Outer' in r['detail']:
        assert str(d['housing'])+' MM' in r['detail'] and cut_size(r)==d['undersize']
    assert r['detail'].split(' Outer')[0].endswith(str(pos))
    return d

def main_pack(r):
    i=main_kits.index(compact(r))
    assert r['name']=='Set of crankshaft bearings' and cut_size(r)==i*.25
    return dict(undersize=i*.25,numbers=list(main_numbers[i]),members=[main_spec(j,i) for j in range(1,5)])

def rod_bush(r):
    pn=compact(r)
    two=pn.startswith('039')
    under=rod_numbers[pn]*.25
    assert r['name'] in ('Conrod bearing shell','Bearing shell') and cut_size(r)==under
    journal=(50 if two else 55)-under
    return dict(journal=journal,undersize=under,housing=52.8 if two else 57.8,bore=round(journal+.06,2),
                split=True,width=22 if two else 24,tabWidth=4,tabHeight=.72,tabLength=3.6)

def register():
    return {**family('RoadLamps',' '.join(road_bulbs),road_lamp),
            **family('RepairStuds',' '.join(repair_studs),repair_stud),
            **family('ClevisForks','99916600102',spring_pin),
            **family('ClevisForks','90016600202 90016600201',fork),
            **family('MainJournals',' '.join(n for seq in main_numbers[1:] for n in seq),main_bush),
            **family('MatStock','PCG55690200',soft_part),
            **family('ServiceRubber',' '.join(rubber_calls),soft_part),
            **family('LocatingPins',' '.join(pin_calls),locating_pin),
            **family('MainSets',' '.join(main_kits),main_pack),
            **family('RodShells',' '.join(rod_numbers),rod_bush),
            **family('CompressionRings',' '.join(n for seq in ring_lines.values() for n in seq[:2]),piston_ring),
            **family('OilControl',' '.join(seq[2] for seq in ring_lines.values()),piston_ring),
            **family('RingPack','021198175A',piston_set),
            **family('WoodruffKeys','111105213 N0127082',woodruff),
            **family('HoseStock',' '.join(hose_sections),hose),
            **family('RadialSeals',' '.join(radials),radial),
            **family('KitRings','021109349 90017404140 90017406840',kit_ring),
            **family('CylinderRings',' '.join(cylinder_sizes),cylinder_seal),
            **family('EngineStuds',' '.join(ordinary_studs),ordinary_stud),
            **family('AxleHardware','893407237 90133280600',axle_hardware),
            **family('RearSupport','90133379304',rear_support),
            **family('RearBearing','99905303500',hub_bearing),
            **family('GeneratorBearings','021903221 021903221A',alternator_bearing),
            **family('CarrierBearings','99905902700 99905902702',taper),
            **family('CarrierRings',' '.join(ring_options),diff_ring),
            **family('SignalLamps',' '.join(signal_bulbs),signal_lamp),
            **family('Cotters',cotters,cotter),**family('Retainers',clip_numbers,e_clip),
            **family('ToothedWashers',' '.join(tooth_specs),tooth),
            **family('FormedWashers',' '.join(formed_sizes),formed),
            **family('WideWashers',' '.join(wide_sizes),wide_washer),
            **family('MachineScrews',machine_numbers,metric_screw),
            **family('TrimScrews',trim_numbers,trim_tap),
            **family('PanelScrews',pan_taps,tapping),
            **family('SplitRings',split_numbers,spring),**family('WaveRings',wave_numbers,spring),
            **family('DriveNuts',' '.join(drive_nuts),drive_nut),
            **family('HexNuts',nut_numbers,nut),**family('HexBolts',bolts,bolt),**family('Washers',washers,washer),
            **family('SocketHeads',sockets,socket),**family('Pins',pins,pin),
            **family('EndFloat',shim_numbers,flyshim),**family('ShaftSeals','021105247A 029105245B',crankseal),
            **family('ORings',o_rings,torus),**family('SealRings',' '.join(flat_sizes),flat)}
if __name__=='__main__':
    d=register()
    print(len(d),sum(len(v['rows']) for v in d.values()))
