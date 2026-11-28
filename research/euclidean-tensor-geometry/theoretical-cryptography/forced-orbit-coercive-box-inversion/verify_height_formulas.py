#!/usr/bin/env python3
"""Finite convolution checks; no inputs or integer factorization."""
from itertools import product

def convolve(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out

def height(a):
    return max(map(abs,a))

count = 0
for d in range(1, 5):
    for peak in range(d+1):
        for side in product((0,1,2), repeat=d):
            neg, pos = sum(side[:peak]), sum(side[peak:])
            for delta in (0,1,2):
                c = neg+pos+delta
                if c == 0:
                    continue
                q = side[:peak]+(-c,)+side[peak:]
                bound = c-min(neg,pos)
                assert height(convolve(q,[1]*(d+1))) == bound
                for a in product((-1,0,1), repeat=3):
                    if any(a):
                        assert height(convolve(q,a)) >= bound
                count += 1

skew = 0
for d in range(1, 4):
    for side in product((-2,-1,0,1,2),repeat=d):
        c = max(1,height(side))
        q = side+(c,)+tuple(-x for x in reversed(side))
        assert height(q) == c
        for a in product((-1,0,1),repeat=4):
            if any(a):
                b=convolve(q,a)
                total = sum(x*b[i+d] for i,x in enumerate(a))
                assert total == c*sum(x*x for x in a)
                assert height(b) >= c
        skew += 1

# Relative cyclotomic preservation, not just height-one existence.
q = [3,-8,5]
a = [1,1,1]
f = convolve(q,a)
m = 12
g = f
for j in range(3):
    shift = m*2**j
    g = convolve(g,[1]+[0]*(shift-1)+[-1])
assert height(g) == height(f)
# Each factor is divisible by X^3-1; do all three exact divisions.
h = g[:]
for _ in range(3):
    z = [0]*(len(h)-3)
    for j in range(len(h)-1,2,-1):
        z[j-3] = h[j]
        h[j-3] += h[j]
        h[j] = 0
    assert all(x==0 for x in h)
    h = z
assert any(h)

# With a unit root there is no positive uniform real or integer gain.
for n in (2,3,10,100):
    a = list(range(1,n+1))+list(range(n-1,0,-1))
    assert height(a)==n and height(convolve([1,-1],a))==1
def minimax(q,gain,threshold):
    d=len(q)-1
    K=height(q)//gain
    start=((0,)*d,False)
    end=((0,)*d,True)
    seen={start}
    queue=[start]
    for state,flag in queue:
        v=sum(qj*aj for qj,aj in zip(q[1:],state))
        for a in range(-K,K+1):
            new=((a,)+state[:-1],flag or a!=0)
            if abs(v+q[0]*a)<=threshold and new not in seen:
                seen.add(new)
                queue.append(new)
    return end in seen
for q,gain,h in [([2,-5,2],1,3),([-2,-3,2],1,3),
                 ([-3,2],1,3),([0,-3,2],1,3)]:
    assert not minimax(q,gain,h-1)
    assert minimax(q,gain,h)
print(f"PASS heights: {count} one-sign-peak cases; {skew} skew cases; "
      "four minimax thresholds; relative cyclotomic invariance and unit-root obstruction")
