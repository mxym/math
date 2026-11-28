from collections import defaultdict
from fractions import Fraction as F
from math import gcd,isqrt,lcm
from random import Random

def multiply(P,Q):
    out=defaultdict(F)
    for a,u in P.items():
        for b,v in Q.items():
            out[tuple(x+y for x,y in zip(a,b))]+=u*v
    return dict(out)

def geo(a,m,q=F(1)):
    return {tuple(j*x for x in a):q**j for j in range(m)}

def deweight(P):
    a0=min(P); w=max(P)
    assert all(x==0 for x in a0)
    U={}; Q={}
    for a,p in P.items():
        b=tuple(x-y for x,y in zip(w,a))
        if b not in P:
            return None
        box=p*P[b]/(P[a0]*P[w]); c=isqrt(box.numerator)
        if box.denominator!=1 or c*c!=box.numerator:
            return None
        U[a]=c
        Q[a]=p*P[w]/(P[b]*P[a0])
        assert (p/(P[a0]*c))**2==Q[a]
    return U,Q

def gcd_free(L):
    bases=[]; cols=[]
    for i,r in enumerate(L):
        for b,e in ((r.numerator,1),(r.denominator,-1)):
            if b>1:
                v=[0]*len(L); v[i]=e; bases.append(b); cols.append(v)
    steps=0
    while True:
        hit=None
        for i in range(len(bases)):
            for j in range(i):
                g=gcd(bases[i],bases[j])
                if g>1:
                    hit=(i,j,g); break
            if hit is not None:
                break
        if hit is None:
            return bases,cols,steps
        i,j,g=hit
        b,bj=bases[i],bases[j]; v,vj=cols[i],cols[j]
        for z in [i,j]:
            del bases[z]; del cols[z]
        bases.append(g); cols.append([x+y for x,y in zip(v,vj)])
        if b>g:
            bases.append(b//g); cols.append(v)
        if bj>g:
            bases.append(bj//g); cols.append(vj)
        steps+=1

def compatible(Q):
    # For pairwise coprime bases, each exponent pattern must extend to a rational linear functional.
    S=list(Q); Bs,vs,steps=gcd_free([Q[x] for x in S])
    assert all(gcd(x,y)==1 for i,x in enumerate(Bs) for y in Bs[:i])
    for i,x in enumerate(S):
        r=F(1)
        for b,v in zip(Bs,vs):
            r*=F(b)**v[i]
        assert r==Q[x]
    A=[list(map(F,x))+[F(v[i]) for v in vs] for i,x in enumerate(S)]
    D=len(S[0]); H=len(A[0]); rank=0
    for j in range(D):
        z=next((i for i in range(rank,len(S)) if A[i][j]),None)
        if z is None:
            continue
        A[rank],A[z]=A[z],A[rank]
        p=A[rank]; p[:]=[x/p[j] for x in p]
        for i in range(len(S)):
            if i!=rank and A[i][j]:
                A[i]=[x-A[i][j]*y for x,y in zip(A[i],p)]
        rank+=1
    return all(not any(a[D:H]) for a in A[rank:]),steps

rng=Random(8842)
panels=points=splits=0
for d in (1,2,3):
    for j in range(20):
        P={(0,)*d:F(1)}; V=P.copy()
        tilt=(F(2,3),F(3,5),F(15,14))[:d]
        for _ in range(j%5+1):
            a=(rng.randint(1,8),)+tuple(rng.randint(-3,3) for t in range(d-1))
            m=rng.randint(2,4); q=F(1)
            for z,x in zip(tilt,a):
                q*=z**x
            P=multiply(P,geo(a,m,q)); V=multiply(V,geo(a,m))
        # Independent normalization by its total mass.
        total=sum(P.values())
        W={a:p/total for a,p in P.items()}
        U,Q=deweight(W); assert U==V
        good,k=compatible(Q); assert good
        panels+=1; points+=len(U); splits+=k

P=multiply(geo((2**160,1),3,F(2)),geo((1,4),3,F(16)))
U,Q=deweight(P); assert compatible(Q)[0]
bad={(0,):F(1),(1,):F(3),(2,):F(4),(3,):F(16,3),(4,):F(16)}
U,Q=deweight(bad); assert set(U.values())=={1} and not compatible(Q)[0]
assert deweight({(0,):F(1),(1,):F(2),(2,):F(3),(3,):F(1)}) is None

# Binary exponents never expanded; sign and cancellation judged in the gcd-free coordinates.
L=[F(36,25),F(6,5),F(125,216),F(25,18)]
Bs,vs,k=gcd_free(L)
M=2**201+12
assert all(3*M*v[0]-3*M*v[1]+M*v[2]==0 for v in vs)
assert any(3*M*v[0]-3*M*v[1]+(M+1)*v[2]!=0 for v in vs)

P=multiply(multiply(geo((2,),6),geo((3,),2)),geo((1,),5))
C={(j,):F(1) for j in (0,2,3,4,6)}
assert P==multiply(geo((1,),12),C)
assert not any(target%source==0 for target in [5] for source in [2,3])
print("common-tilt panels / positive positions / gcd refinements / special checks:",panels,points,splits,5)
