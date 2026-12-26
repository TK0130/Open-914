"""GA service trial. Continue the existing tube sockets through to the gallery."""
from rim_heads import *
from valves import types,spring_base
from timing import tunnel
from bank_check import read_set

# Early GA inlet and 914 2.0 exhaust service parts. OD, overall length, stem radius.
guides={'I':(12.11,58.,4.),'E':(15.11,55.,4.5)}
def guide(kind):
    od,length,stem=guides[kind]
    bottom=294-length
    r=od/2
    # Same axial projection as the previous study. Recessed lead, collar
    # seating plane, oil-side relief and chamfer. Model the reamed bore.
    return lathe([(stem+.045,bottom+.35),(stem+.4,bottom),(r-.7,bottom),
        (r,bottom+4.9),(r,spring_base),(r+1,spring_base),(r+1,277.7),
        (r-.1,278.6),(r-.1,293.5),(r-.6,294),(stem+.6,294),
        (stem+.045,293.45)],.12)

def refine(q,s):
    def world(tool):
        t=moved(tool,X*bank_x)
        return moved(t if s>0 else spun(t,Z,180),datum)
    cutters=[]
    for code,x,p,n in ways(bank_x):
        # Start inside the old 31.3 mm seal register, preserving its axis.
        # The original 19.6 mm neck would trap even the unsealed tube.
        cutters.append(world(tunnel(p,n,232,55,15.65)))
        r=guides[code[0]][0]/2+.05
        cutters.extend([world(bore(x,230,3,r,51)),
            world(Part.makeCone(r,r+.45,.45,V(x,spring_base-.45,3),Y))])
    return q.cut(tuple(cutters)).removeSplitter()

def make():
    group='GA service bores'
    old=read_set(dest/'RimHeads.FCStd')
    # Both plug pairs and the full bore pattern repeat under a half turn.
    # Cut one casting so both banks have identical seam topology.
    left=refine(old['GAFormHeadL'],-1)
    for h,s in [('R',1),('L',-1)]:
        q=left if s<0 else spun(left,Z,180,datum)
        print('bored',h,q.isValid(),len(q.Solids),flush=True)
        add('GAPortHead'+h,'Three-stud head with through tube bores '+h,'P089-46',q,alloy,V(0,395*s,0),group)
    for code,x,p,n in ways(bank_x):
        k=code[0]
        title=('Early GA inlet' if k=='I' else '914 2.0 exhaust')+' guide '+str(guides[k][0])+' mm OD '+code
        bank('PortGuide'+code,title,'P090-34' if k=='I' else 'P090-49',
            moved(along(guide(k)),V(x,0,3)),brass,V(x*.96,171,0),group,bank_x)
    save_study('PortHeads',.036,check_fit)
if __name__=='__main__':make()
