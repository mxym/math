#!/usr/bin/env python3
"""Exact Bell-swap cut laws and biased-block rank screens."""
from fractions import Fraction as F
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError("Do not run with -O")

def add(a,b): return (a[0]+b[0],a[1]+b[1])
def neg(a): return (-a[0],-a[1])
def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def co(a): return (a[0],-a[1])
def ns(a): return a[0]*a[0]+a[1]*a[1]
def total(z):
    r=(0,0)
    for a in z: r=add(r,a)
    return r
def pa(x): return x.bit_count()&1
def sg(x): return 1-2*pa(x)

def bell(v):
    d=len(v)
    norm=sum(map(ns,v))
    p={}
    for x,z in product(range(d),repeat=2):
        amp=total(mul(v[i],v[i^x]) if not pa(i&z)
                  else neg(mul(v[i],v[i^x])) for i in range(d))
        if (b:=ns(amp)):
            p[x,z]=F(b,d*norm**2)
    assert sum(p.values())==1
    return p

def cliff(v,L):
    v=list(v)
    for g,j,k in L:
        a=1<<j; b=1<<k
        if g=="S": v=[(-z[1],z[0]) if i&a else z for i,z in enumerate(v)]
        elif g=="C": v=[v[i^(b if i&a else 0)] for i in range(len(v))]
        elif g=="H":
            for i in range(len(v)):
                if i&a: continue
                p,q=v[i],v[i|a]
                v[i],v[i|a]=add(p,q),add(p,neg(q)) # uniform H root canceled by norm
        else: raise ValueError(g)
    return v

def label(x,z,L):
    for g,j,k in L:
        a=1<<j; b=1<<k
        if g=="S":
            if not x&a: z^=a # symplectic z ^= x, then CC^T is the Pauli Z
        elif g=="H":
            if bool(x&a)!=bool(z&a): x^=a; z^=a
        elif g=="C":
            if x&a: x^=b
            if z&b: z^=a
        else: raise ValueError(g)
    return x,z

def dense_purity(v,S):
    A=[a for a in range(len(v)) if a&S==a]
    B=[b for b in range(len(v)) if b&S==0]
    return F(sum(ns(total(mul(v[a|b],co(v[f|b])) for b in B))
                 for a,f in product(A,repeat=2)),sum(map(ns,v))**2)

def bell_purity(p,L,S,twist=(0,0)):
    u,w=twist
    ans=F(0)
    for (x,z),v in p.items():
        a,b=label(x,z,L)
        ans+=v*sg((a&b&S)^(x&w)^(z&u))
    return ans

def tensor(a,b): return [mul(y,x) for y in b for x in a]
rng=Random(690341)
def gates(n,l):
    if n==1: return [(rng.choice("HS"),0,0) for _ in range(l)]
    A=[]
    for _ in range(l):
        i=rng.randrange(n);j=rng.randrange(n-1)
        A.append((rng.choice("HSC"),i,j+(j>=i)))
    return A

def exact_purity_and_twist(test_plan):
    cases=0; twist_cases=0; p_joins=0; Fourier=0
    for sizes in test_plan:
        vv=[(1,0)]; pp={(0,0):F(1)}
        b0=0
        for b in sizes:
            if b==6: # explicit state for which the Lagrangian mixture fails
                M=(35,13,41,50,28)
                v=[(sg(sum((x&m)==m for m in M)),0) for x in range(1<<b)]
            elif b==0:
                v=[(1,0),(0,0)]; b=1
            else:
                v=[(rng.randrange(-3,4),rng.randrange(-3,4)) for _ in range(1<<b)]
            pr=bell(v)
            for a,c in list(product(range(1<<b),repeat=2))[::1<<max(0,b-2)]:
                hat=sum(k*sg((a&z)^(c&x)) for (x,z),k in pr.items())
                expect=total(mul(co(v[x^a]),v[x]) if not pa(x&c)
                             else neg(mul(co(v[x^a]),v[x]))
                             for x in range(1<<b))
                assert hat == sg(a&c)*F(ns(expect),sum(map(ns,v))**2)
                Fourier+=1
            vv=tensor(vv,v)
            pp={(x|(u<<b0),z|(w<<b0)):p*q for (x,z),p in pp.items()
                  for (u,w),q in pr.items()}
            b0+=b
        assert sum(pp.values())==1
        # The direct full Bell table for the smaller examples can itself check tensorization.
        if b0<=5: assert pp==bell(vv); p_joins+=1
        for _ in range(5):
            L=gates(b0,4*b0+1)
            U=cliff(vv,L)
            S=0 if b0==1 else rng.randrange(1,(1<<b0)-1)
            purity=dense_purity(U,S)
            assert bell_purity(pp,L,S)==purity
            cases+=1
            twists=list(product(range(1<<b0),repeat=2)) if b0<=3 else [
                    (rng.randrange(1<<b0),rng.randrange(1<<b0)) for _ in range(11)]
            for t in twists:
                assert abs(bell_purity(pp,L,S,t))<=purity
                twist_cases+=1
    return cases,twist_cases,p_joins,Fourier

def rank(rows):
    T={}
    for x in rows:
        while x:
            b=x.bit_length()
            if b in T: x^=T[b]
            else: T[b]=x; break
    return len(T)

def rank_screen():
    # A three-point affine-spanning block that does NOT dominate any uniform component.
    p=((0,F(1,4)),(1,F(1,3)),(2,F(5,12)))
    def passn(n):
        return [(sum(x<<(2*i) for i,(x,w) in enumerate(y)),
                 prods(w for x,w in y)) for y in product(p,repeat=n)]
    vals={n:passn(n) for n in range(1,5)}
    g=max(abs(sum(v*sg(u&x) for x,v in p))
          for u in (1,2,3))
    assert g==F(1,2)
    theta=(1+g*g)/2
    cap=1-(1-g)*(1-theta)/2
    counts=[0,0,0]
    for _ in range(44):
        m,n=rng.randrange(1,5),rng.randrange(1,5)
        M=[rng.randrange(1<<(2*n)) for _ in range(2*m)]
        r=rank(M)
        def phase_coeff(q):
            return (rng.randrange(1<<q),[rng.randrange(1<<i) for i in range(q)])
        def loc(x,coeff):
            l,a=coeff
            return (x&l)^sum((pa(x&v) & ((x>>i)&1))<<(i+len(a)) for i,v in enumerate(a))
        # Keeping position and local-pair lanes disjoint makes pa(loc) the GF(2) phase.
        cx,cy=phase_coeff(2*n),phase_coeff(2*m)
        value=F(0)
        for x,px in vals[n]:
            phase_x=loc(x,cx)
            ax=sum(pa(row&x)<<j for j,row in enumerate(M))
            for y,py in vals[m]:
                value+=px*py*sg(phase_x^loc(y,cy)^(y&ax))
        assert value*value<=cap**((r+1)//2)
        counts[0]+=1
        counts[1]+=r>=3
        counts[2]+=bool(value)
    return counts

def prods(z):
    a=F(1)
    for v in z: a*=v
    return a

p=exact_purity_and_twist([ (1,), (2,), (3,), (1,0), (2,0), (2,1,0),
       (1,1,2), (3,0,1), (2,2,1,0), (6,), (6,0,1)])
r=rank_screen()
assert p[0]==55 and p[1]>1100 and p[2]>=8 and p[3]>100
assert r[0]==44 and r[1]>=17 and r[2]>=30
print("PASS Bell cut / linear twists / tensor laws / characteristic Fourier:",*p)
print("PASS independent nonuniform cross-rank cases / rank>=3 / nonzero:",*r)
