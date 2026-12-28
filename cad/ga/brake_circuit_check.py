"""Dimensions, seats and fastener alignment on reopened 604-05 solids."""
from mount_check import axes,bounds_of
from tub_check import *

def developed(shape,r):
    # A swept circular skin has area 2*pi*r times its developed length.
    def stock(s):
        return ((isinstance(s,Part.Cylinder) and abs(s.Radius-r)<1e-6) or
                (isinstance(s,Part.Toroid) and abs(s.MinorRadius-r)<1e-6))
    return sum(f.Area for f in shape.Faces if stock(f.Surface))/(2*math.pi*r)

def audit():
    q=read_set(dest/'BrakeCircuit.FCStd')
    assert len(q)==98
    log={}
    def check(name,v,target):
        assert abs(v-target)<.001,(name,v,target)
        log[name]=round(v,6)
    def axis(k,d,r,p):
        assert p in axes(q['HP'+k],d,r),(k,r,p,axes(q['HP'+k],d,r))
    def seat(k,j):
        check(k+' '+j,q['HP'+k].distToShape(q['HP'+j])[0],0)
    for i,x in enumerate([-27,27],1):
        for k,r in [('RegMount',4.45),('RegWasher'+str(i),4.1),('RegNut'+str(i),4.04)]:
            axis(k,Z,r,(x,15,0))
        seat('RegMount','RegWasher'+str(i))
        seat('RegWasher'+str(i),'RegNut'+str(i))
    for i,(x,z) in enumerate(itertools.product([-15.8,15.8],repeat=2),1):
        for k,r in [('RegMount',3.3),('RegValve',3.04),('RegCase',3.22),('RegScrew'+str(i),3)]:
            axis(k,Y,r,(x,0,z))
    for k,r in [('Master',5.04),('Banjo',5),('Seal10',5.08),('Seal12',6.08),('Eye',6.08)]:
        axis(k,X,r,(0,-1488,0))
    for a,b in [('Master','Seal10'),('Seal10','Eye'),('Eye','Seal12'),('Seal12','Banjo')]:
        seat(a,b)
    check('bolt_overall',bounds_of(q['HPBanjo']).XLength,34)
    check('coupling_overall',bounds_of(q['HPUnion']).YLength,24)
    pairs={'Left':('Banjo','FLEndA'),'Right':('Eye','FREndA'),
           'LateL':('RegValve','RLEndA'),'LateR':('RegValve','RREndA'),
           'Supply':('Master','Elbow'),'Tunnel':('Elbow','Union'),'Inlet':('RegValve','Union')}
    for k,d,r,p in [('Inlet',Z,5.04,(0,-19,0)),('LateL',Z,5.04,(0,-45,0)),('LateR',X,5.04,(0,-45,0))]:
        axis('RegValve',d,r,p)
        for shape,radius in [(k,2.375),(k+'A',2.6),(k+'A',5)]:axis(shape,d,radius,p)
    for end in ['FL','FR','RL','RR']:
        x=448 if end[1]=='L' else -448
        y,L=(-1439,340) if end[0]=='F' else (92,270)
        check(end+'_hose_length',developed(q['HP'+end+'Flex'],5.22)+44,L)
        for j,d,p in [('A',Z,(x,y,0)),('B',Y,(x,0,-132))]:
            for name,r in [('End'+j,5.04),('Flex',5.22),('Crimp'+j,5.23),('Clip'+j,6.05)]:
                axis(end+name,d,r,p)
        pairs[end+'Arch']=(end+'EndB',None)
    lengths=json.loads((dest/'brakecircuit-lengths.json').read_text())
    assert set(lengths)==set(pairs)
    for k,ends in pairs.items():
        check(k+'_sweep',developed(q['HP'+k],2.375)-2*6.87,lengths[k])
        for j,receiver in zip('AB',ends):
            seat(k,k+j)
            nut=q['HP'+k+j]
            assert any(isinstance(f.Surface,Part.Cylinder) and abs(f.Surface.Radius-2.6)<1e-5
                       for f in nut.Faces)
            if receiver:seat(k,receiver)
    (dest/'brakecircuit-dimensions.json').write_text(json.dumps(log,indent=2)+'\n')
    print('Verified',len(log),'dimensions and contacts plus port, clip and fastener axes')

if __name__=='__main__':audit()
