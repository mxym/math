"""Exact finite checks for the native depolarized-parameter identities.

The arbitrary-neighborhood escape theorem itself is proved by analytic
inversion and Rouché in the accompanying note, not by numerical tests.
"""
from fractions import Fraction as F
from itertools import product
from random import Random

def cnot(x, a, b):
    return x ^ ((((x >> a) & 1)) << b)

def tof(x, a, b, c):
    return x ^ ((((x >> a) & 1) & ((x >> b) & 1)) << c)

def apply(p, support, op, z):
    mask = sum(1 << i for i in support)
    rotated = [F(0) for _ in p]
    for x,v in enumerate(p):
        rotated[op(x)] += v
    groups = {}
    for x,v in enumerate(rotated):
        y = x & ~mask
        groups[y] = groups.get(y, F(0)) + v
    return [z*v+(1-z)*groups[x & ~mask]/2**len(support)
            for x,v in enumerate(rotated)]

def indep(bias):
    return [product_prob(x,bias) for x in range(1 << len(bias))]

def product_prob(x,bias):
    p = F(1)
    for i,v in enumerate(bias):
        p *= (1+(-1 if x >> i & 1 else 1)*v)/2
    return p

def bias0(p):
    return sum((-1 if x & 1 else 1)*v for x,v in enumerate(p))

def maj(p,z):
    p=apply(p,(0,1),lambda x:cnot(x,0,1),z)
    p=apply(p,(0,2),lambda x:cnot(x,0,2),z)
    return apply(p,(0,1,2),lambda x:tof(x,1,2,0),z)

def Fz(z,a):
    return z*z*((1+2*z)*a-z*a*a*a)/2

def leaf(z,u=200):
    return z**3*(2*z**u-1+z**(2*u+1))/2

def pmul(a,b,cap):
    c={}
    for i,u in a.items():
        for j,v in b.items():
            if i+j <= cap:
                c[i+j]=c.get(i+j,F(0))+u*v
    return c

def coeff_order():
    p={3:F(-1,2)}
    for d in range(10):
        assert min(j for j,z in p.items() if z)==2*d+3
        l=pmul({2:F(1,2),3:F(1)},p,25)
        c=pmul({3:F(-1,2)},pmul(pmul(p,p,25),p,25),25)
        p={j:l.get(j,0)+c.get(j,0) for j in l.keys()|c.keys()}

def main():
    units=[F(-2,3),F(0),F(1,5),F(9,10),F(1),F(5,4)]
    vals=[F(-1),F(-2,5),F(0),F(3,7),F(1)]
    for z in units:
        for A,B,C in product(vals,repeat=3):
            p=maj(indep((A,B,C)),z)
            assert sum(p)==1
            assert bias0(p)==(z**3*(A+B-A*B*C)+z*z*C)/2
        a=leaf(z)
        assert a==bias0(maj(indep((z**200,z**200,-z)),z))
    r=F(9999,10000)
    assert leaf(F(99,100))<0<leaf(r)-F(1,2)
    assert Fz(r,F(1,2))>F(1,2) and Fz(F(1),F(1))==1
    assert F(99,100)**2*(1+2*F(99,100))/2>1
    coeff_order()
    # Confirm the first-contact norm calculation for arbitrary ordered
    # permutations on touched bits, with first-touch batch sizes 1, 2, 3.
    rng=Random(8571)
    for _ in range(48):
        n=6
        z=F(rng.randrange(0,11),10)
        p=[F(1)]+[F(0)]*(2**n-1)
        touched=set()
        bound=F(1)
        for _ in range(15):
            S=tuple(rng.sample(range(n),rng.randrange(1,4)))
            f=len(set(S)-touched)
            if f:
                bound*=z*z+(1-z*z)/2**f
            touched.update(S)
            if len(S)==1:
                op=lambda x:x^(1<<S[0])
            elif len(S)==2:
                op=lambda x:cnot(x,*S)
            else:
                op=lambda x:tof(x,*S)
            p=apply(p,S,op,z)
            assert sum(v*v for v in p)<=bound
    print("750 exact native majority transfer identities and 6 leaf identities")
    print("Exact real gap thresholds and low-degree orders at 10 depths")
    print("720 exact first-contact Hilbert--Schmidt bound checks")

if __name__=="__main__":
    main()
