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
N0115332 90002503402 90002502802 99915102202"""
def washer(r):
    assert r['name']=='Washer',r
    if compact(r)=='99915102202':
        assert r['detail']=='20 X 8,4 X 2'
        return dict(bore=8.4,outside=20,height=2,bevel=0)
    match=re.fullmatch(r'([AB] )?(\d+,\d)',r['detail'])
    if not match or match[1]=='B ' or (compact(r)=='N01152427' and match[2]!='6,4'):return
    bore=float(match[2].replace(',','.'))
    outside,height=washer_data[bore]
    return dict(bore=bore,outside=outside,height=height,bevel=0)

o_rings="""99970112440 99970159640 99970159840 99970113550 99970129840
99970108450 99970135940 99970128640 99970135240 99970134340 99970105350"""
def torus(r):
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

def register():
    return {**family('HexBolts',bolts,bolt),**family('Washers',washers,washer),
            **family('ORings',o_rings,torus),**family('SealRings',' '.join(flat_sizes),flat)}
if __name__=='__main__':
    d=register()
    print(len(d),sum(len(v['rows']) for v in d.values()))
