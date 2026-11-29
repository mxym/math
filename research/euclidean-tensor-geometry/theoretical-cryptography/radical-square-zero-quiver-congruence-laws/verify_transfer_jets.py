#!/usr/bin/env python3
"""Exact transfer skeletons, jet dimensions and direct unit-pivot checks."""
from functools import lru_cache
from fractions import Fraction as F
from math import prod,comb,factorial
from itertools import product
from random import Random

def S(x): return sum(t*t for t in x)
def E(x): return sum(t*x[i-1] for i,t in enumerate(x))
def D(x): return S(x)-E(x)

@lru_cache(None)
def children(x):
    d={}
    for rr in product(*(range(a+1) for a in x)):
        y=tuple(a-rr[i]-rr[i-1] for i,a in enumerate(x))
        if min(y)>=0: d.setdefault(y,[]).append(rr)
    return {y:tuple(rr) for y,rr in d.items()}

@lru_cache(None)
def G(q,j):
    return prod((1-F(1,q**i) for i in range(1,j+1)),start=F(1))

def rankweight(q,rr):
    return 1/prod(G(q,a) for a in rr)

def edge(q,b,x,y):
    return F(q)**(b*((S(x)-S(y))//2)-D(y))*sum(rankweight(q,rr) for rr in children(x)[y])

def end(q,b,x):
    g=prod(G(q,a) for a in x)
    if not b: return 1/g
    return sum(q**((S(x)-S(y))//2)*rankweight(q,rr)/prod(G(q,a) for a in y)
               for y,rs in children(x).items() for rr in rs)

@lru_cache(None)
def iterated(q,b,x,m):
    if not m: return end(q,b,x)
    return sum(edge(q,b,x,y)*iterated(q,b,y,m-1) for y in children(x))

@lru_cache(None)
def pathset(x):
    return ((x,),)+tuple((x,)+p for y in children(x) if y!=x for p in pathset(y))

def polys_mul(a,b,M):
    p=[F(0)]*(M+1)
    for i,u in enumerate(a):
        for j,v in enumerate(b):
            if i+j<=M:
                p[i+j]+=u*v
    return p

def series(q,b,x,M):
    seq=[F(0)]*(M+1)
    for p in pathset(x):
        l=len(p)-1
        if l>M: continue
        a=end(q,b,p[-1])*prod(edge(q,b,p[i],p[i+1]) for i in range(l))
        t=[a]
        for y in p:
            z=F(1,q**D(y))
            t=polys_mul(t,[z**k for k in range(M-l+1)],M-l)
        for j,v in enumerate(t): seq[j+l]+=v
    return seq

def top(q,b,x):
    d=min(map(D,children(x)))
    paths=pathset(x)
    z=F(1,q**d)
    beta=max(sum(D(y)==d for y in p) for p in paths)-1
    cc=F(0)
    for p in paths:
        if sum(D(y)==d for y in p)!=beta+1: continue
        l=len(p)-1
        a=end(q,b,p[-1])*prod(edge(q,b,p[i],p[i+1]) for i in range(l))
        a/=z**l*factorial(beta)
        a/=prod(1-F(1,q**D(y))/z for y in p if D(y)!=d)
        cc+=a
    return d,beta,cc

def nu(x): return min(map(S,children(x)))

@lru_cache(None)
def jets(x,L):
    if L<=1: return (S(x)-nu(x))*L//2
    return max(L*((S(x)-S(y))//2)+E(y)+jets(y,L-2) for y in children(x))

def small_diag_checks():
    ds=cs=ats=0
    for q in (2,3,4):
        for b in (0,1):
            for n in ((0,), (1,), (4,), (5,), (2,3), (2,4), (3,3), (1,1,1), (1,2,2), (2,2,2),
                      (1,2,1,2), (2,2,2,2), (0,1,1,1), (0,3,1,2), (1,0,1,2,0), (1,1,1,1,1)):
                ss=series(q,b,n,8)
                assert ss==[iterated(q,b,n,i) for i in range(9)]; ds+=9
                d,k,c=top(q,b,n)
                assert c>0
                if k==0 and all(D(y)==d for y in children(n)):
                    assert iterated(q,b,n,5)*q**(d*5)==c
                elif q==2 and n in ((4,), (5,), (2,3), (0,1,1,1), (0,3,1,2), (1,1,1)):
                    m=100
                    r=iterated(q,b,n,m)*q**(m*d)/m**k
                    assert abs(r/c-1)<F(1,6); ats+=1
                if len(n)==1:
                    h=n[0]%2
                    expect=end(q,b,(h,))*q**(b*((S(n)-h*h)//2))/(factorial(k)*G(q,1)**k)
                    assert d==0 and k==n[0]//2 and c==expect; cs+=1
                if len(n)==2:
                    h=abs(n[0]-n[1])
                    expect=end(q,b,(h,0))*q**(b*((S(n)-h*h)//2))*2**k/(factorial(k)*G(q,1)**k)
                    assert d==h*h and k==min(n) and c==expect; cs+=1
    print("Path-series coefficients / explicit leading constants / finite asymptotic checks:",ds,cs,ats)
    js=gap=core=0
    for size in range(1,6):
        states=product(range(4 if size<=4 else 3),repeat=size)
        for n in states:
            d=min(map(D,children(n)))
            for m in range(6):
                j0=m*(S(n)-d)
                t=min(2*m*D(y)+nu(y) for y in children(n))
                j1=((2*m+1)*S(n)-t)//2
                assert (j0,j1)==(jets(n,2*m),jets(n,2*m+1))
                assert 2*j1<=(2*m+1)*(S(n)-d)
                assert j0<=2*m*E(n)
                js+=2
            gap+=nu(n)>d
            core+=d<D(n)
    print("Exact jet dimensions / dimension-rate gaps / noninitial energy minima:",js,gap,core)

def matmul(A,B,mod):
    return tuple(tuple(sum(a*b for a,b in zip(row,col))%mod for col in zip(*B)) for row in A)

def unit_chart():
    # Ungraded single unit pair. Test the forward parametrization and readback
    # separately, over composite and prime-power rings with no diagonalization.
    rng=Random(40256)
    ff=0
    for mod,prime in ((4,2),(8,2),(9,3),(25,5)):
        for n in (2,3,4,5,6):
            for j in range(35):
                h=n-2
                v=[prime*rng.randrange(mod//prime) for _ in range(n)]
                v[1]=(1+v[1])%mod
                bb=[0,0]+[prime*rng.randrange(mod//prime) for _ in range(h)]
                bb[0]=1
                bb[1]=-sum(v[k]*bb[k] for k in range(n))*pow(v[1],-1,mod)%mod
                z=[[0]*h for _ in range(h)]
                # Build nonzero square-zero minimal remainders with a common
                # floor(L/2) or ceil(L/2) valuation, as appropriate.
                ell=0;t=mod
                while t>1: t//=prime;ell+=1
                step=prime**((ell+1)//2)
                for i in range(h):
                    for k in range(h): z[i][k]=step*rng.randrange(mod//step)
                basis=[(1,)+(0,)*(n-1),tuple(v)]
                basis+=[tuple(int(i==k)-(bb[k] if not i else 0) for i in range(n)) for k in range(2,n)]
                inv=[[0]*n for _ in range(n)]
                for i in range(n):
                    a=int(i==1)*pow(v[1],-1,mod)%mod
                    inv[0][i]=bb[i]
                    inv[1][i]=a
                    for k in range(2,n): inv[k][i]=(int(i==k)-v[k]*a)%mod
                P=tuple(zip(*basis))
                I=tuple(tuple(int(i==k) for k in range(n)) for i in range(n))
                assert matmul(P,inv,mod)==I and matmul(inv,P,mod)==I
                J=[[0]*n for _ in range(n)];J[1][0]=1
                for i in range(h): J[i+2][2:]=z[i]
                X=matmul(matmul(P,J,mod),inv,mod)
                assert all(not c for row in matmul(X,X,mod) for c in row)
                assert [row[0] for row in X]==v
                assert [a*pow(v[1],-1,mod)%mod for a in X[1]]==bb
                assert matmul(matmul(inv,X,mod),P,mod)==tuple(map(tuple,J))
                ff+=1
    print("Exact unit-pivot coordinate round trips:",ff)

if __name__=="__main__":
    small_diag_checks()
    unit_chart()
