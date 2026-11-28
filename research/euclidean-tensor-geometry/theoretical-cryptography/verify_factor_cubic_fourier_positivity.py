#!/usr/bin/env python3
"""Exact Fourier-positivity and Boolean-gap checks using Q(sqrt(2))."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations
from random import Random

if not __debug__:
    raise RuntimeError("Run in normal Python mode.")

def real(x): return (Q(x),Q(0))
Z=real(0)
ONE=real(1)
HALF=real(Q(1,2))
R=(Q(0),Q(1))

def add(U,V): return U[0]+V[0],U[1]+V[1]
def neg(U): return -U[0],-U[1]
def mult(U,V): return U[0]*V[0]+2*U[1]*V[1],U[0]*V[1]+U[1]*V[0]
def power(U,k):
    X=ONE
    while k:
        if k&1: X=mult(X,U)
        k//=2
        U=mult(U,U)
    return X
def sign(U):
    a,b=U
    if not a: return (b>0)-(b<0)
    if not b or (a>0)==(b>0): return (a>0)-(a<0)
    c=a*a-2*b*b
    return ((c>0)-(c<0))*((a>0)-(a<0))
def product(X):
    A=ONE
    for x in X: A=mult(A,x)
    return A
def le(U,V): return sign(add(V,neg(U)))>=0

def from_selectors(E,z):
    out=Q(0)
    for k in range(1<<len(E)):
        V=set()
        a=Q(1)
        for j,S in enumerate(E):
            if k>>j&1:
                a*=z[j]*(1<<len(S))
                V.update(S)
        out+=a/(1<<len(V))
    return out

def from_booleans(E,n):
    C=[sum(1<<v for v in e) for e in E]
    return sum((-1)**sum((x&m)==m for m in C) for x in range(1<<n))

def rec(E,z,qmax):
    V=defaultdict(list)
    for j,e in enumerate(E):
        for a in e: V[a].append(j)
    D=[tuple(T) for T in V.values() if len(T)==2]
    H={a:T for a,T in V.items() if len(T)>=3}
    HA=defaultdict(list)
    for a,T in H.items():
        for e in T: HA[e].append(a)
    b=Counter(e for p in D for e in p)
    A=[mult(real(t),power(R,b[e])) for e,t in enumerate(z)]
    N=len(E)
    Q0={}
    U={}
    pos={}
    f=len(D)
    for e in range(N):
        hs=HA[e]
        k=len(hs)
        if not k:
            assert sign(add(ONE,A[e]))>0 and sign(add(ONE,neg(A[e])))>0
            U[e]=A[e]
            continue
        q=mult(A[e],real(Q(2**k,qmax**(k-1))))
        Q0[hs[0],e]=q
        assert le(q,real(qmax)) and le(neg(q),real(qmax))
        for i,a in enumerate(hs[1:]):
            Q0[a,e]=real(qmax)
            pos[a,e]=f
            f+=1
    for a,T in H.items():
        X=[Q0[a,e] for e in T]
        q=[x if sign(x)>=0 else neg(x) for x in X]
        for i,u in enumerate(q):
            if sign(add(u,neg(ONE)))>0:
                y=mult(add(u,neg(ONE)),product(add(ONE,j) for k,j in enumerate(q) if k!=i))
                assert sign(add(ONE,neg(y)))>0
    edgecount=2*len(D)+sum(map(len,H.values()))+len(U)
    val=Z
    for s in range(1<<f):
        parity=[0]*N
        w=ONE
        for j,(a,b) in enumerate(D):
            t=s>>j&1
            if t:
                parity[a]^=1
                parity[b]^=1
            w=mult(w,add(real(2),R if not t else neg(R)))
        s1={}
        for (a,e),j in pos.items():
            t=(s>>j)&1
            s1[a,e]=t
            parity[e]^=t
        for e in range(N):
            if HA[e]:
                s1[HA[e][0],e]=parity[e]
            else:
                w=mult(w,add(ONE,U[e] if not parity[e] else neg(U[e])))
        for a,T in H.items():
            t=product(add(ONE,Q0[a,e] if not s1[a,e] else neg(Q0[a,e])) for e in T)
            fhat=mult(HALF,add(ONE,t))
            assert sign(fhat)>0
            w=mult(w,fhat)
        assert sign(w)>0
        val=add(val,w)
    val=mult(real(Q(2**N,2**edgecount)),val)
    assert sign(val)>0
    return val

def main():
    rng=Random(168271)
    cnt=0
    holes=0
    for n in range(5,12):
        for rep in range(7):
            D=[0]*n
            L=list(combinations(range(n),3))
            rng.shuffle(L); E=[]
            for e in L:
                if max(D[a] for a in e)>=3: continue
                D1=[D[a]+(a in e) for a in range(n)]
                if any(all(D1[a]==3 for a in p) for p in E+[e]): continue
                E.append(e);D=D1
                if len(E)>=7: break
            if not E: continue
            t=[Q(-1,4)]*len(E)
            a=from_selectors(E,t)
            assert rec(E,t,Q(6,5))==real(a)
            assert Q(from_booleans(E,n),1<<n)==a>0
            holes+=sum(sorted(D[a] for a in e)==[2,3,3] for e in E)
            cnt+=1
    for E,n in (
        ([(0,1,j) for j in range(2,8)],8),
        ([(0,2*j+1,2*j+2) for j in range(7)],15),
        ([(0,1,2,3),(0,1,4,5),(0,1,6,7),(1,2,8,9)],10),
        ([(0,1,7),(0,1,3),(0,2,4),(0,2,5),(0,3,6)],8),
    ):
        z=[Q(-1,2**(len(e)-1)) for e in E]
        a=from_selectors(E,z)
        assert rec(E,z,Q(1))==real(a) and Q(from_booleans(E,n),1<<n)==a>0
        cnt+=1
    regular=[list(combinations(range(4),3)),
             [(0,1,2),(0,3,4),(0,5,6),(1,3,5),(1,4,6),(2,3,6),(2,4,5)]]
    reg=0
    for E in regular:
        for t in [Q(27,125),Q(-27,125)]:
            z=[t]*len(E)
            assert rec(E,z,Q(6,5))==real(from_selectors(E,z))
            reg+=1
    assert holes>0
    print("PASS",{"physical_sign_fixtures":cnt,"(3,3,2)_terms":holes,
                  "regular_real_box_fixtures":reg})

if __name__=="__main__":
    main()
