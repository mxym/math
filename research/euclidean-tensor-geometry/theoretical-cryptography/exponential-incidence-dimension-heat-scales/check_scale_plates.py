#!/usr/bin/env python3
"""Exact scalar discriminant and sharpness panels, without optimizing functions."""
from fractions import Fraction as F
from itertools import product

scale_plates=origin_tests=off_axis=0
for t in range(1,9):
    a=F(t,3)
    c=a*a/5
    for k in range(1,6):
        b=[F(i+1,2) for i in range(k)]
        # An exact positive point of the degenerate parameter plate.
        s=[(a*a-c)/(k*u) for u in b]
        assert c+sum(x*y for x,y in zip(s,b))==a*a
        scale_plates+=1
        for l in (F(1,3),F(1),F(4,3)):
            v=c+l*sum(x*y for x,y in zip(s,b))
            H=(a*a-v)/(v*v)
            assert (H>0)==(l<1) and (H<0)==(l>1)
            origin_tests+=1
# If 0<y<1 and n>=0, the tail of the artanh series after n is
# <= y^(2*n+3)/((2*n+3)*(1-y*y)). This is independent of floating point.
for den in range(2,65):
    for num in range(1,den):
        y=F(num,den)
        for n in (1,3,6):
            cap=sum(y**(2*j+1)/(2*j+1) for j in range(n+1))
            cap+=y**(2*n+3)/((2*n+3)*(1-y*y))
            assert cap<y/(1-y*y)
            off_axis+=1

penalty=0
for atoms in ((0,1),(1,2,4),(-3,0,2),(-4,-2,1,7)):
    for raw in product((1,2,5),repeat=len(atoms)):
        total=sum(raw)
        mu=sum(F(x*w,total) for x,w in zip(atoms,raw))
        V=sum(F(w,total)*(x-mu)**2 for x,w in zip(atoms,raw))
        assert V>0
        for c in (F(1,2),F(3),F(13,4)):
            beta=V/c
            t=mu/(beta*c)
            assert beta*c*t==mu
            assert beta*c-V==0
            assert (beta+1)*c-V>0 and (beta/2)*c-V<0
            penalty+=1
print("sharp plates / origin signs / noncentral strict gaps / frozen penalty pairs:",
      scale_plates,origin_tests,off_axis,penalty)
