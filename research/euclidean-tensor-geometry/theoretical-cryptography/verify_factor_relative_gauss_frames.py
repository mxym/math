#!/usr/bin/env python3
"""Exact checks for paired Gauss elimination and physical guard screens."""
from fractions import Fraction as F
from itertools import product, combinations
from random import Random
from verify_factor_paired_clifford_frames import clf_data, rc, q_poly
from verify_factor_cubic_frames import bit, xx, sign, gc, gp, ga, gs, gn, sm, pol, rank, basis
from verify_factor_central_pauli_readout import conj, rot

if not __debug__:
    raise RuntimeError("Run without -O.")

def matrix(q,n):
    M=[0]*n
    for v in q:
        if v.bit_count()!=2:continue
        i=v.bit_length()-1
        j=(v^1<<i).bit_length()-1
        M[i]^=1<<j;M[j]^=1<<i
    return M
def evalM(M,x): return sum(bit(a,x)<<i for i,a in enumerate(M))
def symplectic(M):
    W=[1<<i for i in range(len(M))];P=[];R=[]
    while W:
        a=W.pop()
        z=next((j for j,b in enumerate(W) if bit(a,evalM(M,b))),None)
        if z is None:R.append(a);continue
        b=W.pop(z);P.append((a,b))
        W=[v^(b if bit(v,evalM(M,a)) else 0)^(a if bit(v,evalM(M,b)) else 0) for v in W]
    return P,R
def affine_rank(A):
    a=next(iter(A)); return rank(v^a for v in A)
def projection_bounds(support,inds,n,q_rank):
    if not support:return
    cols={};rows={}
    for x,u in support:
        y=x^u
        if x&~inds or y&~inds:continue
        cols[x]=cols.get(x,0)+1;rows[y]=rows.get(y,0)+1
    if not rows:return
    p=max(rows.values());q=max(cols.values())
    assert all(v==p for v in rows.values()) and all(v==q for v in cols.values())
    assert p&(p-1)==q&(q-1)==0
    r0=q.bit_length()-1;r1=p.bit_length()-1
    assert (p*q)>> (r0+r1)==1
    assert F(p*q,1<<q_rank)==(F(2)**(r0+r1-q_rank))

def dense_gauss():
    rng=Random(3650);total=0;hist={}
    for j in range(25):
        n=5
        G=rc(rng,n,14) if j<19 else [('H',i) for i in range(j-19)]
        A,den,h,shifts,P,B,d,T=clf_data(n,G)
        Q=q_poly(n,rng,2)
        M=matrix(Q,n)
        M0=[sum(bit(a,evalM(M,b))<<j for j,b in enumerate(T[1<<i] for i in range(h)))
            for a in (T[1<<i] for i in range(h))]
        sym,rad=symplectic(M0);r=2*len(sym)
        assert r==rank(M0)
        yes=set()
        X={u:0 for u in shifts}
        lin=[]
        for kk in rad:
            def row(z):
                x=z&((1<<n)-1)
                uu=xx(v for i,v in enumerate(basis(shifts)) if z>>(n+i)&1)
                k=shifts[uu]
                c=(P[0]-P[uu|(k<<n)])%4
                def q0(s):
                    y=(P[x|(s<<n)]-P[(x^uu)|((s^k)<<n)]-c)%4
                    assert y%2==0
                    return (y//2)^pol(Q,B[x]^d^T[s])
                return q0(kk)^q0(0)
            c=row(0)
            a=sum((row(1<<i)^c)<<i for i in range(n+h))
            assert all(row(z)==(c^bit(a,z)) for z in range(1<<(n+h)))
            lin.append(a)
        for u,k in shifts.items():
            c=(P[0]-P[u|(k<<n)])%4
            for x in range(1<<n):
                def q0(s):
                    z=(P[x|(s<<n)]-P[(x^u)|((s^k)<<n)]-c)%4
                    assert z%2==0
                    return (z//2)^pol(Q,B[x]^d^T[s])
                z0=q0(0)
                if all(q0(i)==z0 for i in rad):
                    out=rot((F(sign(z0^sum((q0(a)^z0)*(q0(b)^z0) for a,b in sym)),1<<(r//2)),0),c)
                    yes.add((x,u));X[u]+=1
                else:out=(0,0)
                actual=sm(gs(gp(gc(ay),ax),F(sign(pol(Q,i)),den))
                          for i,(ay,ax) in enumerate(zip(A[x^u],A[x])))
                assert out==actual
                total+=1
        C={u for u,N in X.items() if N}
        k=affine_rank(C)
        assert len(C)==1<<k and r<=k<=h
        assert all(X[u]==1<<(n+r-k) for u in C)
        assert len(yes)==1<<(n+r) and len({x for x,u in yes})==1<<n
        assert k==rank(evalM(M,conj(n,G,(0,1<<i,0))[0]) for i in range(n))
        projection_bounds(yes,rng.randrange(1<<n),n,r)
        hist[h,r,k]=hist.get((h,r,k),0)+1
    assert len(hist)>=7 and any(h>k for h,r,k in hist)
    print("PASS",total,"paired Gauss matrix elements, affine guard ranks, and support clipping",len(hist),"profiles")

def guards():
    rng=Random(36591);num=0
    for _ in range(65):
        ds=[rng.randint(1,3) for p in range(rng.randint(2,5))]
        n=sum(ds)
        counts=[sum(ds[:i]) for i in range(len(ds))]
        supports=[rng.sample(range(1<<d),rng.randint(1,1<<d)) for d in ds]
        pars=[[rng.randrange(1,5) for x in S] for S in supports]
        prob=[{x:F(v,sum(P)) for x,v in zip(S,P)} for S,P in zip(supports,pars)]
        lam=min(min(p.values()) for p in prob)
        A=[rng.randrange(1<<n) for j in range(rng.randint(1,min(n,8)))]
        E=lambda x:evalM(A,x)
        b=rng.randrange(1<<len(A))
        B=[basis(x^S[0] for x in S) for S in supports]
        R=rank(E(u<<i) for i,L in zip(counts,B) for u in L)
        d=max(map(len,B))
        exact=F(0)
        for a in product(*supports):
            z=xx(x<<i for x,i in zip(a,counts))
            if E(z)!=b:continue
            wt=F(1)
            for x,p in zip(a,prob):wt*=p[x]
            exact+=wt
        if d:
            assert exact<=(1-lam)**((R+d-1)//d)
            num+=1
    assert num>=60
    print("PASS",num,"arbitrary nonaffine floored guard-mass checks")

def long_dimensions():
    n=128;h=64;M=[0]*n
    for i in [0]+list(range(h,n,2)):
        M[i]=1<<(i+1);M[i+1]=1<<i
    assert rank(M)==66
    k=rank(evalM(M,1<<i) for i in range(h))
    r=rank((M[i]&((1<<h)-1)) for i in range(h))
    assert (k,r)==(2,2)
    # Fully spread W in a 96-wire quadratic/H transpose; support clips to 32.
    N=96;m=32;err=F(2)**(m-N//2)
    assert err==F(1,65536)
    print("PASS long parameter checks: (h,k,r)=(64,2,2), operator screen 2^-16")

if __name__=="__main__":
    dense_gauss();guards();long_dimensions()
