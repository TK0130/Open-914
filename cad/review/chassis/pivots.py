"""Two opposing rear lid pivots. Rotate the threaded parts without reflection."""
from fit_center import read
from forms import *
if __name__=='__main__':
    parts=read('Pivot')
    out=[]
    for hand,k in [('R',1),('L',-1)]:
        key='R17N'+hand
        index[key]={'name':'PP312 weld insert '+hand,'row':'P298-29','reference':'Kit item, separate identity unconfirmed'}
        for old,new,color,d in [('R17R','R17'+hand,steel,0),('R17N',key,dark,25),('R18R','R18'+hand,zinc,-21)]:
            s=moved(spun(spun(parts[old],Z,30 if old=="R18R" and k<0 else 0),X,90*k),V(2246,679.5*k,536))
            out.append((new,s,d*k*Y,color))
    export('Pivots',out,{'flange_stations_mm':[-679.5,679.5],'layout':'R09 assumed width, same screw hand on both sides'})

