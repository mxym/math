#!/usr/bin/env python3
"""Check path-pair transfer and the first-jet Laurent/diagonal construction."""
from collections import defaultdict
from itertools import product
import random
import sympy as S

I = (1,0,0,1)
I4 = tuple(int(i==j) for i in range(4) for j in range(4))
def mm(a,b,d):
    return tuple(sum(a[i*d+k]*b[k*d+j] for k in range(d))
                 for i in range(d) for j in range(d))
def kp(a,b):
    return tuple(a[2*i+j]*b[2*k+l] for i,k,j,l in product(range(2),repeat=4))
def add(u,v):
    return tuple(a+b for a,b in zip(u,v))
def neg(u):
    return tuple(-x for x in u)
def sub(u,v):
    return add(u,neg(v))

def sample(n,edges,final,t,H):
    ev = [(u,v,w,tuple(x+t*y+t*t*z for x,y,z in zip(I,w,b)))
          for u,v,w,b in edges]
    P = [[(0,(0,)*4,I)]]
    for h in range(H):
        P.append([(v,add(w,q),mm(A,B,2)) for u,w,A in P[-1]
                  for x,v,q,B in ev if u==x])
    pairs = [defaultdict(int) for h in range(H+1)]
    for a in range(H+1):
        for b in range(H-a+1):
            for u,w,A in P[a]:
                if u not in final: continue
                for v,q,B in P[b]:
                    if v not in final: continue
                    pairs[a+b][sub(w,q)] += sum((x-y)**2 for x,y in zip(A,B))
    D = {(0,(0,)*4):(1,I,I4)}
    counts = []
    for h in range(H+1):
        out={}
        for (u,w),(v,A,B) in D.items():
            if u not in final: continue
            V,X,Y = out.get(w,(0,(0,)*4,(0,)*16))
            out[w]=(V+v,add(X,A),add(Y,B))
        counts.append(out)
        Q={}
        for (u,w),(v,A,B) in D.items():
            for x,y,q,C in ev:
                if u!=x: continue
                key=y,add(w,q)
                V,X,Y=Q.get(key,(0,(0,)*4,(0,)*16))
                Q[key]=(V+v,add(X,mm(A,C,2)),add(Y,mm(B,kp(C,C),4)))
        D=Q
    calc = [defaultdict(int) for h in range(H+1)]
    for a in range(H+1):
        for b in range(H-a+1):
            for u,(n0,X,V) in counts[a].items():
                for v,(n1,Y,W) in counts[b].items():
                    diag = (0,3,12,15)
                    z0=sum(V[j] for j in diag)
                    z1=sum(W[j] for j in diag)
                    calc[a+b][sub(u,v)] += z0*n1+n0*z1-2*sum(x*y for x,y in zip(X,Y))
    assert calc==pairs
    return sum(len(g) for g in pairs),sum(len(r) for r in P)

rng = random.Random(43752)
panels=monomials=paths=0
for case in range(18):
    n = rng.choice((2,3))
    edges = [(rng.randrange(n),rng.randrange(n),
              tuple(rng.randrange(-2,3) for j in range(4)),
              tuple(rng.randrange(-2,3) for j in range(4))) for i in range(4)]
    final = {n-1} if case%2 else {0,n-1}
    # Each length <= 4 coefficient has t-degree <= 16, so 17 samples
    # compare the formal polynomials, not just values at a single t.
    for t in range(-8,9):
        a,b=sample(n,edges,final,t,4)
        monomials+=a
        paths+=b
        panels+=1

chain=0
for M in range(1,10):
    Q=[tuple(rng.randrange(-M,M+1) for i in range(4)) for j in range(15)]
    for word in [Q[:k] for k in range(16)]:
        weight=tuple(sum(w[j] for w in word) for j in range(4))
        small=[tuple((int(x>0)-int(x<0)) if h<abs(x) else 0 for x in w)
               for w in word for h in range(M)]
        assert all(abs(x)<=1 for w in small for x in w)
        assert tuple(sum(w[j] for w in small) for j in range(4))==weight
        assert tuple(sum(1+w[j] for w in small) for j in range(4))==tuple(len(small)+x for x in weight)
        chain+=1

z,t=S.symbols("z t")
# A unary count n on either of two arms with different t^2 labels.
# Both arms pay one entrance edge, so the pair length is 2n+2.
closed=2*t**4*z**4*(1+z**2)/(1-z**2)**3
den=(1-z**2)**3
for n in range(1,40):
    assert 2*n*n==sum(2*(j+1)*(j+2)//2 for j in [n-1,n-2] if j>=0)
p=S.cancel(S.diff(closed,z)/closed)
num,den=S.fraction(p)
assert S.cancel(den*S.diff(closed,z)-num*closed)==0
# Express the lowest Euler coefficient of z*(den*d/dz-num).
low=min(min(m[0] for m,c in S.Poly(f,z).terms())
        for f in (den,-z*num))
ind=S.expand(den).coeff(z,low)*t-S.expand(z*num).coeff(z,low)
assert S.solve(ind,t)==[4]
print("Pair transfer panels / Laurent coefficient slots / visited raw paths:",panels,monomials,paths)
print("Tagged-chain diagonal conversions / exact unary coefficients / lowest ODE order:",chain,39,4)
