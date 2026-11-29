#!/usr/bin/env python3
"""Exact affine covariance, graph-region and Fourier checks."""
from fractions import Fraction as F
from math import prod
from random import Random
import verify_factor_transparent_fault_frames as V

if not __debug__: raise RuntimeError("Run without -O")

def ket(C,x,w):
    A={x:1};h=0
    for g in C:
        if g[0]=="H":
            A=V.had(A,g[1],w>>h&1)
            h+=1
        else:
            A={y:z*t for x,z in A.items() for y,t in [V.monomial(x,g)]}
    return A,1<<h

def labels(n,C,x):
    L=[x>>i&1 for i in range(n)];h=0
    for op,i,*w in C:
        if op=="H":
            h+=1;L[i]=1<<h
        elif op=="X":L[i]^=1
        elif op=="C":L[w[0]]^=L[i]
    return L,h

def xexp(A,norm,i):
    return F(sum(s*A.get(x^(1<<i),0) for x,s in A.items()),norm)
def zexp(A,norm,i):
    return F(sum(s*s*V.sgn(x&(1<<i)) for x,s in A.items()),norm)

def plus_f(A,norm,mask):
    bins={}
    for x,s in A.items():
        bins[x&~mask]=bins.get(x&~mask,0)+s
    return F(sum(v*v for v in bins.values()),norm<<mask.bit_count())

def arbitrary_one_f(A,norm,i):
    # Test (3|0>+4|1>)/5 on a single retained wire.
    bins={}
    for x,s in A.items():
        b=1<<i
        bins[x&~b]=bins.get(x&~b,0)+s*(4 if x&b else 3)
    return F(sum(v*v for v in bins.values()),25*norm)

def tail_symmetry(n,C,x,o):
    z=1<<o;neg=0
    for j in range(len(C)-1,-1,-1):
        op,i,*w=C[j]
        if op=="H" and z>>i&1:
            L,h=labels(n,C[:j],x)
            return None,L[i]>>1
        if op=="X":
            neg^=z>>i&1
        if op=="C":
            z^=(z>>w[0]&1)<<i
    return V.sgn(neg)*V.sgn(z&x),None

def law(etas):
    return [prod((1-e if w>>i&1 else 1+e)/2 for i,e in enumerate(etas))
            for w in range(1<<len(etas))]

def bound(P,etas,a):
    tv=sum(abs(p-P[w^a]) for w,p in enumerate(P))/2
    bound2=1-prod(1-e*e for i,e in enumerate(etas) if a>>i&1)
    assert tv*tv<=bound2
    return tv

def verify_random():
    r=Random(207123)
    counts=[0,0,0,0]
    for it in range(85):
        n=r.randrange(2,5)
        C=[]
        for j in range(r.randrange(1,10)):
            op=r.choice(["H","H","D","D","C","X"])
            k={"H":1,"D":r.randrange(1,min(n,3)+1),"C":2,"X":1}[op]
            C.append((op,*r.sample(range(n),k)))
        x=r.randrange(1<<n)
        L,h=labels(n,C,x)
        if h>6:continue
        K=1<<h
        y=r.randrange(n)
        a=L[y]>>1;b=L[y]&1
        states=[ket(C,x,w) for w in range(K)]
        norms={u for A,u in states}
        assert norms=={K}
        for w,(A,N) in enumerate(states):
            assert states[w^a][0]=={j:s*V.sgn((j>>y&1)^b) for j,s in A.items()}
            counts[0]+=1
        X=[xexp(A,N,y) for A,N in states]
        assert all(g==-X[w^a] for w,g in enumerate(X))
        Z=[zexp(A,N,y) for A,N in states]
        const,sign=tail_symmetry(n,C,x,y)
        if sign is None:
            counts[1]+=1
            assert set(Z)=={const}
        else:
            counts[2]+=1
            assert all(g==-Z[w^sign] for w,g in enumerate(Z))
        etas=[F(r.randrange(-7,8),7) for _ in range(h)]
        P=law(etas)
        assert sum(P)==1
        assert abs(sum(p*g for p,g in zip(P,X)))<=bound(P,etas,a)
        if sign is not None:
            assert abs(sum(p*g for p,g in zip(P,Z)))<=bound(P,etas,sign)
        mask=r.randrange(1,1<<n)
        B=F(1,1<<mask.bit_count())
        u=[plus_f(A,N,mask) for A,N in states]
        v=[arbitrary_one_f(A,N,y) for A,N in states]
        assert sum(u)/K==B and F(9,25)<=sum(v)/K<=F(16,25)
        for d in range(K):
            for G,beta in ((u,B),(v,F(16,25))):
                val=sum(f*V.sgn(w&d) for w,f in enumerate(G))/K
                assert abs(val)<=beta
                counts[3]+=1
    return tuple(counts)

def majority():
    C=[("H",0),("H",1),("H",2),("C",1,0),("C",2,0),
       ("H",1),("H",2),("D",0,1,2)]
    L,h=labels(3,C,0)
    assert L[0]>>1==7 and h==5
    g=[xexp(*ket(C,0,w),0) for w in range(1<<h)]
    assert all(f==1-2*((w&7).bit_count()>1) for w,f in enumerate(g))
    for e in (F(1,10),F(1,2),F(9,10)):
        P=law([e]*h)
        assert sum(p*f for p,f in zip(P,g))==bound(P,[e]*h,7)==(3*e-e**3)/2
    for t in range(1,7):
        K=1<<t
        circ=[("H",j) for j in range(t)]
        U=[plus_f(*ket(circ,0,w),K-1) for w in range(K)]
        assert U==[F(1)]+[F(0)]*(K-1)
        assert all(sum(v*V.sgn(d&w) for w,v in enumerate(U))/K==F(1,K)
                   for d in range(K))
    for D in range(3,201):
        q=F((D-2)**(D-2),(D-1)**(D-1))
        assert D*q<=F(3,4) and q<=F(1,4) and D*q/(1-q)<=1

if __name__=="__main__":
    majority()
    print("PASS exact covariance masks, constant/antiperiod circuits, coefficient tests:",
          verify_random(),"; sharp majority, 6 catalogue equalities and 198 damping bounds")
