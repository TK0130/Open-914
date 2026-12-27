"""Asymmetric Type 4 stud pattern and interchangeable long lower fin slots."""
from head_grid import *
from bank_cylinders import barrel
if __name__=='__main__':
    blank=barrel(4)
    for x,s,k in pins:
        q=blank if s>0 else spun(blank,Z,180)
        add('GAGridBarrel'+k,'94 mm barrel with elongated lower stud slots '+k,'P139-57',
            moved(q,datum+x*X),iron,V(x*.4,s*148,0),'GA slotted cylinders')
    save_study('GridBarrels',.044,check_fit)
    parts.clear()
    crankcase(socket,bank_x,half_pitch,grid)
    for s,h in [(1,'R'),(-1,'L')]:
        q,(_,row,color,d,_)=parts.pop('GACase'+h)
        add('GAGridCase'+h,'Crankcase with offset outer lower bores '+h,row,case_land(q,s),
            color,V(*d),'GA case grid')
    save_study('GridCase',.045,check_fit)
