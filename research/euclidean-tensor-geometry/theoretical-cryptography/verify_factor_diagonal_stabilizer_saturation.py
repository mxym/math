#!/usr/bin/env python3
"""Exact finite checks for affine-support algebraic phase saturation."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from random import Random

if not __debug__:
    raise RuntimeError("exact replay requires assertions")

def parity(x): return x.bit_count()&1
def bits(x):
    while x:
        y=x&-x
        yield y
        x^=y
def offset(forms,y):
    return sum((parity(x&y)^c)<<i for i,(x,c) in enumerate(forms))
def walsh(gates,j,odd=None):
    ans={}
    for forms,T in gates:
        k=len(forms); D=1<<k
        for s in range(D):
            a=sum((-1)**parity(x&s)*v[j] for x,v in enumerate(T))
            if not a: continue
            idx=phase=0
            for v in bits(s):
                u,c=forms[v.bit_length()-1]
                idx^=u; phase^=c
            q=((-1)**phase*a*pow(D,-1,odd))%odd if odd else F((-1)**phase*a,D)
            ans[idx]=ans.get(idx,0)+q
    return {k:(v%odd if odd else v) for k,v in ans.items()}

def add(a,b,n):
    for s,c in b.items():a[s]=(a.get(s,0)+c)%n
def times(a,b,n):
    d={}
    for x,u in a.items():
        for y,v in b.items():
            d[x|y]=(d.get(x|y,0)+u*v)%n
    return {s:c for s,c in d.items() if c}
def parity_poly(form,s):
    y,a=form; n=1<<s
    p={0:a}
    for d in range(1,s+1):
        for S in combinations(list(bits(y)),d):
            p[sum(S)]=((1-2*a)*(-2)**(d-1))%n
    return p
def dyadic(s,gates,h,fouri):
    n=1<<s; d={}
    for forms,T in gates:
        P=[parity_poly(x,s) for x in forms]
        for i in range(len(T)):
            c=0
            for j in range(len(T)):
                if j&i==j:c+=(-1)**(i.bit_count()-j.bit_count())*T[j][2]
            if c%n==0: continue
            q={0:c%n}
            for v in bits(i): q=times(q,P[v.bit_length()-1],n)
            add(d,q,n)
    add(d,{k:v*fouri for k,v in h.items()},n)
    return d

def ev(poly,x):
    return sum(c for i,c in poly.items() if i&x==i)

rng=Random(1128)
trials=mass=classes=0
for t in range(250):
    d=rng.randrange(1,9)
    b=rng.randrange(1,4)
    r=rng.choice((1,3,9,15,25))
    s=rng.randrange(2,5)
    q=(1<<s)*r
    v=list(range(1<<d))
    T=[]
    for z in range(rng.randrange(0,7)):
        k=rng.randrange(1,b+1)
        forms=[(rng.choice(v),rng.randrange(2)) for _ in range(k)]
        vals=[(rng.randrange(-3,4),rng.randrange(-3,4),rng.randrange(q)) for _ in range(1<<k)]
        T.append((forms,vals))
    if t%7==0:
        T=T+[(a,[(-u,-v,-w) for u,v,w in c]) for a,c in T]
        h={0:1}
    else:
        h={0:rng.randrange(4)}
        for k in range(d):
            h[1<<k]=rng.randrange(4)
            for l in range(k):
                h[(1<<k)|(1<<l)]=2*rng.randrange(2)
    u=walsh(T,0);w=walsh(T,1);o=walsh(T,2,r) if r>1 else {}
    P=dyadic(s,T,h,q//4)
    assert all(k.bit_count()<=s+b-1 for k,c in P.items() if c)
    x=[0]*(1<<d)
    values=[]
    for y in v:
        tA=tB=0;tC=ev(h,y)*(q//4)
        for forms,G in T:
            a,b1,c=G[offset(forms,y)]
            tA+=a;tB+=b1;tC+=c
        assert sum((-1)**parity(y&i)*c for i,c in u.items())==tA
        assert sum((-1)**parity(y&i)*c for i,c in w.items())==tB
        if r>1: assert sum((-1)**parity(y&i)*c for i,c in o.items())%r==tC%r
        assert ev(P,y)%(1<<s)==tC%(1<<s)
        values.append((tA,tB,tC%q))
    hist=Counter(values)
    const=not any(i and c for A in (u,w,o,P) for i,c in A.items())
    assert (len(hist)==1)==const
    if not const:
        K=max((1<<b)*len(T)+1,1<<(s+b-1))
        assert F(max(hist.values()),len(v))<=1-F(1,K)
        mass+=1
    else: classes+=1
    trials+=1

# Independent tests of field-valued translation support.
supportchecks=0
for p in (3,5,7,11):
    for d in range(1,7):
        coeff={rng.randrange(1<<d):rng.randrange(1,p) for _ in range(7)}
        support=sum(sum((-1)**parity(i&x)*w for i,w in coeff.items())%p!=0 for x in range(1<<d))
        assert support*len(coeff)>=1<<d
        supportchecks+=1

# The sharp odd-root family has exactly one exceptional word.
for d in range(1,10):
    n=1<<d
    L=[sum(parity(x&y) for y in range(1,n))%3 for x in range(n)]
    assert L[0]==0 and len(set(L[1:]))==1 and L[1]!=0
    # Exact squared fidelity for the mean of two cube roots.
    F0=1-3*F(1,n)*(1-F(1,n))
    assert F(1,n)<1-F0 or n==2

assert trials==250 and mass>100 and classes>20 and supportchecks==24
print("PASS",trials,"exact mixed phase constancy checks;",mass,"atom bounds;",classes,"constant cases;",
      supportchecks,"finite-field support checks; nine sharp families")
