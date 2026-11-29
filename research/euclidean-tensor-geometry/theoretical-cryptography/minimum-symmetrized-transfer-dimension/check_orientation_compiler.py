#!/usr/bin/env python3
"""Exact Boolean overlap compiler, rank-one residues, and a positive lift."""
from fractions import Fraction
from itertools import product
from math import isqrt
from random import Random
from sympy import Matrix, Rational, sqrt, simplify, zeros, eye, diag, ones, GramSchmidt


def compile_cnf(n, clauses):
    nsign=n+1+2*len(clauses)
    out=[]
    for j,c in enumerate(clauses):
        a=[0]*nsign
        for literal in c:
            a[abs(literal)]+=1 if literal>0 else -1
        a[0]=-2
        a[n+1+2*j],a[n+2+2*j]=-1,-2
        out.append(a)
    for i in range(n+1):
        if not any(a[i] for a in out):
            for a in out:
                a.append(0)
            nsign+=1
            a=[0]*nsign
            a[i],a[-1]=1,-1
            out.append(a)
    assert all(any(c) for c in zip(*out))
    return out


rng=Random(331)
fixtures=[(1,[(1,1,1)]),(1,[(1,1,1),(-1,-1,-1)]),
          (3,[(1,-1,2),(1,1,-2)]),(3,[(1,2,3)])]
for _ in range(14):
    n,q=rng.randrange(1,4),rng.randrange(1,4)
    C=[tuple(rng.choice((-1,1))*rng.randrange(1,n+1) for i in range(3))
       for j in range(q)]
    fixtures.append((n,C))
raw_tests=valid=rank_tests=0
for n,C in fixtures:
    a=compile_cnf(n,C)
    D=Matrix(a)
    ns=D.cols
    sums={}
    for s in product((-1,1),repeat=ns):
        if not any(sum(t*u for t,u in zip(r,s)) for r in a):
            valid+=1
            if s[0]==1:
                assert s[1:n+1] not in sums
                sums[s[1:n+1]]=s
        raw_tests+=1
    truth={s for s in product((-1,1),repeat=n)
           if all(any(s[abs(l)-1]*(1 if l>0 else -1)==1 for l in c) for c in C)}
    assert set(sums)==truth
    e=eye(D.rows+1)[:,0]
    for j in range(D.cols):
        c=zeros(1,1).col_join(D[:,j])
        H=e*e.T-c*c.T
        K=e*c.T-c*e.T
        assert H.rank()==2 and K.T==-K
        for s in (-1,1):
            R=H+s*K
            assert R.rank()==1 and R+R.T==2*H
            rank_tests+=1
print("CNF panels / literal-sign assignments / valid orientations / rank tests:",
      len(fixtures),raw_tests,valid,rank_tests)


def rootq(x):
    a,b=isqrt(x.numerator),isqrt(x.denominator)
    return Fraction(a,b) if a*a==x.numerator and b*b==x.denominator else None


rad=[2,8,18,3,12,27,Fraction(25,3),5,20]
groups=[]
for i,a in enumerate(map(Fraction,rad)):
    for b,T in groups:
        w=rootq(a/b)
        if w is not None:
            T.append((i,w))
            break
    else:
        groups.append((a,[(i,Fraction(1))]))
checks=0
for s in product((-1,1),repeat=len(rad)):
    test=all(not sum(s[i]*w for i,w in T) for b,T in groups)
    assert test==(simplify(sum(a*sqrt(b) for a,b in zip(s,rad)))==0)
    checks+=1
print("Square-class panels / exact radical signs:",len(groups),checks)

# One exact positive uniform-stationary lift, with fixed rational observer.
n,C=fixtures[0]
a=compile_cnf(n,C)
D=Matrix(a)
s=next(s for s in product((-1,1),repeat=D.cols) if s[0]==1 and D*Matrix(s)==zeros(D.rows,1))
m=D.rows+1
e=eye(m)[:,0]
c=[zeros(1,1).col_join(D[:,i]) for i in range(D.cols)]
factors=[(e-si*ci,e+si*ci) for si,ci in zip(s,c)]
factors += [(u,u) for u in c]
factors += [(eye(m)[:,j],eye(m)[:,j]) for j in range(1,m)]
t0=len(factors)+1
d=isqrt(t0+1)
if d*d<t0+1:
    d+=1
d*=d
t=d-1
nfill=t-len(factors)
factors += [(e, Rational(1-D.cols,nfill)*e)]*nfill
U=Matrix.hstack(*(x for x,y in factors))
V=Matrix.vstack(*(y.T for x,y in factors))
assert U*V==eye(m)
proj=eye(t)-U.T*(U*U.T).inv()*U
kernel=[]
for v in GramSchmidt(U.nullspace(), True):
    r=Matrix([Rational(round(float(x)*10**8),10**8) for x in v])
    kernel.append(proj*r)
T=Matrix.hstack(V,*kernel)
D0=10*(D.cols+D.rows+t+1)
R=1+t*D0*D0
bound=100*(t+1)**2*(R+1)**3
lam=[Rational(i,bound) for i in range(1,t+1)]
M=T.inv()*diag(*lam)*T
w=ones(d,1)/isqrt(d)
h=eye(d)[:,d-1]-w
Q=(eye(d)-2*h*h.T/(h.dot(h)))[:,:d-1]
P=ones(d)/d+Q*M*Q.T
assert min(P)>0 and P*ones(d,1)==P.T*ones(d,1)==ones(d,1)
Y=Q[:,:m]
V=eye(d)
for k in range(7):
    observed=Y.T*V*Y
    direct=sum((l**k*(x*y.T+y*x.T) for l,(x,y) in zip(lam,factors)),zeros(m))
    assert observed+observed.T==direct
    V=V*P
print("Exact positive states / fixed observed coordinates / observed powers:", d,m,7)
