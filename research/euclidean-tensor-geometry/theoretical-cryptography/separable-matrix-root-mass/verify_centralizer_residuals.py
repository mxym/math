#!/usr/bin/env python3
"""Check the joint center-class and first deeper residual-layer law."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import prod

I = (1,0,0,1)
Z = (0,0,0,0)
STD = tuple(tuple(int(i == j) for i in range(4)) for j in range(4))


def mul(A,B):
    a,b,c,d=A; e,f,g,h=B
    return a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h


def lin(X,Y,a,b):
    return tuple(a*x+b*y for x,y in zip(X,Y))


def det2(A):
    a,b,c,d=A
    return a*d-b*c


def det(A):
    S = [list(map(Fraction,row)) for row in A]
    ans = Fraction(1)
    for i in range(len(S)):
        pivot = next((j for j in range(i,len(S)) if S[j][i]), None)
        if pivot is None:
            return 0
        if pivot != i:
            S[pivot], S[i] = S[i], S[pivot]
            ans = -ans
        v = S[i][i]
        ans *= v
        for j in range(i+1,len(S)):
            w = S[j][i] / v
            for k in range(i+1,len(S)):
                S[j][k] -= w * S[i][k]
    assert ans.denominator == 1
    return int(ans)


def columns(rows, inds):
    return [[r[j] for j in inds] for r in rows]


def vp(a,p):
    assert a != 0
    ans=0
    while a%p==0:
        ans+=1
        a//=p
    return ans


def value(f,G,mod=None):
    # Cayley-Hamilton reduces polynomial evaluation to remainder a*T+b.
    tr,d = G[0]+G[3],det2(G)
    a,b=0,0
    for c in reversed(f):
        a,b=a*tr+b,c-a*d
        if mod:
            a%=mod
            b%=mod
    A = lin(G,I,a,b)
    return tuple(x%mod for x in A) if mod else A


def mod_rank(A,p):
    a,b,c,d = (x%p for x in A)
    return 2 if (a*d-b*c)%p else int(bool(a|b|c|d))


def centralizer(p,tau,f):
    comm = list(zip(*(lin(mul(tau,E),mul(E,tau),1,-1) for E in STD)))
    rank = next(r for r in range(4,-1,-1) if any(
        det(columns([comm[i] for i in ii],jj))
        for ii in combinations(range(4),r) for jj in combinations(range(4),r)))
    d = 4-rank
    rho, basis = {Z}, []
    # Integral matrices give an independent integral basis modulo p once the
    # exact rational dimension is attained by the reductions.
    for A in sorted(product(range(-5,6),repeat=4),key=lambda v:sum(map(abs,v))):
        B = tuple(x%p for x in A)
        if B not in rho and mul(A,tau)==mul(tau,A):
            basis.append(A)
            rho = {tuple((x+c*y)%p for x,y in zip(U,B)) for U in rho for c in range(p)}
            if len(basis)==d:
                break
    assert len(basis)==d and len(rho)==p**d
    idx,rminor = next((k,det(columns(basis,k))) for k in combinations(range(4),d)
                      if det(columns(basis,k))%p)
    fprime=value([i*f[i] for i in range(1,len(f))],tau)
    vminor=det(columns([mul(fprime,A) for A in basis],idx))
    ell=vp(vminor,p)-vp(rminor,p)
    principal=sum(det(columns([comm[i] for i in ids],ids)) for ids in combinations(range(4),rank))
    delta=vp(principal,p)
    # Independently test the shallow contracted-kernel lemma at h=1,2 when small.
    return d,ell-delta,rho,comm


def inverse(A,M):
    a,b,c,d=A
    s=pow(det2(A),-1,M)
    return d*s % M, -b*s % M, -c*s % M, a*s % M


def orbit(tau,p,j):
    M=p**j
    return {tuple(x%M for x in mul(mul(P,tau),inverse(P,M)))
            for P in product(range(M),repeat=4) if det2(P)%p}


def joint_law(name,p,L,j,D,f,centers):
    qL,M = p**L,p**(L+1)
    jM=p**j
    gi = (p*p-1)*(p*p-p)
    labels={}
    strata=[]
    shallow=0
    for i,tau in enumerate(centers):
        assert value(f,tau)==Z
        d,corr,rho,comm=centralizer(p,tau,f)
        rank=4-d
        units=sum(mod_rank(A,p)==2 for A in rho)
        assert gi%units==0
        bins=Counter(mod_rank(A,p) for A in rho)
        mass=(gi//units)*p**((L-1)*rank+corr)
        strata.append({r:mass*p**rank*a for r,a in bins.items()})
        for a in orbit(tau,p,j):
            assert a not in labels
            labels[a]=i
        # This tests the exact saturated centralizer reduction, rather than
        # merely the full residue centralizer of the reduced matrix.
        if D <= 2:
            H=p**(D+1)
            contracted={tuple(x%p for x in A) for A in product(range(H),repeat=4)
                        if all(sum(x*y for x,y in zip(row,A))%H==0 for row in comm)}
            assert contracted==rho
            shallow+=1
    groups=[Counter() for i in centers]
    for G in product(range(M),repeat=4):
        V=value(f,G,M)
        if any(x%qL for x in V):
            continue
        T=tuple(x%jM for x in G)
        assert T in labels,(name,T)
        i=labels[T]
        groups[i][mod_rank(tuple(v//qL for v in V),p)]+=1
    assert groups==strata,(name,groups,strata)
    print(f"{name}: classes {len(centers)}, shallow {shallow}, bins "+
          " ".join("/".join(str(g.get(i,0)) for i in range(3)) for g in groups))


def main():
    sminus=(-1,0,0,-1)
    split=(1,0,0,-1)
    glued=(1,0,-1,-1)
    joint_law("cubic",2,3,2,1,[0,-1,0,1],
              [Z,I,sminus,(0,0,0,1),(0,0,0,-1),split,glued])
    joint_law("unramified nonmaximal quadratic",2,3,2,1,[-5,0,1],
              [(-1,2,2,1),(0,5,1,0)])
    joint_law("ramified quadratic at improved cutoff",2,4,1,2,[-2,0,1],[(0,2,1,0)])
    joint_law("fourth powers at improved cutoff",2,4,2,2,[-1,0,0,0,1],
              [I,sminus,split,glued,(0,-1,1,0)])


if __name__=="__main__":
    main()
