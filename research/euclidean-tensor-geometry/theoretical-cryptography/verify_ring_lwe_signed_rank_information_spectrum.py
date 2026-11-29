#!/usr/bin/env python3
"""Exact finite witnesses for the signed Schur inequality and its corollaries."""
from fractions import Fraction as F
from itertools import product
from math import prod
from random import Random

rng=Random(47295)


def rank(M):
    A=[[F(x) for x in row] for row in M]
    k=0
    for j in range(len(A[0])):
        h=next((i for i in range(k,len(A)) if A[i][j]),None)
        if h is None:continue
        A[k],A[h]=A[h],A[k]
        t=A[k][j]
        A[k]=[v/t for v in A[k]]
        for i in range(k+1,len(A)):
            f=A[i][j]
            A[i]=[u-f*v for u,v in zip(A[i],A[k])]
        k+=1
    return k


def schur():
    got=0
    for d in range(3,19):
        Q=[[i-j for j in range(d)] for i in range(d)]
        assert rank(Q)==2
        F0=[[abs(v) for v in r] for r in Q]
        assert rank(F0)==d
        a=[sum(r) for r in F0]
        b=[sum(r) for r in zip(*F0)]
        assert sum(F(Q[i][j]**2,a[i]*b[j]) for i,j in product(range(d),repeat=2))<=2
        got+=1
    for _ in range(160):
        n,m,r=[rng.randrange(2,8) for i in range(3)]
        A=[[rng.randrange(-9,10) for j in range(r)] for i in range(n)]
        B=[[rng.randrange(-9,10) for j in range(m)] for i in range(r)]
        Q=[[sum(x*y for x,y in zip(a,b)) for b in zip(*B)] for a in A]
        aa=[sum(abs(x) for x in r) for r in Q]
        bb=[sum(abs(x) for x in r) for r in zip(*Q)]
        sr=sum(F(Q[i][j]**2,aa[i]*bb[j]) for i,j in product(range(n),range(m))
               if aa[i] and bb[j])
        assert sr<=rank(Q)<=r
        got+=1
    return got


def signed_tails():
    count=hi=0
    for n in (3,7,16,64):
        pts=list(product(range(n),repeat=2))
        Q=[[F((i+1)*(j-2),n**4) for j in range(n)] for i in range(n)]
        a=[sum(abs(x) for x in r) for r in Q]
        b=[sum(abs(x) for x in r) for r in zip(*Q)]
        m=sum(a)
        r=rank(Q)
        profiles=[]
        profiles.append([[F(int(i==j),n) for j in range(n)] for i in range(n)])
        pp=[[1+rng.randrange(20) for j in range(n)] for i in range(n)]
        h=sum(sum(x) for x in pp)
        profiles.append([[F(v,h) for v in row] for row in pp])
        for P in profiles:
            pL=[sum(r0) for r0 in P]
            pR=[sum(r0) for r0 in zip(*P)]
            plus=sum(max(P[i][j]-Q[i][j],0) for i,j in pts)
            for eps,K,E in ((F(1,5),F(2),F(3,2)),(F(1,20),F(3,2),F(2))):
                B=[(i,j) for i,j in pts if P[i][j]>(r/eps)*K**2*E*pL[i]*pR[j]]
                very=[(i,j) for i,j in pts if abs(Q[i][j])>(r/eps)*a[i]*b[j]]
                assert sum(abs(Q[i][j]) for i,j in very)<=eps
                assert sum(pL[i]*pR[j] for i,j in B)<=eps/(r*K*K*E)
                assert sum(P[i][j] for i,j in B)<=plus+eps+2*m/K+1/E
                hi+=len(B)
                count+=1
    assert hi
    return count,hi


def quantum_outputs():
    count=0
    for d in (1,2,3):
        n,m=d*d+2,d*d+1
        for _ in range(20):
            # Factor amplitudes with Gaussian integer entries.
            A=[[(rng.randrange(-3,4),rng.randrange(-3,4)) for j in range(d)] for i in range(n)]
            B=[[(rng.randrange(-3,4),rng.randrange(-3,4)) for j in range(d)] for i in range(m)]
            def amp(a,b):
                real=sum(x*u-y*v for (x,y),(u,v) in zip(a,b))
                imag=sum(x*v+y*u for (x,y),(u,v) in zip(a,b))
                return real*real+imag*imag
            target=[[amp(a,b) for b in B] for a in A]
            assert rank(target)<=d*d
            count+=1
    return count


def output_telescope():
    from collections import defaultdict
    q=3; d=4
    allx=list(product(range(q),repeat=d))
    C=[(u,u,2*u%q,u) for u in range(q)]
    P={}
    shape=[(11,2,5),(7,5,1),(9,4,2),(5,2,6)]
    K={x:prod(F(row[i],sum(row)) for i,row in zip(x,shape)) for x in allx}
    for x in allx:
        P[x]=sum(K[tuple((u-v)%q for u,v in zip(x,c))] for c in C)/len(C)
    at_least=q*min(F(u,sum(row)) for row in shape for u in row)
    ds=min(sum(int(v!=0) for v in x) for x in allx if any(x)
           and all(sum(u*v for u,v in zip(x,c))%q==0 for c in C))
    assert ds==2
    checked=0
    for s in (1,2):
        for _ in range(64):
            while True:
                B=[[rng.randrange(q) for j in range(d)] for i in range(s)]
                # Field rank for s=1 or 2 via enumerating image values.
                proj=lambda x:tuple(sum(u*v for u,v in zip(row,x))%q for row in B)
                if len({proj(x) for x in allx})==q**s:break
            m=defaultdict(F)
            for x,v in P.items():m[proj(x)]+=v
            assert max(abs(q**s*v-1) for v in m.values())<=(q**s-1)*(1-at_least)**ds
            checked+=1
    def marginal(J):
        a=defaultdict(F)
        for x,v in P.items():a[tuple(x[i] for i in J)]+=v
        return a
    E=(0,1,2,3)
    e0=(0,1); e1=(2,3)
    m0,m1=marginal(e0),marginal(e1)
    one=[marginal((i,)) for i in E]
    for x,v in P.items():
        x0,x1=x[:2],x[2:]
        p0=one[0][(x[0],)]*one[1][(x[1],)]
        p1=one[2][(x[2],)]*one[3][(x[3],)]
        assert v/(m0[x0]*m1[x1])*(m0[x0]/p0)*(m1[x1]/p1)==v/(p0*p1)
        for c in C:
            z=tuple((u-v)%q for u,v in zip(x,c))
            assert q**d*v>=q**(d-1)*K[z]
        checked+=1
    return checked


if __name__=="__main__":
    print("PASS signed Schur / one-shot tails / local quantum squared ranks / output telescope =",
          schur(),signed_tails(),quantum_outputs(),output_telescope())
