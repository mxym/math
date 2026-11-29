#!/usr/bin/env python3
"""Exact nonnegative vertex trimming and the obstruction to linear repair."""
from fractions import Fraction as Q
from random import Random

rng=Random(8433)
panels=discarded=0
for p in range(1,9):
    for n in range(4,12):
        for _ in range(10):
            t=Q(1,20*n**3)
            row=[t**(p+1)*rng.randrange(1,n+1) for i in range(n-2)]
            row=[(1-sum(row))/2]*2+row
            col=[t**(p+1)*rng.randrange(1,n+1) for i in range(n-2)]
            col=[(1-sum(col))/2]*2+col
            C=[[rng.randrange(1,10) if i>=2 and j>=2 else 0 for j in range(n)] for i in range(n)]
            cost=sum(row[i]*col[j]**p*C[i][j] for i in range(n) for j in range(n))
            assert cost<t**(2*p)
            A=[i for i,a in enumerate(row) if a>t**p]
            B=[i for i,a in enumerate(col) if a>t]
            assert sum(row[i] for i in A)>=Q(1,2)
            assert sum(col[j] for j in B)>=Q(1,2)
            assert all(not C[i][j] for i in A for j in B)
            assert 1-sum(row[i] for i in A)<=n*t**p
            assert 1-sum(col[j] for j in B)<=n*t
            discarded+=len(row)-len(A)+len(col)-len(B)
            panels+=1

severity=0
for p in range(1,11):
    for n in (9,13,21,66):
        t=Q(1,n)
        plus=Q(1,2)+t**p
        minus=Q(1,2)-t**p
        assert minus>=Q(1,3)
        # Projected 2x2 mass mismatch at sites 0,t.
        W=(plus-Q(1,2))*t**p
        assert W==t**(2*p)
        # e below is a forbidden full W_p error scale.
        e=t/64
        assert e**p<Q(1,3)*Q(1,4)**p
        spill=(e/Q(3,4))**p
        assert 2*spill<t**p
        assert minus-spill>=Q(1,4)
        assert 4*e**p<(t/4)**p
        # Collapse the two horizontal positions to t/2 with unchanged
        # weights. Exact projection equality, an order-t positional cost.
        assert (plus+minus)*(t/2)**p==(t/2)**p
        severity+=1
print(f"Nonnegative product-trimming panels / discarded coordinates / sharp obstruction scales: {panels} / {discarded} / {severity}")
