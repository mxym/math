#!/usr/bin/env python3
"""Exact replay of cubic-code Pauli envelopes and overlap rigidity."""
from fractions import Fraction as Q
from random import Random

from verify_factor_cubic_deterministic_output import random_lin, lin, dual, pol, char, sgn, Z
from verify_factor_cubic_global_parity import basis, span

if not __debug__:
    raise RuntimeError("run without -O")

def root_sum(es):
    z=[0]*4
    for e in es:
        e%=8; z[e%4]+=1 if e<4 else -1
    assert z[2]==0 and z[1]==-z[3]
    return tuple(z)

def triple(f,x,a,b,c):
    w=(a,b,c)
    y=sum((-1)**(3-j.bit_count())*f[x^lin(w,j)]
          for j in range(8))%8
    assert y%4==0
    return y//4

def moeb(vals):
    a=vals[:]
    for j in range(len(a).bit_length()-1):
        v=1<<j
        for x in range(len(a)):
            if x&v: a[x]=(a[x]-a[x^v])%8
    return a

def phase_affine(n,k,l,rng,j):
    B=random_lin(n,rng)
    x0=rng.randrange(1<<n)
    base=[2*(z%4) for z in pol(n,2,rng)]
    if j%4==0:
        # Logical cubic with a Cliff-only dependence on the frozen directions.
        q=pol(k,3,rng)
        zz=dual(B)
        f=[(base[y]+q[sum(((zz[l+i]&(y^x0)).bit_count()&1)<<i
                           for i in range(k))])%8 for y in range(1<<n)]
    elif j%4==1 and l:
        z=dual(B)[0]
        f=[base[y]+((z&(y^x0)).bit_count()&1) for y in range(1<<n)]
    else:
        f=pol(n,3,rng)
    E=[x0^lin(B,x) for x in range(1<<(k+l))]
    L=set(span(B[:l]))
    g=[(2*x)%8 for x in pol(n,2,rng)]
    return E,L,B,x0,f,g

def overlap(E,L,g,F,M,h):
    S=set(E)&set(F); T=L&M
    norm=len(E)*len(M)
    raw=root_sum(g[x]-g[x^u]+h[x^u]-h[x] for x in S for u in T)
    return tuple(Q(v,norm) for v in raw)

def one(n,k,l,rng,j):
    E,L,B,x0,f,g=phase_affine(n,k,l,rng,j)
    J={u for u in L if not any(triple(f,x0,u,a,b)
                               for a in B[:k+l] for b in B[:k+l])}
    G=basis(J)
    assert span(G)==J
    d=len(G); e=l-d
    shifts=set(); count=0; exact=0
    fg=[(a+b)%8 for a,b in zip(f,g)]
    ph={x:fg[x] for x in E}
    D=1<<n
    for u in L:
        nstab=0
        for v in range(D):
            x=char(ph,u,v)
            if x in ((len(E),0,0,0),(-len(E),0,0,0)):
                nstab+=1
            count+=1
        if nstab: shifts.add(u)
        assert nstab==(1<<(n-k-l) if u in J else 0)
        exact+=nstab
    assert shifts==J and exact==1<<(n-k-e)
    # Rewrite in coordinates putting the surviving shifts first.
    H=basis(G+B[:l])+B[l:k+l]
    assert len(H)==k+l
    V=[x0^lin(H,t) for t in range(1<<(k+l))]
    ff=[f[x]%8 for x in V]
    term=moeb(ff)
    mask=(1<<d)-1
    for idx,w in enumerate(term):
        r=idx.bit_count()
        assert not w or (r<=3 and w%(1<<max(0,r-1))==0)
        if idx&mask:
            assert r<=2 and w%(1<<r)==0 or not w
    post=[0]*D
    for t,x in enumerate(V):
        post[x]=(g[x]+ff[t]-ff[t&~mask])%8
    E0=set(E)
    for u in J:
        for x in E0:
            assert (post[x^u]-post[x]-fg[x^u]+fg[x])%8==0
    assert overlap(E,L,fg,E,J,post)==(1,0,0,0)
    trials=0; tight=0
    tau=(Q(1,2),Q(1,4),Q(0),Q(-1,4))
    for u in range(6):
        kd=rng.randrange(n+1)
        ld=rng.randrange(n-kd+1)
        F,M,_,_,_,gd=phase_affine(n,kd,ld,rng,3)
        y=overlap(E,L,fg,F,M,gd)
        if y!=(1,0,0,0):
            assert sgn(y)>=0 and sgn(tuple(a-b for a,b in zip(y,tau)))<=0
            if y==tau: tight+=1
        trials+=1
    return count,exact,trials,tight,e

if __name__=="__main__":
    rng=Random(3158)
    cases=checks=stabs=trials=tight=0
    es=set()
    for n in (2,3,4,5,6):
        for j in range(23):
            k=rng.randrange(n+1)
            l=rng.randrange(n-k+1)
            a,b,c,w,e=one(n,k,l,rng,j)
            cases+=1; checks+=a; stabs+=b; trials+=c; tight+=w; es.add(e)
    T=overlap([0,1],{0,1},[0,1],[0,1],{0,1},[0,0])
    assert T==(Q(1,2),Q(1,4),0,Q(-1,4))
    assert 0 in es and max(es)>2
    print("PASS cubic stabilizer envelope: cases/responses/stabilizers/overlaps/saturations:",
          (cases,checks,stabs,trials,tight),"defects:",sorted(es))
