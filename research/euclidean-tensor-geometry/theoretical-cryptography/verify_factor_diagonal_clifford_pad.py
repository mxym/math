#!/usr/bin/env python3
"""Exact checks for the protected diagonal Clifford pad."""
from fractions import Fraction as F
from itertools import combinations
from random import Random
import verify_factor_transparent_fault_frames as V
import verify_factor_transfer_mask_sampler as T

if not __debug__: raise RuntimeError("Run without -O")
def dot(x,y):return (x&y).bit_count()&1

def edges(n):return list(combinations(range(n),2))
def mv(n,B,d):
    a=0
    for j,(i,k) in enumerate(edges(n)):
        if B>>j&1:a^=((d>>i&1)<<k)|((d>>k&1)<<i)
    return a
def q(n,B,a):
    return sum((B>>j&1)*(a>>i&1)*(a>>k&1) for j,(i,k) in enumerate(edges(n)))&1

def pad_basis(n,P,U):
    N=len(edges(n))
    return V.kernel([sum(dot(mv(n,1<<k,p),w)<<k for k in range(N))
                     for p in P for w in V.kernel(U,n)],N)

def bdiff(n,F,d):
    return sum((sum(f &(1<<i|1<<j)==(1<<i|1<<j) and dot(f^(1<<i|1<<j),d)
                    for f in F)&1)<<k for k,(i,j) in enumerate(edges(n)))

def rho_distance(W,L):
    return 1-F(1,1<<(len(V.basis(W+L))-len(L)))

def alternating():
    rng=Random(214422)
    trials=0; cases=0
    for _ in range(75):
        n=rng.randrange(2,7)
        p=rng.randrange(n+1)
        P=[]
        while len(P)<p:
            t=rng.randrange(1<<n)
            if V.coor(V.pivots(P),t) is None:P.append(t)
        orth=V.kernel(P,n)
        U=V.basis([V.bv(orth,rng.randrange(1<<len(orth))) for _ in range(rng.randrange(7))])
        M=pad_basis(n,P,U)
        for d in range(1<<n):
            if V.coor(V.pivots(P),d) is not None:continue
            A=V.basis([mv(n,B,d) for B in M])
            B=V.kernel([d] if any(dot(u,d) for u in U) else [d]+P,n)
            assert set(V.subspace(A))==set(V.subspace(B))
            trials+=1
        if n<=4:
            # Compare the constructed kernel against literal all matrices.
            E={B for B in range(1<<len(edges(n))) if all(
               V.coor(V.pivots(U),mv(n,B,p)) is not None for p in P)}
            assert E==set(V.subspace(M))
            cases+=1
    return trials,cases

def derived_phase(n,F,a):
    return sum(a&f==f for f in F)&1

def orbit_psd(n,cubic,d,M):
    C=[derived_phase(n,cubic,a)^derived_phase(n,cubic,a^d) for a in range(1<<n)]
    Q=T.fwht([V.sgn(s) for s in C])
    E={e for e,z in enumerate(Q) if z}
    W=V.basis([e^min(E) for e in E])
    B=bdiff(n,cubic,d)
    assert set(V.subspace(W))==set(V.subspace(V.basis([mv(n,B,1<<i) for i in range(n)])))
    L=V.basis([mv(n,B,d) for B in M])
    polys=V.subspace(L)
    P={a:F(sum(Q[a^v]**2 for v in polys),1<<(2*n)) for a in range(1<<n)}
    expect=1-rho_distance(W,L)
    assert set(P.values())<={0,expect}
    assert sum(P.values())==len(polys)
    pos={a for a,v in P.items() if v}
    assert pos=={e^l for e in E for l in polys}

def single_probe():
    rng=Random(214718)
    count=proj=0
    for j in range(80):
        n=rng.randrange(2,8)
        u=rng.randrange(1,1<<n)
        orth=V.kernel([u],n)
        U=V.basis([V.bv(orth,rng.randrange(1<<len(orth)))
                   for i in range(rng.randrange(0,n+1))])
        q0=len(U)
        M=pad_basis(n,[u],U)
        assert set(V.subspace(U))==set(V.subspace(V.basis([mv(n,b,u) for b in M])))
        cub=[(1<<i)|(1<<k)|(1<<r) for i,k,r in combinations(range(n),3)
             if rng.getrandbits(1)]
        def ws(d):
            B=bdiff(n,cub,d)
            return V.basis([mv(n,B,1<<i) for i in range(n)])
        rank=len(ws(u))
        c=rank+q0-len(V.basis(ws(u)+U))
        D=[]
        for d in range(1<<n):
            W=ws(d)
            L=V.basis([mv(n,B,d) for B in M])
            D.append(rho_distance(W,L))
        v=(F(1,1<<(q0+1))+F(1,1<<n))*(1-F(1,1<<(rank-c)))
        assert sum(D)/(1<<n)==v<=F(1,1<<(q0+1))
        if n<=5:
            orbit_psd(n,cub,rng.randrange(1<<n),M)
            proj+=1
        Bs=V.subspace(M) if len(M)<10 else [V.bv(M,rng.randrange(1<<len(M))) for _ in range(30)]
        for B in Bs[:24]:
            C=rng.choice(Bs);a=rng.randrange(1<<n);d=rng.randrange(1<<n)
            assert q(n,B,a)^q(n,B^C,a^d)==q(n,B,d)^dot(mv(n,B,d),a)^q(n,C,a^d)
        count+=1
    return count,proj

def circuit_check(n,cub,u,U):
    M=pad_basis(n,[u],U)
    C=[("H",j) for j in range(n)]
    G=[("D",*(i for i in range(n) if f>>i&1)) for f in cub]
    C+=G
    for k,B in enumerate(M):
        flag=n+k
        C.extend([("H",flag),("H",flag)])
        C.extend(("D",flag,i,j) for e,(i,j) in enumerate(edges(n)) if B>>e&1)
    C+=G
    O=[i for i in range(n) if u>>i&1]
    C.extend(("H",i) for i in O)
    C.extend(("C",i,O[0]) for i in O[1:])
    h=n+2*len(M)+len(O)
    A=[]
    for w in range(1<<h):
        K={0:1};j=0
        for g in C:
            if g[0]=="H":
                K=V.had(K,g[1],w>>j&1);j+=1
            else:K={y:b*c for x,b in K.items() for y,c in [V.monomial(x,g)]}
        assert h==j
        det=sum(c*c*V.sgn(a&(1<<O[0])) for a,c in K.items())
        r=sum((w>>(n+2*j)&1)<<j for j in range(len(M)))
        B=V.bv(M,r)
        g=V.sgn(dot(w,u)^q(n,B,u))*int(mv(n,B,u)==0)
        assert det==(1<<h)*g
        A.append(g)
    W=[z for z in T.fwht(A) if z]
    assert len(W)==1<<len(U) and set(W)=={1<<(h-len(U))}
    return len(A)

if __name__=="__main__":
    print("PASS alternating-map images/exhaustive kernels:",alternating(),
          "; exact mean and conditional projectors:",single_probe(),
          "; literal pad mask tables:",
          [circuit_check(3,[7],1,U) for U in ([],[2],[2,4])]+[
              circuit_check(3,[7],7,[3])])
