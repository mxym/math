#!/usr/bin/env python3
"""Exact short-window barycentric norm bounds on an ordered true-125 chain."""
from fractions import Fraction as F
from itertools import product

def bound(weights, lag):
    den=sum(weights)
    return F(sum(x*y*lag(i,j) for i,x in enumerate(weights) for j,y in enumerate(weights)),den*den)
def vshort(i,j):
    return (25,7,-3,-7,-3,-7)[abs(i-j)]
assert bound((3,1,2,2,1,3),vshort)==F(19,6)<F(14,4)
for c,z,want in [(1,(6,4,5,5,4,6),F(58,15)),(2,(1,1,1,1,1,1),F(13,3))]:
    assert bound(z,lambda i,j:(25,7,-3,-7,-3,7*c-7)[abs(i-j)])==want
weights={(1,1,1):((20,14,26,25,25,26,14,20),F(282,85)),
         (1,1,2):((18,18,19,25,22,22,16,10),F(262,75)),
         (1,2,1):((18,7,22,19,19,22,7,18),F(223,66))}
good=set(weights)|{c[::-1] for c in weights}
for c,(z,want) in weights.items():
    def lag(i,j):
        k=abs(i-j)
        if k<5:return (25,7,-3,-7,-3)[k]
        if k==5:return 7*c[min(i,j)]-7
        return 11 if k==6 else 7
    r=bound(z,lag)
    assert r==want and 4*r<14 and min(z)>0
for c in product(range(3),repeat=5):
    if 0 in c:continue
    tri=[c[j:j+3] for j in range(3)]
    assert (2,1,2) in tri or (2,2,2) in tri or any(z in good for z in tri)
for c in product((1,2),repeat=3):
    assert c in good or c in ((2,1,2),(2,2,2),(1,2,2),(2,2,1))
# Eight cyclic labels, signed mean. Row dot at distance 0/1/2/3/4 is fixed.
assert F(25+2*7+2*(-3)+2*(-7)-3,8)==2
print("PASS: 5/7/9 label Gram bounds, 243 and 8 finite window checks, cyclic 8 mean.")
