"""Three-stud heads with revised barrel registers, pushrod passages and exhaust exits."""
from bank_core import *
from castings import heads
from plug_seats import axes as plug_axis,seat
from timing import ways,on_y
def outlets(s):
    runs=list(ways(bank_x))
    return sorted(datum.x+s*(bank_x+sum(on_y(p,n,242).x for _,x,p,n in runs if x*t>0)/2)
                  for t in (-1,1))
def drill(q,s):
    q=moved(q,shift(s)*X)
    for i in ([1,2] if s<0 else [3,4]):
        p,n=plug_axis(i)
        p+=shift(s)*X
        q=trim(q,[Part.makeCylinder(7.05,seat+6,p-5*n,n),
                  Part.makeCylinder(14.5,94,p+seat*n,n)])
    return q
if __name__=='__main__':
    heads(bank_x,half_pitch)
    for k in list(parts):
        if not k.startswith('GAHead'):parts.pop(k)
    for s,h in [(-1,'L'),(1,'R')]:
        print(h,outlets(s),flush=True)
        adapt('GAHead'+h,'Head'+h,'Three-stud head with revised tube gallery '+h,
              'GA bank heads',lambda q:drill(q,s))
    save_study('BankHeads',.046,check_fit)
