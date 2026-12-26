"""Return the original cam followers to the new rocker positions."""
from bank_core import *
from timing import follower_train,ways
from rockers import rocker
if __name__=='__main__':
    follower_train(bank_x)
    for code,x,p,n in ways(bank_x):
        intake=code[0]=='I'
        bank('Lever'+code,('Inlet' if intake else 'Exhaust')+' rocker '+code,
             'P093-22' if intake else 'P093-29',rocker(x,p+260*n,n,axial_socket=True),cast,
             V(37 if x>0 else -37,478,0),'GA rockers',bank_x)
    for k in list(parts):
        q,(name,row,color,d,group)=parts.pop(k)
        # Follower bores and lobes remain fixed. Reuse the eight installed followers.
        if k.startswith('GATappet'):continue
        add('GAPath'+k[2:],name,row,q,color,V(*d),'GA bank pushrods')
    # Keep the STEP exact. Use coarser angular sampling on the concentric
    # sweeps to avoid sending a million triangles of small lip fillets.
    angles={k:.22 for k in parts if not k.startswith('GAPathLever')}
    save_study('BankRods',.042,check_fit,angles)
