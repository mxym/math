#!/usr/bin/env python3
"""Finite cross-check of arbitrary-cut saturation and invariant reduction."""
from itertools import combinations
from random import Random
from verify_factor_laminar_stabilizer_completion import (
    basis,bits,cn,complement_in,coord,formrank,h,kernel,lin,lookup,orth,sg,sun,
)
if not __debug__:
    raise RuntimeError("run without -O")

def closed(S,As,n):
 T=list(S); goal=[formrank(S,A,n) for A in As]
 while 1:
  old=len(T); vals=list(T)
  for A in As:
   m=A|(A<<n)
   K=kernel([sum(sun(x&m,y,n)<<j for j,x in enumerate(T)) for y in T],len(T))
   vals.extend(lin(T,k)&m for k in K)
  if any(sun(x,y,n) for x,y in combinations(vals,2)): return None
  T=basis(vals)
  if [formrank(T,A,n) for A in As]!=goal:return None
  if len(T)==old:return T

def proj(T,As,n):
 L=complement_in(orth(T,n),T,n); D=lookup(T+L)
 def q(v):return coord(D,v)>>len(T)
 def p(x,y):return sun(lin(L,x),lin(L,y),n)
 ps=[]
 for A in As:
  co=list(bits(A|(A<<n)))
  C=[lin([1<<i for i in co],w) for w in kernel([sum(sun(v,1<<i,n)<<j for j,i in enumerate(co)) for v in T],len(co))]
  U=basis(q(v) for v in C)
  Up=kernel([sum(p(x,1<<j)<<j for j in range(len(L))) for x in U],len(L))
  B=lookup(U+Up)
  ps.append([lin(U,coord(B,1<<i)&((1<<len(U))-1)) for i in range(len(L))])
 return ps,L

def lags(L,n):
 r=len(L)//2
 D=[[]]
 for i in range(r):
  E={}
  for U in D:
   for v in range(1,1<<len(L)):
    if coord(lookup(U),v) is not None: continue
    if any(sun(lin(L,u),lin(L,v),n) for u in U): continue
    H=U+[v]
    key=frozenset(lin(H,a) for a in range(1,1<<len(H)))
    E[key]=H
  D=list(E.values())
 return D

# For finite regressions only. The proof uses polynomial matrix-algebra
# primitives, not exhaustive search for a simple module.
def spin(v,A):
    B=[v]
    for x in B:
        for M in A:
            y=lin(M,x)
            if coord(lookup(B),y) is None:
                B.append(y)
    return B


def simple(B,A):
    return min((spin(lin(B,x),A) for x in range(1,1<<len(B))),key=len)


def orth_symp(B,p,n):
    return kernel([sum(p(x,1<<i)<<i for i in range(n)) for x in B],n)


def sim_action(A,U):
    return [[coord(lookup(U),lin(M,x)) for x in U] for M in A]


def hom(A,B,n):
    cols=n*n
    rows=[]
    for P,Q in zip(A,B):
        for j in range(n):
            for i in range(n):
                l=sum(((P[j]>>k)&1)<<(n*k+i) for k in range(n))
                r=sum(((Q[k]>>i)&1)<<(n*j+k) for k in range(n))
                rows.append(l^r)
    return [[(x>>(n*j))&((1<<n)-1) for j in range(n)] for x in kernel(rows,cols)]


def find_iso(A,p,n):
    sub=[1<<i for i in range(n)]
    done=[]
    while sub:
        U=simple(sub,A)
        if not any(p(x,y) for x,y in combinations(U,2)):
            return U
        sub=[lin(sub,x) for x in kernel([sum(p(u,v)<<i for i,v in enumerate(sub)) for u in U],len(sub))]
        done.append(U)
    for U,W in combinations(done,2):
        if len(U)!=len(W):
            continue
        m=len(U)
        H=sim_action(A,U);J=sim_action(A,W)
        maps=hom(H,J,m)
        if not maps:
            continue
        G=maps[0]
        GW=[lin(W,g) for g in G]
        # Pull back the second simple factor's form and express it through
        # an endomorphism of the first; take its inverse square root.
        orig=[sum(p(u,v)<<j for j,u in enumerate(U)) for v in U]
        orig_index=lookup(orig)
        trans=[coord(orig_index,sum(p(u,v)<<j for j,u in enumerate(GW))) for v in GW]
        e=len(hom(H,H,m))
        C=trans
        for _ in range(e-1):
            C=[lin(C,x) for x in C]
        assert [lin(C,x) for x in C]==trans
        D=lookup(C)
        vec=[u^lin(GW,coord(D,1<<i)) for i,u in enumerate(U)]
        assert all(not p(x,y) for x,y in combinations(vec,2))
        return vec
    return None


