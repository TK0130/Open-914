"""Install all center, front and rear keys, including previously checked sill covers."""
from forms import *
from fit_center import read
def gather():
    out=[]
    for group in ('Front','Tub','Structure','RearModule'):
        solids=read(group)
        for key,name,c,vs,fs,dr in json.loads((build/(group+'-review.json')).read_text()):
            if group=='Structure' and (key.startswith('F') or key in ('C01','C02','C03','C04','C11','C12') or key.startswith(('C13','C14','C15','C16','C17'))):continue
            if key not in index:
                assert key in ['F02N','R17NR','R17NL']
                index[key]={'name':name,'row':'S24' if key=='F02N' else 'P298-29','reference':'Kit subcomponent. No additional PET row.'}
            delta=V(*dr)
            if group=='Front':delta-=260*X
            if group=='RearModule':delta+=280*X
            out.append((key,solids[key],delta,c))
    expected={k for k in index if k[0] in 'CFR' or k[:3] in ('B11','B12')}
    assert len(out)==len(expected) and {k for k,*_ in out}==expected
    return out
if __name__=='__main__':
    export('Chassis',gather(),{'axes':'X aft, Y right, Z up','center_keys':37,'front_keys':18,'rear_keys':29,
          'rocker_and_cover_keys':4,'extra_hardware':['F02N','R17NR','R17NL'],
          'verification':'Internal geometry checks only. No measurement of any shell.'})
