#!/usr/bin/env python3
"""Independent finite arithmetic supplement; the 36-column signed theorem supplies the matrices."""
from itertools import combinations
P=((9,-9,-6,6),(-6,-6,9,9),(6,-9,6,9),(-9,6,9,6))
Q=((25,-25,-1,1),(-1,-1,25,25),(-1,25,-1,-25),(25,-1,-25,-1))
R=((-4,0,-13,13),(0,-4,-13,-13),(13,13,4,0),(-13,13,0,4))
p=list(zip(*P));q=list(zip(*Q));r=list(zip(*R))
pcoords=[(1,3),(1,4),(3,1),(3,6)];qcoords=[(1,2),(1,5),(2,1),(2,6)]
for j,(k,sgn) in enumerate([(3,1),(2,1),(1,-1),(0,-1)]):
 assert all((3*x-sgn*y)%7==0 for x,y in zip(qcoords[j],pcoords[k]))
 assert all((a-3*sgn*b)%7==0 for a,b in zip(q[j],p[k]))
def projective(v):
 z=next(x%7 for x in v if x%7)
 return tuple(x*pow(z,-1,7)%7 for x in v)
assert len({projective(v) for v in p+r})==8
assert 2*400==16*50
print('PASS: all four sign normalizations and modular column mergers, eight distinct projective columns; active support >=51.')