def inv_lag(A,p,n):
    if n==0:
        return []
    U=find_iso(A,p,n)
    if U is None:
        return None
    assert all(not p(x,y) for x,y in combinations(U,2))
    assert all(coord(lookup(U),lin(M,x)) is not None for M in A for x in U)
    perp=orth_symp(U,p,n)
    Q=complement_in(perp,U,n//2)
    D=lookup(U+Q)
    def lift(x):return lin(Q,x)
    def pair(x,y):return p(lift(x),lift(y))
    B=[[coord(D,lin(M,u))>>len(U) for u in Q] for M in A]
    ans=inv_lag(B,pair,len(Q))
    if ans is None:
        return None
    return U+[lift(v) for v in ans]


def spin_examples():
    P=[[1,0,4,0],[1,0,6,1],[9,4,4,0],[11,5,14,5]]
    assert all([lin(A,x) for x in A]==A and
               all(sun(x,1<<j,2)==sun(1<<i,y,2) for i,x in enumerate(A) for j,y in enumerate(A))
               for A in P)
    assert inv_lag(P,lambda x,y:sun(x,y,2),4) is None
    PP=[A+[a<<4 for a in A] for A in P]
    pair=lambda x,y:sun(x&15,y&15,2)^sun(x>>4,y>>4,2)
    U=inv_lag(PP,pair,8)
    assert U and len(U)==4 and all(not pair(x,y) for x,y in combinations(U,2))
    assert inv_lag([[0,1]],lambda x,y:sun(x,y,1),2)==[1]


def main():
    spin_examples()
    assert closed([15,15<<4],[3,5],4) is None
    S,As=[15,82],[12,9]  # XXXX, ZXZI; two crossing cuts
    T=closed(S,As,4)
    P,L=proj(T,As,4)
    assert any(lin(P[0],q)!=lin(P[1],p) for p,q in zip(*P))
    answer=inv_lag(P,lambda x,y:sun(lin(L,x),lin(L,y),4),len(L))
    assert answer is not None
    W=T+[lin(L,u) for u in answer]
    assert [formrank(W,A,4) for A in As]==[2,2]
    rng=Random(992631)
    total=bad=noncomm=compatible=0
    for n in range(3,6):
        for _ in range(80):
            S=[1<<(n+j) for j in range(rng.randrange(max(0,n-3),n+1))]
            for _ in range(5*n):
                j=rng.randrange(n); how=rng.randrange(3)
                if how==0:S=[h(v,j,n) for v in S]
                elif how==1:S=[sg(v,j,n) for v in S]
                else:
                    z=rng.choice([i for i in range(n) if i!=j])
                    S=[cn(v,j,z,n) for v in S]
            As=rng.sample(range(1,(1<<n)-1),rng.randint(2,5))
            rhs=[formrank(S,A,n) for A in As]
            L=complement_in(orth(S,n),S,n)
            direct=False
            for U in lags(L,n):
                W=S+[lin(L,u) for u in U]
                if [formrank(W,A,n) for A in As]==rhs:
                    direct=True
                    break
            T=closed(S,As,n)
            if T is None:
                assert not direct
                bad+=1
            else:
                P,L=proj(T,As,n)
                if any(any(lin(H,b)!=lin(J,a) for a,b in zip(H,J)) for H,J in combinations(P,2)):
                    noncomm+=1
                U=inv_lag(P,lambda x,y:sun(lin(L,x),lin(L,y),n),len(L))
                assert (U is not None)==direct
                if U is not None:
                    W=T+[lin(L,u) for u in U]
                    assert len(basis(W))==n and all(not sun(x,y,n) for x,y in combinations(W,2))
                    assert [formrank(W,A,n) for A in As]==rhs
                    compatible+=1
            total+=1
    print("PASS arbitrary-cut cases=%d closure rejects=%d completions=%d noncommuting=%d"
          %(total,bad,compatible,noncomm))


if __name__=="__main__":
    main()
