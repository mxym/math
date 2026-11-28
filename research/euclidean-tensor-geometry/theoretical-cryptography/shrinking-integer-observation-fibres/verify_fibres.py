"""Exact arithmetic checks for shrinking-vector fibres; no floating point."""
from math import isqrt

def raw_first(t):
    s = isqrt(2*t*t) + 1
    a = 16*t**3*s
    b = 16*t**4 + 4*t*t
    ok = (a-1)**2 <= 2*b*b <= (a+1)**2
    return s if ok else None

def fibre(t):
    s = raw_first(t)
    return None if s is None or (s-1)%4 else (s, t*t+(s-1)//4)

def pell(a,b,end):
    x,y = 1,0
    j = 0
    while True:
        x,y = a*x+2*b*y,b*x+a*y
        j += 1
        if y > end:
            return
        assert x*x-2*y*y == 1
        yield j,x,y

limit = 40000
expected = {t:(s,t*t+(s-1)//4) for j,s,t in pell(3,2,limit) if j%2 == 0}
observed = {t:z for t in range(1,limit+1) if (z:=fibre(t)) is not None}
assert expected == observed
assert sorted(observed) == [12,408,13860]

s,t = 1,0
for j in range(1,121):
    s,t = 3*s+4*t,2*s+3*t
    assert s*s-2*t*t == 1
    assert raw_first(t) == s
    assert (fibre(t) is not None) == (j%2 == 0)
    # Omitting the 1/t term from the centre excludes this same Pell point.
    assert (16*t**3*s-1)**2 > 2*(16*t**4)**2

def tiny_affine(t,k):
    q = isqrt(2*k*k)
    for v in (q,q+1):
        x = 16*t*v
        a = 16*t*k
        if (x-1)**2 <= 2*a*a <= (x+1)**2:
            return v
    return None

for t in range(1,10001):
    assert tiny_affine(t,t) is None or tiny_affine(t,t+1) is None
    n = t*t+t
    q = n//4
    zs = [v for v in (q,q+1) if abs(64*t*t*v-16*t*t*n-1) <= 4]
    assert bool(zs) == (t%4 in (0,3))
    if zs:
        assert 4*zs[0] == n

print("exact vector-fibre scan, accepted phases, full individual Pell panels:",limit,len(observed),120)
print("rational grid/irreconcilable intercept panels:",10000,10000)
