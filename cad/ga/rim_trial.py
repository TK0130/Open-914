"""Rear wheel alternative. Hold wheel center, ET, barrel and mounting plane fixed."""
from assembly import check_fit
from bench import *
from road import rim

def install(q,s=1):
    return moved(spun(q,X,-90*s),station+s*691.5*Y)

if __name__=='__main__':
    blank=rim(True)
    for side,n in [('R',1),('L',-1)]:
        add('BWCenter'+side,'Crowned sport steel 5.5J x 15 ET40 '+side,'P251-29',
            install(blank,n),'#b5bbbe',164*n*Y,'Rear wheel pressing')
    save_study('RimTrial',.035,check_fit,{k:.17 for k in parts})
