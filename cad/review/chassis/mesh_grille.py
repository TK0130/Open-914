"""Staggered diamond apertures. Flat sheet approximation to expanded metal."""
from blanks import *
stop=2735-sqrt(1588**2-1359**2)
vx=stop-222
def mesh(x,y,w,n,center=False):
    def loop(pts):return poly([(a,b,648) for a,b in pts])
    wires=[rect(215,w,4,648,x+107.5,y+w/2)]
    for i in range(21):
        for j in range(n-i%2):
            a=x+12.5+9.5*i;b=y+10+(j+.5+i%2*.5)*(w-20)/n
            u=(w-20)/n*.435
            wires.append(loop([(a-8.1,b),(a,b+u),(a+8.1,b),(a,b-u)]))
    q=Part.Face(wires).extrude(1.5*Z)
    if center:
        for k in [-1,1]:
            for xx in [vx+22,stop-26]:
                q=q.cut(cyl(xx,k*562,647,2.6,5))
    return q
if __name__=='__main__':
    # Separate mesh parts allow fast inspection without loading their neighbors.
    hands('SideMesh',[('B17',mesh(vx,586,99,5),O,dark)],{'rows':21,'apertures':95})
    export('Grille',[('B14',mesh(vx,-569,1138,67,True),O,dark)],{'rows':21,'apertures':1397,'thickness_mm':1.5,
        'construction':'Staggered cutouts. Strand twist and letter clips unmeasured.'})
