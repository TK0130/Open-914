"""Inspect the flange stacks and compare the alternate rear exhaust with the registered car."""
from front_comparison import *
from front_bay_check import planar
from hung_exhaust import stud_y,clear_span,boss_y,boss_z,face_x,dx

def screen(batch,installed,obsolete):
    exclude=set(data(dest/'supports-check.json')['omitted'])|set(data(dest/'services-check.json')['omitted'])
    refs={}
    boxes=[q.optimalBoundingBox(False) for k,q in batch.items()]
    # Compare every new part with the registered
    # car. Use the stored triangulations solely to shortlist candidates.
    keys=set(names(installed))
    for k in sorted((keys|set(allkeys))-exclude-obsolete):
        file=stage/(k+'.npz')
        if k in allkeys:a,b=limits(k)
        else:
            with np.load(file) as m:
                a,b=m['v'].min(0)-1,m['v'].max(0)+1
        if any(B.XMax>=a[0] and B.XMin<=b[0] and B.YMax>=a[1] and B.YMin<=b[1]
               and B.ZMax>=a[2] and B.ZMin<=b[2] for B in boxes):
            refs[k]=unpack(installed,k) if k in keys else shape(k)
    tests=check(batch,refs)
    return tests,refs

def inspect():
    batch=read_set(dest/'HungExhaust.FCStd')
    installed=zipfile.ZipFile(dest/'ConnectedDrive.FCStd')
    replace={'HungCover':'ForkCover'}
    original=data(dest/'gaexhaust.json')
    replace.update({k:k[4:] for k in batch if k[4:] in original})
    obsolete=set(replace.values())
    assert len(obsolete)==33 and obsolete<=set(names(installed))
    tests,refs=screen(batch,installed,obsolete)
    print('Static checks',len(tests),flush=True)
    model={**refs,**batch}
    contacts={}
    def contact(a,b):
        contacts[a+' '+b]=planar(model[a],model[b])
    contact('HungBrace','HungCover')
    for h,inner in [('L','3'),('R','1')]:
        contact('HungBrace','HungRing'+h)
        contact('HungRing'+h,'HungLock'+h)
        contact('HungBrace','HungHXRear'+h)
        contact('HungHXRear'+h,'HungHXGasket'+h)
        contact('HungHXGasket'+h,'HungSilencerFlange'+h)
        for i in '123':
            key='HungJointWasher'+h+i
            contact(key,'HungBrace' if i==inner else 'HungHXRear'+h)
            contact(key,'HungJointNut'+h+i)
        for letter in 'AB':contact('HungHXPipe'+letter+h,'HXSeal'+letter+h)
    print('Faces',contacts,flush=True)
    def span(a,b):
        return round(batch[a].distToShape(batch[b])[0],5)
    gaps={'inside_studs':span('HungJointStudL3','HungJointStudR1'),
          'upper_studs':span('HungPostL','HungPostR'),
          'brace_to_previous_cover':round(batch['HungBrace'].distToShape(unpack(installed,'ForkCover'))[0],5)}
    for h in 'LR':
        gaps['hook_to_pipe_'+h]=span('HungBrace','HungHXPipeB'+h)
        gaps['pipe_to_pipe_'+h]=span('HungSilencerPort'+h+'1','HungSilencerPort'+h+'2')
    print('Distances',gaps,flush=True)
    assert abs(gaps['inside_studs']-clear_span)<1e-4 and abs(gaps['upper_studs']-2*boss_y+8)<1e-4
    assert min(gaps.values())>0 and min(contacts.values())>0 and max(tests.values())<.001
    report=dict(replacements=replace,tested_mm3=tests,contacts_mm2=contacts,gaps_mm=gaps,
                inner_bolt_centres_y=[-stud_y,stud_y],boss_x_y_z=[face_x,boss_y,boss_z],flange_change_x=dx)
    (dest/'hanger-check.json').write_text(json.dumps(report,indent=2)+'\n')
if __name__=='__main__':inspect()
