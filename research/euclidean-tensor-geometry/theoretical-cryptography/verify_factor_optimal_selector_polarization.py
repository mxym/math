#!/usr/bin/env python3
"""Exact symplectic polarization, signs, and bounded-bias phase checks."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod
from random import Random

if not __debug__:
    raise RuntimeError("Run in normal Python mode.")

Z=(F(0),F(0)); ONE=(F(1),F(0))
def plus(a,b):return a[0]+b[0],a[1]+b[1]
def scale(a,c):return a[0]*c,a[1]*c
def times(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def cj(a):return a[0],-a[1]
def imul(x,t):return (x,(-x[1],x[0]),(-x[0],-x[1]),(x[1],-x[0]))[t%4]
def norm(a):return a[0]**2+a[1]**2
def par(x):return x.bit_count()&1
def bich(a,b):return par(a&b)
def vector(bits):return sum((1<<i) for i in bits)

def elim(rows,v=None):
    piv={}
    for i,r in enumerate(rows):
        c=1<<i
        while r and (j:=r.bit_length()-1) in piv:
            s,p=piv[j]; r^=s; c^=p
        if r:piv[r.bit_length()-1]=(r,c)
    if v is None:return len(piv)
    w=0
    while v:
        z=piv.get(v.bit_length()-1)
        if z is None:return None
        v^=z[0]; w^=z[1]
    return w

def independent(V):
    B=[]
    for v in V:
        if elim(B,v) is None:B.append(v)
    return B

def fullcols(G,m,i0,i1):
    return [[sum(((g[j]>>i)&1)<<k for k,g in enumerate(G)) for i in range(m)] for j in (i0,i1)]

def qvalue(Q,s):
    c,L,E=Q
    return (c+sum(v for i,v in enumerate(L) if s>>i&1)+
             2*sum(s&e==e for e in E))%4

def rowmult(g,h):
    a,x,z=g; b,u,v=h
    return (a+b+2*bich(z,u))%4,x^u,z^v

def randstab(rng,m):
    C=independent([rng.randrange(1<<m) for _ in range(rng.randrange(m+1))])
    x0=rng.randrange(1<<m)
    Q=(rng.randrange(4),[rng.randrange(4) for _ in range(m)],
       [3<<i for i in range(m-1) if rng.randrange(2)])
    Q=(Q[0],Q[1],[1<<i|1<<j for j in range(m) for i in range(j) if rng.randrange(2)])
    R=[]
    for c in C:
        a=(qvalue(Q,c)-qvalue(Q,0))%4
        z=0
        for i in range(m):
            d=(qvalue(Q,c^(1<<i))-qvalue(Q,1<<i)-a)%4
            assert d in (0,2)
            z|=(d//2)<<i
        R.append((a,c,z))
    for y in independent(w for w in range(1<<m) if not any(bich(w,c) for c in C)):
        R.append((2*bich(x0,y),0,y))
    assert len(R)==m
    r=len(C); V=[Z]*(1<<m)
    for s in range(1<<m):
        if elim(C,s^x0) is not None:V[s]=imul(ONE,qvalue(Q,s))
    for a,x,z in R:
        assert rowmult((a,x,z),(a,x,z))==(0,0,0)
        assert all(V[s^x]==imul(V[s],a+2*bich(z,s)) for s in range(1<<m))
    assert all(rowmult(g,h)==rowmult(h,g) for g,h in combinations(R,2))
    return r,R,V

def gauges(m,Vec,R,t):
    h=vector(i for i,x in enumerate(t) if x)
    y=vector(i for i,x in enumerate(t) if x==2)
    V=[imul(a,-(i&y).bit_count()) for i,a in enumerate(Vec)]
    for i in range(m):
        bit=1<<i
        if not (h&bit):continue
        U=V[:]
        for x in range(1<<m):
            if x&bit:continue
            U[x]=plus(V[x],V[x^bit]); U[x^bit]=plus(V[x],scale(V[x^bit],-1))
        V=U
    G=[]
    for a,x,z in R:
        a-= (x&y).bit_count()
        z^=x&y
        a+=2*(x&z&h).bit_count()
        b=(x^z)&h
        G.append((a%4,x^b,z^b))
    return h.bit_count(),V,G

def random_pair(rng):
    return [[(F(rng.randrange(-4,5),5),F(rng.randrange(-4,5),7))
             for j in range(2)] for i in range(1)][0]

def raw_product(B,s):
    a=ONE
    for i,W in enumerate(B):a=times(a,W[(s>>i)&1])
    return a

def inner(B,V):
    a=Z
    for s,v in enumerate(V):a=plus(a,times(cj(raw_product(B,s)),v))
    return a

def product_gauge(B,t):
    U=[]
    for (a,b),j in zip(B,t):
        if j==0:U.append((a,b));continue
        if j==2:b=imul(b,-1)
        U.append((plus(a,b),plus(a,scale(b,-1))))
    return U

def correct_exponent(G,m,x):
    R=[g[1] for g in G]
    q=0
    for i in range(m):
        if not x>>i&1:continue
        w=elim(R,1<<i)
        g=(0,0,0)
        for j in range(m):
            if w>>j&1:g=rowmult(g,G[j])
        assert g[1]==1<<i
        q+=g[0]+2*bich(g[2],x&((1<<i)-1))
    return q%4

def orientation(A,B,t):
    return [A[i] if j==0 else B[i] if j==1 else A[i]^B[i] for i,j in enumerate(t)]

def sign_gauge_checks(rng):
    totals=0; nontriv=0; phase=0
    for k in range(42):
        m=2+k%5
        r,R,V=randstab(rng,m)
        A,B=fullcols(R,m,1,2)
        orig=[random_pair(rng) for i in range(m)]
        q0=inner(orig,V)
        tests=[tuple(rng.randrange(3) for i in range(m)) for j in range(18)]
        for q in tests:
            cols=orientation(A,B,q)
            d=elim(cols)
            h,Vec,G=gauges(m,V,R,q)
            assert sum(x!=Z for x in Vec)==1<<d
            assert all(norm(a)==F(1<<max(0,r+h-d),1<<max(0,d-r-h)) for a in Vec if a!=Z)
            assert inner(product_gauge(orig,q),Vec)==scale(q0,1<<h)
            totals+=1
            if h:nontriv+=1
            if d==m:
                assert Vec[0]!=Z
                for w in range(1<<m):
                    assert Vec[w]==imul(Vec[0],correct_exponent(G,m,w))
                phase+=1
    assert phase and nontriv
    return totals,nontriv,phase

def csq(t,k):
    den=1+t*t
    return ((1+t)**2/(2*den) if k==0 else max(F(1),t*t)/den if k==1 else F(1))

def complete_checks(rng):
    threes=0; strict=0; partial=0; rvs=0
    for z in range(28):
        m=2+z%4
        r,R,_=randstab(rng,m)
        A,B=fullcols(R,m,1,2)
        d=[F(rng.randrange(8),rng.randrange(1,8)) for i in range(m)]
        feasible=[]
        for t in product(range(3),repeat=m):
            if elim(orientation(A,B,t))==m:
                feasible.append((prod(csq(a,q) for a,q in zip(d,t)),t))
                threes+=1
        v=min(c for c,_ in feasible)
        assert v==min(c for c,t in feasible if 2 not in t)
        origmin=F(1000000)
        for T in product(range(2),repeat=m):
            X=orientation(A,B,T); Zs=orientation(B,A,T)
            r1=elim(X)
            for I in combinations(range(m),r1):
                if elim([X[i] for i in I])!=r1:continue
                assert elim([X[i] if i in I else Zs[i] for i in range(m)])==m
                U=tuple(T[i] if i in I else 1-T[i] for i in range(m))
                K=prod(csq(a,v0) for a,v0 in zip(d,U))
                K0=F(1,1<<r1)
                for i,a in enumerate(d):
                    u=(1+a)**2/(1+a*a); w=max(F(1),a*a)/(1+a*a)
                    if T[i]:u,w=2*w,u/2
                    K0*=u if i in I else w
                assert K==K0
                if not any(T):origmin=min(origmin,K)
                partial+=1
        assert v<=origmin
        strict+=v<origmin; rvs+=1
    assert strict>0
    return rvs,threes,partial,strict

def phase_dp_test(rng):
    # Arbitrary bounded Gaussian-rational local multipliers.  Compare
    # exact small direct means to the maximal-minor completion DP.
    cases=0; incomplete=0; positive=0
    for k in range(48):
        n=3+k%7
        P=[F(rng.randrange(1,6),6) for i in range(n)]
        Q=(rng.randrange(4),[rng.randrange(4) for _ in P],
           [1<<i|1<<j for j in range(n) for i in range(j) if (j%n==1 if k%3==0 else rng.randrange(2))])
        alpha=[[(F(rng.randrange(-3,4),5),F(rng.randrange(-3,4),5)) for z in (0,1)]
               for i in range(n)]
        if k%2==0:
            unit=[ONE,imul(ONE,1),imul(ONE,2),imul(ONE,3),(F(3,5),F(4,5))]
            alpha=[[unit[(2*i+k)%5],unit[(3*i+k+1)%5]] for i in range(n)]
        assert all(norm(v)<=1 for a in alpha for v in a)
        pairs=set(Q[2]); pol=lambda i,j:int((1<<i|1<<j) in pairs and i!=j)
        I,J=[],[]
        def rows(A,B):return [sum(pol(i,j)<<v for v,j in enumerate(B)) for i in A]
        while True:
            r=len(I); U=[i for i in range(n) if i not in I+J]
            e=next(((i,j) for i,j in combinations(U,2)
                    if elim(rows(I+[i],J+[j]))==r+1),None)
            if e is None:break
            i,j=e; I.append(i);J.append(j)
        r=len(I); causal=rows(I,J)
        positive+=r>0; incomplete+=len(U)>1 and r>0
        L={i:elim(causal,rows([i],J)[0]) for i in U}
        R={i:sum(pol(v,i)<<j for j,v in enumerate(I)) for i in U}
        assert all(bich(L[a],R[b])==pol(a,b) for a,b in combinations(U,2))
        E=Z
        for s in range(1<<n):
            hh=imul(ONE,qvalue(Q,s))
            for i,p in enumerate(P):
                b=s>>i&1; hh=times(hh,scale(alpha[i][b],p if b else 1-p))
            E=plus(E,hh)
        D=Z
        W=I+J
        for x in range(1<<len(W)):
            b=sum((1<<j) for h,j in enumerate(W) if x>>h&1)
            a=imul(ONE,qvalue(Q,b))
            for i in W:
                k0=b>>i&1; p=P[i]
                a=times(a,scale(alpha[i][k0],p if k0 else 1-p))
            state={0:a}
            for i in U:
                nxt={}
                k0=(qvalue(Q,b^(1<<i))-qvalue(Q,b))%4
                for u,a in state.items():
                    for t in (0,1):
                        v=u^(L[i] if t else 0)
                        q=t*(k0+2*bich(u,R[i]))
                        h=times(imul(a,q),scale(alpha[i][t],P[i] if t else 1-P[i]))
                        nxt[v]=plus(nxt.get(v,Z),h)
                state=nxt
            D=plus(D,tuple(sum(a[j] for a in state.values()) for j in (0,1)))
        assert E==D and norm(E)**2<=F(7,8)**r
        cases+=1
    assert positive and incomplete
    return cases,positive,incomplete

def simple_values():
    # The relative-i doubled pair with d=3/4: squared normalization
    # strictly decreases from (28/25)^2 to (16 sqrt(2)/25)^2.
    d=F(3,4)
    u2=1/(1+d*d)
    old=(1+d)**2*u2**2
    new=2*u2**2
    assert old==F(784,625)>1>new==F(512,625)
    for i in range(1,17):
        p=F(i,17); s1=1/(2*(p*p+(1-p)**2))
        assert s1==1/(1+(1-2*p)**2)

if __name__=="__main__":
    rng=Random(970359)
    simple_values()
    print("PASS:",sign_gauge_checks(rng),"[gauges, nontrivial, phase-reference full-support];",
          complete_checks(rng),"[tableaux, three-axis transversals, partial gauges, strict improvements];",
          phase_dp_test(rng),"[exact complex phase DPs, positive-rank, cross-weight residual]")
