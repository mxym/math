"""Fixed verification by discriminants, divisor pairs and rational residues."""
from math import gcd,isqrt
from fractions import Fraction as Q

def divs(n):
    out = set()
    for j in range(1,isqrt(n)+1):
        if n % j == 0:
            out.update((j,n//j))
    return sorted(out)

cases = primitive = repeated = 0
for n in range(4,851):
    factors=divs(n)
    for b in range(2,isqrt(n)+1):
        z,v=divmod(n,b)
        a,u=divmod(z,b)
        if a>=b or gcd(a,gcd(u,v))!=1:
            continue
        cases+=1
        d=u*u-4*a*v
        reducible=d>=0 and isqrt(d)**2==d
        realized=False
        for D in factors:
            for r in divs(a):
                E,t=n//D,a//r
                s,w=D-r*b,E-t*b
                if min(s,w)<0 or s*w!=v or r*w+t*s!=u:
                    continue
                realized=True
                gap=min(Q(D,r),Q(E,t))-b
                assert 0 <= a*gap**2 <= v < b
        assert realized==reducible
        primitive+=realized
        repeated+=realized and d==0

def primes(n):
    return [p for p in divs(n) if p>=2 and len(divs(p))==2]

residues = 0
for a in range(1,101):
    ps=primes(a)
    weighted=Q(0)
    for n in range(a):
        h=Q(1)
        for p in ps:
            if n%p==0:
                h*=1-Q(1,p)
        weighted+=1-h
        residues+=1
    independent=Q(1)
    for p in ps:
        independent*=1-Q(1,p*p)
    assert weighted/a == 1-independent
print(f"PASS: {cases} primitive quadratics, {primitive} reducible, {repeated} repeated; {residues} exact profile residues")
