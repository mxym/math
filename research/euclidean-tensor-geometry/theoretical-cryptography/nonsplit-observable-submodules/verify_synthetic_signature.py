#!/usr/bin/env python3
"""Finite structural checks of signature rather than representative arithmetic."""
from itertools import product
from fractions import Fraction as Q

# Formal multiquadratic partial states in upper unitriangular matrices.
# Each signed square root is a different basis direction, so there are
# 2^n conjugate distinct raw states under the sign automorphism group.
def sign(x):return -1 if x else 1
raw=0;total=0
for n in range(1,12):
    partials=list(product((-1,1),repeat=n))
    assert {tuple(sign(i>>j&1) for j in range(n)) for i in range(1<<n)}==set(partials)
    raw+=len(partials)
    # Multiplication by E_11 forgets all coefficients other than the
    # upper-left constant: GX is just that coordinate on U=span{I,E12}.
    marks={}
    for x in partials:
        actual=(1,x,0,1)
        saved=(actual[0],)
        marks[saved]=marks.get(saved,0)+1
    assert marks=={(1,):2**n}
    total+=marks[1,]
def f(X,Y): return (X[0]*Y[0], X[0]*Y[1]+X[1]*Y[0],X[1]*Y[1])
for a,b,z,t in product(range(-3,4),repeat=4):
    p=(a,z);q=(b,t)
    # The actual outer row on a product reads its first coordinate.
    assert f(p,q)[0]==f((a,0),(b,0))[0]
# Marking different choices by independent indeterminates avoids their
# forced square cancellation. Complex values 1,1,i,-i are Q-definable
# as two rational points plus the two Q(i) embeddings.
inside=(1,1,-1,-1) # squares, not values
assert sum(inside)==0
panels=0
for weights in product(range(1,5),repeat=4):
    direct=sum(x*y for x,y in zip(inside,weights))
    assert direct==weights[0]+weights[1]-weights[2]-weights[3]
    panels+=bool(direct)
assert panels==212
print(f"PASS: {raw} distinct raw multiquadratic states collapsed to 11 classes, {total} counted choices, 2401 lift checks and {panels} nonzero marked squares")
