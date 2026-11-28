#!/usr/bin/env python3
"""Finite exact checks for guarded localization; use normal Python, not -O."""
from fractions import Fraction as F
from itertools import product
from math import comb
from random import Random

if not __debug__:
    raise RuntimeError("exact replay requires assertions")

z, o, ii = (0, 0), (1, 0), (0, 1)
def plus(a,b):
    return a[0]+b[0], a[1]+b[1]
def scale(a,s):
    return a[0]*s, a[1]*s
def mul(a,b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]
def conj(a):
    return a[0], -a[1]
def norm2(a):
    return a[0]**2+a[1]**2
def gsum(s):
    a=z
    for b in s: a=plus(a,b)
    return a
def term(a,b):
    return mul(conj(a),b)
def kron_input(vectors):
    u=[o]
    for v in vectors:
        # Append a new high-order wire.
        u=[mul(x,y) for y in v for x in u]
    return u
def single(u,i,A):
    return [plus(mul(A[(x>>i)&1][0],u[x&~(1<<i)]),
                 mul(A[(x>>i)&1][1],u[x|(1<<i)]))
            for x in range(len(u))]
def toffoli(u,controls,i):
    mask=sum(1<<j for j in controls)
    return [u[x^((1<<i) if x&mask==mask else 0)] for x in range(len(u))]
def polynomial(coeff,w):
    return sum(c*w**j for j,c in enumerate(coeff))
def p_sum(a):
    return sum(map(norm2,a))
def measurement(u,v,weights):
    return gsum(scale(term(a,b),w) for a,b,w in zip(u,v,weights))

three, four=F(3,5),F(4,5)
rot=(((three,0),(-four,0)),((four,0),(three,0)))
states=[(o,z),(z,o),((three,0),(four,0)),((three,0),(0,four)),
        ((0,four),(-three,0)),((F(1,2),F(1,2)),(F(1,2),-F(1,2)))]
gates=[((o,z),(z,o)),rot,((ii,z),(z,o)),
       (((three,0),(0,four)),((0,four),(three,0)))]
rng=Random(11028)
checks=kept=omitted=0
for _ in range(72):
    n=4
    inds=list(range(1<<n))
    w=[x.bit_count() for x in inds]
    active=tuple(rng.sample(range(n),rng.randrange(1,5)))
    wt=[sum((x>>j)&1 for j in active) for x in inds]
    A=[rng.choice(gates) for _ in range(n)]
    C=[rng.choice(gates) for _ in range(n)]
    target=rng.randrange(n)
    ctr=tuple(i for i in range(n) if i!=target and rng.randrange(2))
    def apply(u):
        for i,g in enumerate(A): u=single(u,i,g)
        u=toffoli(u,ctr,target)
        for i,g in enumerate(C): u=single(u,i,g)
        assert p_sum(u)==1
        return u
    endpoints=[apply(kron_input([rng.choice(states) for i in range(n)]))
               for _ in range(4)]
    R=rng.randrange(1,6)
    # Filter with exact root at 1 and negative high portion.
    coeff=[F(1),-2-F(1,R),1+F(2,R),-F(1,R)]
    f=[polynomial(coeff,t) for t in wt]
    f0=[t==0 for t in wt]
    low=max([abs(polynomial(coeff,t)) for t in range(1,R)]+[0])
    ch=max([abs(polynomial(coeff,t)) for t in range(R,len(active)+1)]+[0])
    for u,v in product(endpoints,repeat=2):
        q=measurement(u,v,f0)
        p_u=sum(norm2(a) for a,t in zip(u,wt) if t==0)
        p_v=sum(norm2(a) for a,t in zip(v,wt) if t==0)
        eu=sum(norm2(a) for a,t in zip(u,wt) if t>=R)
        ev=sum(norm2(a) for a,t in zip(v,wt) if t>=R)
        eta=F(1,2**rng.randrange(1,4))
        h=eta*eta/4
        hat_u=p_u+rng.choice((-h,0,h))
        hat_v=p_v+rng.choice((-h,0,h))
        assert norm2(q)<=p_u*p_v
        if min(hat_u,hat_v)<2*h:
            assert min(p_u,p_v)<3*h and norm2(q)<=eta*eta
            omitted+=1
        else:
            assert min(p_u,p_v)>=h
            ell=max(p_u*eu,p_v*ev)
            high=measurement(u,v,[a if t>=R else 0 for a,t in zip(f,wt)])
            assert norm2(high)<=ch*ch*eu*ev
            assert norm2(high)<=(ch*ell/h)**2
            diff=plus(measurement(u,v,f),scale(q,-1))
            assert norm2(diff)<=(low+ch*ell/h)**2
            kept+=1
        proxy=measurement(u,v,f)
        # Independently expand the mismatch powers as ordered projections.
        expansion=z
        for degree,c in enumerate(coeff):
            for subset in product(active,repeat=degree):
                mask=sum(1<<i for i in set(subset))
                expansion=plus(expansion,scale(measurement(u,v,[x&mask==mask for x in inds]),c))
        assert proxy==expansion
        checks+=1

# Rational 3-4-5 analogue of a two-branch GHZ (prepared coherently),
# where a product event distinguishes the coherent state and its mixture.
u=toffoli([o,z,z,z],(0,),1)
v=toffoli([z,z,z,o],(0,),1)
u=single(u,0,(rot[0],rot[1]))
v=single(v,0,(rot[0],rot[1]))
# Accept the second row of rot, whose amplitudes are 4/5 and 3/5.
coeff=(four,three)
coherent=[plus(scale(a,coeff[0]),scale(b,coeff[1])) for a,b in zip(u,v)]
test=[x&1 for x in range(4)]
coh=measurement(coherent,coherent,test)
mix=plus(scale(measurement(u,u,test),four**2),scale(measurement(v,v,test),three**2))
assert coh==o and mix==(F(337,625),0)
assert checks==1152 and kept>100 and omitted>100
print("PASS",checks,"bilinear ordered-moment identities;",
      kept,"retained guards;",omitted,"discarded guards; coherence 1 vs 337/625")
