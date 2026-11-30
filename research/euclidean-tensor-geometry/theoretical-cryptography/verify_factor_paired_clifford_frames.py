#!/usr/bin/env python3
"""Exact checks of the paired-Clifford shift expansion and physical frame moments."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random
from verify_factor_central_pauli_readout import conj, dense_cliff, hp, mul, rot, apply
from verify_factor_cubic_frames import bit, xx, sign, gc, gp, ga, gs, gn, sm, pol, anf2, rank, basis, frame, frame_push, pshift, make_w

if not __debug__:
    raise RuntimeError("Run without -O.")

def rc(r,n,l):
    return [(g,i,j) if g=='C' else (g,i) for g,i,j in
            ((r.choice(('C','H','S')), *r.sample(range(n),2)) for _ in range(l))]
def inv(G):
    return [h for g in reversed(G) for h in [g]*(3 if g[0]=='S' else 1)]
def phase(p,text): return rot(text,p)
def dc(v,G):
    for g in G:v=dense_cliff(v,g)
    return v

def dense_cols(n,G):
    return [dc([(1,0) if y==x else (0,0) for y in range(1<<n)],G)
            for x in range(1<<n)]

def clf_data(n,G):
    A=dense_cols(n,G)
    fibers=[[y for y,z in enumerate(col) if gn(z)] for col in A]
    # Quotient representatives use the usual highest-pivot row reduction.
    d=fibers[0][0];T=basis(y^d for y in fibers[0]);h=len(T)
    assert h==rank(conj(n,G,(0,1<<i,0))[0] for i in range(n))
    ts={xx(v for j,v in enumerate(T) if a>>j&1):a for a in range(1<<h)}
    assert len(ts)==1<<h
    d=min(fibers[0])
    bs=[min(fibers[1<<i])^d for i in range(n)]
    B=[xx(a for i,a in enumerate(bs) if x>>i&1) for x in range(1<<n)]
    W=gn(A[0][d])
    gnorm=sum(map(gn,A[0]))
    assert W*(1<<h)==gnorm
    P={}
    rotate={phase(k,A[0][d]):k for k in range(4)}
    for x in range(1<<n):
        assert set(fibers[x])=={B[x]^d^t for t in ts}
        for t,s in ts.items():
            P[x|(s<<n)]=rotate[A[x][B[x]^d^t]]
    for x in range(1<<n):
        assert sum(map(gn,A[x]))==gnorm
    # Validate that the chosen affine x,s chart yields Z4 quadratic/even cross terms.
    u=n+h;c=P[0]
    L=[(P[1<<i]-c)%4 for i in range(u)]
    Q=[]
    for i,j in combinations(range(u),2):
        z=(P[1<<i|1<<j]-c-L[i]-L[j])%4
        assert z%2==0
        if z:Q.append(1<<i|1<<j)
    for x,y in P.items():
        assert y==(c+sum(L[i] for i in range(u) if x>>i&1)+2*pol(Q,x))%4
    shifts={x:ts[B[x]] for x in range(1<<n) if B[x] in ts}
    assert len(shifts)==1<<h
    ss=[t for t,s in sorted(ts.items(),key=lambda it:it[1])]
    return A,gnorm,h,shifts,P,B,d,ss

def q_poly(n,r,deg):
    Q=[a for a in range(1<<n) if a.bit_count()<=deg]
    return r.sample(Q,r.randrange(len(Q)+1))

def paired():
    r=Random(364)
    tot=0;hist={}
    for k in range(26):
        n=5
        G=rc(r,n,15) if k<20 else ([('H',i) for i in range(k-20)]+[('C',0,3),('S',2)])
        A,scale,h,shifts,P,B,d,ss=clf_data(n,G)
        Q=q_poly(n,r,4)
        for x in range(1<<n):
            for u in range(1<<n):
                actual=sm(gs(gp(gc(ay),ax),F(sign(pol(Q,i)),scale))
                          for i,(ay,ax) in enumerate(zip(A[x^u],A[x])))
                if u not in shifts:
                    assert actual==(0,0)
                    continue
                eta=shifts[u]
                terms=[]
                for s,t in enumerate(ss):
                    l=(P[x|(s<<n)]-P[(x^u)|((s^eta)<<n)])%4
                    terms.append(phase(l,(sign(pol(Q,B[x]^d^t)),0)))
                assert actual==gs(sm(terms),F(1,1<<h))
                tot+=1
        for u,eta in shifts.items():
            for s in range(1<<h):
                Q0=[(P[x|(s<<n)]-P[(x^u)|((s^eta)<<n)])%4 for x in range(1<<n)]
                c=Q0[0]
                l=sum((((Q0[1<<i]-c)%4)//2)<<i for i in range(n))
                assert all(p==(c+2*bit(x,l))%4 for x,p in enumerate(Q0))
        hist[h]=hist.get(h,0)+1
    assert set(hist)==set(range(6))
    print("PASS",tot,"exact paired matrix elements, all h=0..5 and mod-four phase translations")

def apply_frame(v,M,data,rev=False):
    # F=C D_f A (A affine, f evaluated in the post-A coordinates).
    G,f= data
    p,s,t=M
    if not rev:
        z=[gs(v[t[x]],sign(pol(f,x))) for x in range(len(v))]
        return dc(z,G)
    z=dc(v,inv(G))
    return [gs(z[p[x]],sign(pol(f,p[x]))) for x in range(len(v))]

def pauli_affine(M,a,b,c):
    p,_,t=M
    z=p[a]^p[0]
    d=bit(b,t[0])
    w=sum((bit(b,t[1<<i])^d)<<i for i in range(len(p).bit_length()-1))
    assert all(p[t[x]^a]==x^z and bit(b,t[x])==bit(w,x)^d for x in range(len(p)))
    return z,w,(c+2*d)%4

def physical():
    r=Random(3641)
    ts=0
    for j in range(24):
        n=4
        G0,G1=rc(r,n,8),rc(r,n,10)
        M0,M1=frame(n,r),frame(n,r)
        f0,f1=q_poly(n,r,3),q_poly(n,r,3)
        _,w=make_w(n,[1,2,1],r)
        V=G0+inv(G1)
        _,_,h,shifts,P,B,d,ss=clf_data(n,V)
        Q=hp(n,r.randrange(1<<(2*n)))
        a,b,c=pauli_affine(M1,*Q)
        cP=conj(n,inv(V),(a,b,c))
        def q(y):return pol(f1,y)^pol(f1,y^a)
        i=r.randrange(n);Pa=[(1<<i,0,0),(0,1<<i,0)]
        dense=apply_frame(w,M0,(G0,f0))
        dense=dense_cliff(dense,('H',i))
        dense=apply_frame(dense,M1,(G1,f1),True)
        real=gs(sm(gp(gc(v),u) for v,u in zip(dense,apply(Q,dense))),
                F(1,sum(map(gn,dense))))
        pts=[]
        p,_,t=M0
        for L,R in product(Pa,repeat=2):
            lz=mul(conj(n,inv(G0),L),cP);rz=conj(n,inv(G0),R)
            for u,uc in shifts.items():
                for s,z in enumerate(ss):
                    term=[];shift=None;raw=[]
                    for x in range(1<<n):
                        y=p[x];z0=y^rz[0];z1=z0^u;z2=z1^lz[0]
                        ph=(2*(pol(f0,y)^pol(f0,z2)^bit(y,rz[1])^bit(z1,lz[1])^q(B[z0]^d^z))
                            +rz[2]+lz[2]+P[z0|(s<<n)]-P[z1|((s^uc)<<n)])%4
                        v=t[z2]
                        if shift is None:shift=x^v
                        assert shift==x^v
                        raw.append(ph)
                        term.append(gp(gc(w[v]),phase(ph,w[x])))
                    c0=raw[0]
                    assert all((v-c0)%2==0 for v in raw)
                    A=[((v-c0)%4)//2 for v in raw]
                    q2=anf2(A.__getitem__,n)
                    assert A==[pol(q2,x) for x in range(1<<n)]
                    pts.append(sm(term));ts+=1
        x=gs(sm(pts),F(1,(1<<(h+1))*sum(map(gn,w))))
        assert x==real and real[1]==0
    print("PASS 24 physical H-gate transfers in changing global/cubic frames;",ts,"polynomial path terms")

def rank_local():
    n=20;r=Random(3642)
    for _ in range(40):
        G=rc(r,n,70)
        i,j=r.sample(range(n),2);U=[('H',i),('C',i,j),('S',j),('H',j)]
        V=G+U+inv(G)
        h=rank(conj(n,V,(0,1<<q,0))[0] for q in range(n))
        assert h<=4
    print("PASS 40 conjugated local changes in global Clifford reference coordinates")

if __name__=="__main__":
    paired();physical();rank_local()
