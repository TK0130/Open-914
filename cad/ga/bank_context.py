"""Locate integration work where the previous cooling and ignition studies meet the new banks."""
from bank_check import *
if __name__=='__main__':
    m,_=assemble()
    old=read_set(dest/'BreatherFit.FCStd')
    car=zipfile.ZipFile(dest/'InductionDrive.FCStd')
    refs={k:q for k,q in old.items() if k.startswith(('GASeatTin','Dist','Box','GAFlap','GABreathe','GAAirLid'))
          and k not in m and k!='GABreatheBox'}
    for k in ['FlowHousing','FlowReturn','GAFilterHead','GAFilterGasket','FlowBranchL','FlowBranchR']:
        refs[k]=unpack(car,k)
    batch={k:q for k,q in m.items() if k.startswith(('GAOffset','Gas','In','Jet','Fire','HXEar'))}
    tests=check(batch,refs)
    out={k:v for k,v in tests.items() if v>.001}
    print('context',len(tests),len(out),flush=True)
    report=dict(references=sorted(refs),candidates=sorted(batch),external_mm3=tests,overlaps_mm3=out)
    (dest/'bank-context.json').write_text(json.dumps(report,indent=2)+'\n')
