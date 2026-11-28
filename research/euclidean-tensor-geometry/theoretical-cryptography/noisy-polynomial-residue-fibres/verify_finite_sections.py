"""Exact coefficient checks, with brute truth and an independently ranged DP."""
from fractions import Fraction as F
from itertools import product
from math import ceil, floor
from random import Random


def mul(a, b):
    c = [0]*(len(a)+len(b)-1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            c[i+j] += ai*bj
    return c


def rem(g, q):
    d = len(q)-1
    h = list(g)+[0]*max(0, d-len(g))
    for i in range(len(h)-1, d-1, -1):
        t = h[i]
        for j, qj in enumerate(q):
            h[i-d+j] -= t*qj
    return tuple(h[:d])


def count(lo, hi, r, q, a0):
    D, d = len(lo)-1, len(q)-1
    if D < d:
        return int(not any(r[D+1:]) and all(lo[i] <= r[i] <= hi[i]
                                           for i in range(D+1)))
    H = max(y-x for x, y in zip(lo, hi))
    W = F(2**d*(D+1)**d*H, max(map(abs, q)))
    m = D-d
    limits = [(0, 0)]*(m+d+1)
    # Independently tighten the high coefficient recurrence so the toy
    # enumeration does not scan the full conservative theoretical windows.
    for j in range(m, -1, -1):
        pieces = [sorted((q[d-k]*u, q[d-k]*v))
                  for k in range(1, d+1) for u,v in [limits[j+k]]]
        lower = lo[j+d]-sum(v for u,v in pieces)
        upper = hi[j+d]-sum(u for u,v in pieces)
        # The test also checks the universal bound without using it to
        # obtain these narrower integer ranges.
        limits[j] = lower, upper
    states = {(0,)*d: 1}
    for i in range(D+1):
        L, U = limits[i]
        nxt = {}
        for st, n in states.items():
            for a in range(L,U+1):
                v = q[0]*a+sum(q[k]*st[-k] for k in range(1,d+1))
                v += r[i] if i < d else 0
                if lo[i] <= v <= hi[i]:
                    t = st[1:]+(a,)
                    nxt[t] = nxt.get(t,0)+n
        states = nxt
    exact_count = sum(states.values())
    # Count again with the analytic windows intersected.
    for j in range(m+1):
        L,U = limits[j]
        limits[j] = max(L,ceil(a0[j]-W)), min(U,floor(a0[j]+W))
    states = {(0,)*d: 1}
    for i in range(D+1):
        L,U = limits[i]
        nxt = {}
        for st,n in states.items():
            for a in range(L,U+1):
                v = q[0]*a+sum(q[k]*st[-k] for k in range(1,d+1))
                if i < d:
                    v += r[i]
                if lo[i] <= v <= hi[i]:
                    t=st[1:]+(a,)
                    nxt[t]=nxt.get(t,0)+n
        states=nxt
    assert sum(states.values()) == exact_count
    return exact_count


rng = Random(2801)
panels = 0
polys = ((0,1),(-1,1),(-2,0,1),(1,-2,1),
         (1000,-1002,1),(1,-1,-1,-1,1))
for q in polys:
    d = len(q)-1
    for D in range(d-1,d+3):
        for k in range(5):
            a0 = [F(rng.randint(-2,2),2) for _ in range(max(0,D-d+1))]
            r = tuple(rng.randint(-2,2) for _ in range(d))
            g0 = mul(q,a0) if a0 else [0]*(D+1)
            for j in range(min(d,D+1)):
                g0[j] += r[j]
            lo = [floor(x)-rng.randrange(2) for x in g0]
            hi = [ceil(x)+rng.randrange(2) for x in g0]
            want = sum(rem(g,q)==r for g in product(*(range(x,y+1) for x,y in zip(lo,hi))))
            assert want == count(lo,hi,r,q,a0)
            panels += 1

salem = (1,-1,-1,-1,1)
target = rem((1,0,0,0,1),salem)
assert [z for z in product((0,1),repeat=5) if rem(z,salem)==target] == [
    (0,1,1,1,0),(1,0,0,0,1)]
assert count([0]*5,[1]*5,target,salem,[F(1,2)])==2

witnesses = 0
for d in range(1,6):
    for m in range(2,9):
        q,V = [1],[1]
        for _ in range(d):
            q=mul(q,[1,-1])
        for _ in range(d+1):
            V=mul(V,[1]*m)
        c=mul(q,V)
        assert len(c)==(d+1)*m and max(map(abs,c))<=2**d
        assert max(V)*len(V)>=m**(d+1)
        witnesses+=1
print(f"PASS: {panels} exact quotient-box count panels, one exact twofold Salem fiber, {witnesses} finite-section growth witnesses")
