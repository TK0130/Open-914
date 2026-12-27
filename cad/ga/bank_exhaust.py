"""Move the head ends of the four primaries while retaining the later hanger and silencer."""
from bank_heads import *
from ga_exhaust import exchanger
from hung_exhaust import primary
if __name__=='__main__':
    for s,h in [(-1,'L'),(1,'R')]:
        xs=outlets(s)
        exchanger(s,h,xs)
        for k in list(parts):
            if k.startswith('GAOffset'):continue
            if k.startswith('HXUpper'):
                adapt(k,k,'Revised heater jacket throat '+h,'GA bank exhaust')
            elif k.startswith('HXPipe'):
                i='AB'.index(k[-2])
                adapt(k,k,'Revised exhaust primary '+k[-2:],'GA bank exhaust',
                      lambda q:primary(xs[i],s,i))
            else:parts.pop(k)
    save_study('BankExhaust',.048,check_fit)
