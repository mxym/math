#!/usr/bin/env python3
"""Independent exact arithmetic for the nonternary wrap exception."""
from itertools import product

def convolution(a,b):
    return tuple(sum(a[j]*b[i-j] for j in range(len(a))
                     if 0<=i-j<len(b))
                 for i in range(len(a)+len(b)-1))

Q=(2,-5,2)
assert max(map(abs,Q))==5
assert max(map(abs,convolution(Q,(1,1))))==3
assert not any(abs(2*a1-5*a0)<=2 and abs(2*a2-5*a1+2*a0)<=2
               for a0,a1,a2 in product(range(-2,3),repeat=3) if a0>0)
cases=small=0
for m in range(3,65):
    C=tuple((1,2,1)[i//m] if i%m==0 else 0 for i in range(2*m+1))
    a=convolution(C,(1,)*m)
    F=convolution(Q,a)
    assert max(map(abs,a))==2
    assert max(map(abs,F))==4 and len(F)-1==3*m+1
    assert [F[i] if i<len(F) else 0 for i in (0,m,2*m,3*m)]==[2,1,-4,-3]
    assert [F[i] if i<len(F) else 0 for i in (1,m+1,2*m+1,3*m+1)]==[-3,-4,1,2]
    cases+=1
    if m<=7:
        for B in product(range(-2,3),repeat=m-1):
            if any(B):
                assert max(map(abs,convolution(Q,convolution(C,B))))>4
                small+=1
print(f"PASS wrap: {cases} attaining dilations and {small} exhaustively "
      "rejected shorter multipliers")
