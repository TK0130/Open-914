"""PET 501-00 and 502-00. Bench layout, dimensions in mm.
Service pin shared by two callouts. Preserve thread hand on both sides.
"""
from assembly import check_fit
from bench import *

def tap(q,nominal,h):
    # Female groove from a continuous RH pipe. Additional radial clearance
    # for a visual pair. No tolerance class or prevailing torque simulated.
    r=nominal/2
    profile=outline([V(r+dr,0,z) for dr,z in [
        (.085,-.095),(.085,.095),(-1.04,.7445),(-1.04,-.7445)]],0)
    helix=Part.Wire(Part.makeHelix(1.5,h+3,r+.085))
    cutter=moved(helix.makePipeShell([profile],True,True),(-1.2 if nominal==14 else -1.5)*Z)
    cut=q.cut(cutter).removeSplitter()
    print('internal groove',nominal,q.Volume-cut.Volume,flush=True)
    assert q.Volume-cut.Volume>100
    return cut

def nut(af,r,h):
    bevel=af*.478
    blank=hexagon(af,0,h).common(lathe([(0,0),(bevel,0),(bevel+3,1.732),
                          (bevel+3,h-1.732),(bevel,h),(0,h)]))
    bore=lathe([(0,-1),(r+.55,-1),(r+.55,0),(r-.78,1.33),
                (r-.78,h-1.33),(r+.55,h),(r+.55,h+1),(0,h+1)])
    return blank.cut(bore)

def locknut():
    # DIN 985 comparator. Rolled-over cap and captive insert are distinct.
    lower=nut(22,7,9.5)
    cap=lathe([(7.95,9.3),(10.52,9.3),(10.45,10.25),(10.25,12.65),
             (9.25,14),(7.85,14),(7.85,13.3),(9.15,13.3),(9.15,9.5),(7.95,9.5)],
             [0,.12,0,.7,.55,.16,.16,.15,.12,0])
    steel=tap(lower,14,9.5).fuse(cap).removeSplitter()
    insert=lathe([(6.68,9.54),(9.11,9.54),(9.11,13.26),(7.28,13.26),
                  (6.68,12.66)],[.18,.16,.18,.2,.15])
    return steel,insert

def pin():
    # Tip at Z0. Scale estimates from PR98010P, second view from FVD.
    shaft=lathe([(0,0),(6.65,0),(7.1,.45),(7.1,1.55),(7.85,1.55),
                   (8.97,2.67),(8.97,19.65),(7.85,20.55),(7.85,21.6),
                   (9,22.75),(9,123.3),(9.7,124),(9.7,125),(0,125)],
                  [0,0,.12,.17,.1,0,0,.28,.28,.12,.35,.25,0,0])
    centre=lathe([(0,-1),(1.72,-1),(1.72,0),(.98,1.28),(.98,2.2),(0,2.79)])
    shaft=shaft.cut(centre)
    # Rounded roots, 60 degree flank approximation, 1.5 mm pitch.
    path=Part.Wire(Part.makeHelix(1.5,20.25,8.04))
    tooth=outline([V(x,0,z) for x,z in [(8.04,-.125),(9.09,-.7312),
                                           (9.09,.7312),(8.04,.125)]],[.135,0,0,.135])
    # End the sweep in the runout beyond the last full turn.
    tool=path.makePipeShell([tooth],True,True)
    cut=shaft.cut(moved(tool,1.5*Z))
    assert 365<shaft.Volume-cut.Volume<545 and cut.isValid() and len(cut.Solids)==1
    shaft=cut
    # Circular flange with two opposed flats, shallow chamfers on both faces.
    head=lathe([(0,124),(16.55,124),(17,124.45),(17,127.55),(16.55,128),(0,128)])
    head=head.common(box(-19,-13.5,123,38,27,6))
    neck=lathe([(0,127),(11,127),(11,128),(9.75,128.6),(5.55,135.4),
                (5.05,135.75),(5.05,136.3),(4.75,136.65),(4.75,138.8),(0,138.8)],
               [0,0,.6,.72,.34,.15,.12,.15,.2,0])
    ball=Part.makeSphere(9.5,V(0,0,146)).common(box(-10,-10,136,20,20,18))
    q=shaft.fuse(head).fuse(neck).fuse(ball).removeSplitter()
    # Split long helical faces to stabilize STEP volume quadrature.
    bands=[-1,6.91,11.41,15.91,156]
    regions=[q.common(cyl(0,0,a,22,b-a)) for a,b in zip(bands,bands[1:])]
    return regions[0].fuse(tuple(regions[1:]))

def spring():
    # Free DIN 127 B 18 comparator. Section 5 by 3.5, free height 7.5.
    wires=[]
    for step in np.linspace(0,1,41):
        a=math.radians(354)*step
        v=V(cos(a),sin(a),0)
        wires.append(outline([r*v+Z*(z+4*step) for r,z in
                         [(9.2,0),(14.2,0),(14.2,3.5),(9.2,3.5)]],.19))
    return Part.makeLoft(wires,True,False)

def flat(ri,ro,t):
    return lathe([(ri,.25),(ri+.25,0),(ro-.24,0),(ro,.24),(ro,t-.24),
                  (ro-.24,t),(ri+.25,t),(ri,t-.25)])

def populate():
    bolt=pin()
    print('pin',bolt.Volume,bolt.isValid(),flush=True)
    m18=tap(nut(27,9,15),18,15)
    plain=flat(9.5,18.5,3)
    split=spring()
    body,poly=locknut()
    a15=flat(7.5,14,2.5)
    for hand,n in [('R',1),('L',-1)]:
        def put(key,title,row,q,z,color,dx):
            q=moved(spun(q,Y,90),V(-55+z,n*42,0))
            add('Shock'+key+hand,title+' '+hand,'P245-'+row,q,color,dx*X,'Lower shock hardware')
        put('Pin','Ball-ended lower shock pin','54',bolt,0,'#a9b3bc',12)
        put('Flat','Lower shock thrust washer','55',plain,117,'#b79556',-76)
        put('Lock','B18 spring washer, free','56',split,-13,'#716959',-40)
        put('Nut','M18 x 1.5 hex nut','58',m18,-34,'#c1a165',-58)
        for i,x in enumerate((-40,0)):
            def pivot(key,title,q,col,delta):
                add('Pivot'+key+str(i+1)+hand,title+' '+hand+str(i+1),'P242-17',
                    moved(q,V(x,n*15,0)),col,delta*Z,'Pivot hardware')
            pivot('Nut','M14 x 1.5 locking nut body',body,'#c3a36a',-7)
            pivot('Ring','Locking insert study',poly,'#487796',21)
        add('PivotFlat'+hand,'A15 pivot washer '+hand,'P242-19',
            moved(a15,V(40,n*15,0)),'#a3aeb1',-18*Z,'Pivot hardware')

if __name__=='__main__':
    populate()
    save_study('RearHardware',.018,check_fit)
