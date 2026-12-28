"""External Koni replacement studies. Length references are comparisons, not installed datums."""
from bench import *
sys.path.insert(0,str(dest.parent/'fitments'))
from exchange import check_fit

paint='#363e44'
seal='#252a30'
checks={}
def body(profile):
    return lathe(profile,[.28 if r else 0 for r,z in profile])
def row(front,side,x):
    prefix='KD'+('F' if front else 'R')
    group='Koni front inserts' if front else 'Koni rear dampers'
    pet='P226-20' if front else 'P245-15'
    shift=x*X
    def put(k,name,q,c,d):
        add(prefix+k+side,name+' '+side,pet,moved(q,shift),c,d,group)
    if front:
        upper,lower,radius,head=622,446,11,399
        tube=body([(0,0),(12,0),(13,1),(13,8),(18,8),(21,12),(21,376),(20,379),
                   (20,387),(18,389),(11.2,389),(11.2,38),(0,38)])
        cap=body([(11.2,389),(21,389),(23,391),(23,396),(21,398),(14.8,398),(14.8,394),(11.2,394)])
        cap=trim(cap,radial_holes(18.5,1.8,393,8,4,45))
        put('Tube','Strut insert with stepped pilot',tube,paint,-58*Z)
        put('Gland','Four pin gland',cap,iron,46*Z)
        lip=lathe([(11.05,394),(14.6,394),(14.6,398),(13.3,398),(12.2,399),(11.05,399)],.18)
        put('Wiper','Recessed rod wiper',lip,seal,74*Z)
        p=[(11.3,399),(17,399)]
        for z in [399,412,425]:
            p.extend([(21,z+3),(21,z+8),(17,z+12),(17,z+13)])
        stop=lathe(p+[(11.3,438)],1.1)
        put('Stop','Three convolution stop',stop,rubber,107*Z)
    else:
        upper,lower,radius,head=545,335,7,306
        profile=[(0,13),(13,13),(21,22),(22,27)]
        for z in (111,126,141):
            profile.extend([(22,z-2),(20.6,z-1.3),(20.6,z+1.3),(22,z+2)])
        profile.extend([(22,289),(21,294),(18,296),(7.2,296),(7.2,38),(0,38)])
        eye=along(ring(20,16,-16,32))
        tube=body(profile).cut(cyl(0,-21,0,16,42,Y)).fuse(eye).removeSplitter()
        put('Tube','Grooved body and lower eye',tube,paint,-65*Z)
        lining=lathe([(11.6,-18),(16.8,-18),(16.8,-16.2),(15.95,-16.2),
                      (15.95,16.2),(16.8,16.2),(16.8,18),(11.6,18)],.32)
        put('Bush','Flanged lower eye bush',along(lining),rubber,61*Y-65*Z)
        put('Sleeve','Lower mounting sleeve',along(ring(11.55,9.1,-20,40)),turned,-60*Y-65*Z)
        cap=body([(7.2,296),(17.8,296),(21,298),(21,301),(16,304),(10.6,304),
                  (10.6,301),(7.2,301)])
        put('Gland','Swaged upper guide',cap,gun,46*Z)
        put('Wiper','Recessed rod wiper',lathe([(7.05,301),(10.4,301),(10.4,304),(8,306),(7.05,306)],.2),seal,75*Z)
        clip=Part.makeTorus(21.92,1.24,126*Z,Z,0,360,350)
        put('Ring','Split seat support ring',clip,turned,-43*Z)
        seat=lathe([(22.25,127.25),(25,127.25),(25,135),(34,142),(50,142),
                    (53,145),(53,151),(50.5,151),(50.5,146),(49,144.5),(33,144.5),
                    (22.25,136)],.58)
        put('Seat','Dished spring support with rolled rim',seat,turned,46*Z)
    shaft=lathe([(0,upper-260),(radius-.8,upper-260),(radius,upper-259),
                 (radius,upper-.7),(radius-.7,upper),(6,upper),(6,upper+29),
                 (5,upper+30),(2.7,upper+30),(2.7,upper+15),(0,upper+15)])
    put('Rod','Piston rod and plain mounting stem',shaft,bright,148*Z)
    tang=trim(cyl(0,0,upper+15,2.6,22),[box(i,-4,upper+31,5,8,8) for i in (-6.55,1.55)])
    put('Tab','Twin flat adjuster',tang,brass,184*Z)
    if side=='L':
        checks[prefix]=dict(extended_mm=upper,compressed_mm=lower,stroke_mm=upper-lower,
                            guide_top_mm=head,tip_to_blind_end_mm=lower-260-38)
        for length in [lower,upper]:
            test=moved(shaft,(length-upper)*Z)
            for fixed in [tube,cap]:
                assert not fixed.common(test).Solids
        assert lower-260>38 and lower>head
for side,d in [('L',-1),('R',1)]:
    row(True,side,-115+d*45)
    row(False,side,95+d*65)
save_study('Koni',.025,check_fit,{k:.17 for k in parts})
(dest/'koni-lengths.json').write_text(json.dumps(checks,indent=2)+'\n')
