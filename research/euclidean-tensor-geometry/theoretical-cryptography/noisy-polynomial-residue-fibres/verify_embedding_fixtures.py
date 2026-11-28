"""Rational interval padding and Pell witnesses in Q(sqrt(2))."""
from fractions import Fraction as F
from itertools import product
from math import isqrt


def sign(a,b):
    # Sign of a+b*sqrt(2), using only rational comparisons.
    if not a:
        return (b>0)-(b<0)
    if not b or (a>0)==(b>0):
        return (a>0)-(a<0)
    q = a*a-2*b*b
    return ((q>0)-(q<0)) * (1 if a>0 else -1)


def step(a,b,sgn):
    return a+2*sgn*b,b+sgn*a


def digits(a,b,m):
    return tuple((((abs(k)>>j)&1) if k>=0 else -((abs(k)>>j)&1))
                 for j in range(m) for k in (a,b))


pell = 0
for m in range(2,15):
    a,b,k = 1,0,0
    while True:
        p,t = step(a,b,1)
        if sign(p-2**(m-1),t)>0:
            break
        a,b,k = p,t,k+1
    b=(-1)*b
    assert abs(a*a-2*b*b)==1
    assert abs(a)<2**m and abs(b)<2**m
    ds=digits(a,b,m)
    want=(sum(ds[2*j]*2**j for j in range(m)),
          sum(ds[2*j+1]*2**j for j in range(m)))
    assert (a,b)==want
    assert any(ds)
    s=sign(a,b)
    assert sign(s*a-F(5,2**m),s*b)<=0
    pell+=1

D = 2
box = 27
den = 2**16
root = F(isqrt(2*den*den),den)
rho = root+F(1,den)
U=1+sum(rho**j for j in range(D+1))
gap=1/(4*U)
eta=gap/16
residues = {(a+2*c,b) for a,b,c in product((0,1),repeat=3)}
assert root*root<2<rho*rho
assert F(box,den)<eta

def close_to(a,b,l,u):
    return sign(a-l,b)>=0 and sign(a-u,b)<=0


queries = fake = 0
for shift in [(9,-4),(0,0),(5,-1)]:
    sh0,sh1=shift
    s0 = sh0+sh1*root
    assert F(abs(sh1),den)<eta
    test_points = sorted(residues|{(-1,0)})
    for a,b in test_points:
        y = s0+a+b*root
        # A point interval can deliberately admit a rounded candidate
        # that is outside the exact interval.
        for l,u in [(y-eta/2,y+eta/2),(y,y)]:
            assert u-l<=gap/4
            candidates=[]
            for r0,r1 in product(range(-box,box+1),repeat=2):
                if abs(r0-r1*root)>U+eta:
                    continue
                if not l-s0-2*eta<=r0+r1*root<=u-s0+2*eta:
                    continue
                candidates.append((r0,r1))
            assert len(candidates)<=1
            exact={r for r in candidates if close_to(r[0]+sh0,r[1]+sh1,l,u)}
            want={r for r in residues if close_to(r[0]+sh0,r[1]+sh1,l,u)}
            assert exact&residues==want
            fake += bool(set(candidates)-exact)
            queries += 1
assert fake>0
print(f"PASS: {queries} rational strip and exact-endpoint panels, {fake} rounded false candidates rejected, {pell} signed-binary Pell witnesses")
