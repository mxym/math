#!/usr/bin/env python3
"""Finite exact checks of selector mass, matroid certificates and amplitude."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import prod
from random import Random

if not __debug__:
    raise RuntimeError("Run in normal Python mode.")

Z=(F(0),F(0)); ONE=(F(1),F(0))
def imul(x,q):return (x,(-x[1],x[0]),(-x[0],-x[1]),(x[1],-x[0]))[q%4]
def plus(x,y):return x[0]+y[0],x[1]+y[1]
def scale(x,a):return x[0]*a,x[1]*a
def norm(z):return z[0]**2+z[1]**2
def par(x):return x.bit_count()&1

def basis_mask(C,M,k):
    return len({s&M for s in C})==1<<k
def rank(V):
    piv={}
    for x in V:
        while x and (j:=x.bit_length()-1) in piv:x^=piv[j]
        if x:piv[x.bit_length()-1]=x
    return len(piv)
def inds(M):return [i for i in range(M.bit_length()) if M>>i&1]

def submasks(M):
    s=M
    while True:
        yield s
        if s==0:return
        s=(s-1)&M

def prepare(A):
    m=len(A); E=(1<<m)-1
    vals=[0]*(1<<m)
    for s in range(1,1<<m):
        t=s&-s; vals[s]=vals[s^t]^A[t.bit_length()-1]
    C=[s for s,b in enumerate(vals) if b==0]
    k=len(C).bit_length()-1
    assert len(C)==1<<k
    assert k==m-rank(A)
    return m,E,vals,C,k

def union_feasible(good,S):
    return any(good[I] and good[S^I] for I in submasks(S))

def sum_raw(fiber,d,r=None):
    V=F(0)
    for s in fiber:
        V+=prod(t for i,t in enumerate(d) if (r is None or r>>i&1) and s>>i&1)
    return V

def halfnorm_squared(d):
    return (1+d)**2/(1+d*d)

def weighted_delete(d,union,E):
    s=0
    for i in sorted(range(len(d)),key=lambda i:halfnorm_squared(d[i]),reverse=True):
        p=s|(1<<i)
        if union[p]:s=p
    w=lambda s:prod(halfnorm_squared(d[i]) for i in inds(s))
    got=w(s)
    assert got==max(w(M) for M in range(E+1) if union[M])
    return E^s

def ratio_power(t,q):
    if t==1:return F(2)**q
    return (1+t)**q/(1+t**q)

def norm_power(d,I,q):
    return prod((1+t)**(2*q)/(1+t*t)**q if I>>i&1 else
                (F(1,2**q) if t==1 else (1+t**q)**2/(1+t*t)**q)
                for i,t in enumerate(d))

def best_basis(C,k,d,q):
    I=0
    for j in sorted(range(len(d)),key=lambda i:ratio_power(d[i],q)):
        S=I|1<<j
        if basis_mask(C,S,S.bit_count()):I=S
    assert I.bit_count()==k
    return I

def exact_second(fiber,d,I,E):
    J=E^I
    denominator=prod(1+d[j]**2 for j in inds(J))
    num=sum(prod(d[j]**2 for j in inds(J&s)) for s in fiber
            if all(d[j] for j in inds(I&s)))
    return F(num)/denominator

def algebra(rng):
    hits=0; bcases=0; ampl=0
    for c in range(90):
        m=3+c%7; n=1+c%5
        A=[rng.randrange(1<<n) for j in range(m)]
        if c%8==0:
            n=3; A=[1,1,1,2,2,2,4,4]
        m,E,vals,C,k=prepare(A)
        RA=[rank(A[j] for j in inds(S)) for S in range(1<<m)]
        RC=[len({x&S for x in C}).bit_length()-1 for S in range(1<<m)]
        D=max(S.bit_count()-2*RA[S] for S in range(1<<m))
        assert all(k-RC[E^S]==S.bit_count()-RA[S] for S in range(1<<m))
        Pa=[RA[S]==S.bit_count() for S in range(1<<m)]
        Pc=[RC[S]==S.bit_count() for S in range(1<<m)]
        U=[union_feasible(Pa,S) for S in range(1<<m)]
        Uc=[union_feasible(Pc,S) for S in range(1<<m)]
        assert max(S.bit_count() for S in range(1<<m) if U[S])==m-D
        assert max(S.bit_count() for S in range(1<<m) if Uc[S])==2*k-D
        bases=[S for S in range(1<<m) if Pc[S] and S.bit_count()==k]
        opt=min(bases,key=lambda I:k-RC[E^I])
        assert k-RC[E^opt]==D
        w=rng.randrange(1<<m)
        b=vals[w]; fiber=[s for s,z in enumerate(vals) if z==b]
        assert len(fiber)==1<<k
        R=max(range(1<<m),key=lambda S:S.bit_count()-2*RA[S])
        cnt=sum(not ((x^w)&(E^R)) for x in fiber)
        assert F(cnt**2,1<<R.bit_count())==1<<D
        for I in bases:
            # Force an arbitrary attainable complement pattern, keep the
            # proposal-side amplitudes strictly positive.
            rep=fiber[-1]
            r=E^I; c0=sum((v&r)==(rep&r) for v in fiber)
            assert c0==1<<(k-RC[r])
            bcases+=1
        d=[F(rng.randrange(8),rng.randrange(1,8)) for _ in range(m)]
        hits+=D>0
        den=prod(1+t*t for t in d)
        assert sum_raw(fiber,d)**2<=den*(1<<D)
        assert exact_second(fiber,d,opt,E)<=1<<D
        R0=weighted_delete(d,U,E); D0=E^R0
        assert U[D0]
        # Recompute the two-stage second moment exactly, including
        # some affine targets left infeasible by frozen bits.
        free=inds(D0)
        AF=[A[i] for i in free]
        mf,Ef,Zf,Cf,kf=prepare(AF)
        If=next(r for r in range(1<<mf) if r.bit_count()==kf and
                basis_mask(Cf,r,kf) and basis_mask(Cf,Ef^r,kf))
        d0=[d[i] for i in free]
        lam=sum(min(d[i],1)/(1+d[i]) for i in inds(R0))
        sr2=prod(halfnorm_squared(d[i]) for i in inds(R0))
        assert lam<=sr2-1
        second=F(0)
        for h in submasks(R0):
            wR=prod((d[i] if h>>i&1 else 1)/(1+d[i]) for i in inds(R0))
            B0=[s for s,c0 in enumerate(Zf) if (c0^vals[h])==b]
            sec=exact_second(B0,d0,If,Ef)
            assert sec<=1
            second+=wR*sec
        assert second*sr2<=sr2
        for q in (1,2,3,4):
            I=best_basis(C,k,d,q)
            assert norm_power(d,I,q)==min(norm_power(d,S,q) for S in bases)
        ampl+=1
    assert hits>0
    return ampl,hits,bcases

def pauli_exact(n,gates,initial):
    out=[Z]*(1<<n); out[initial]=ONE
    for x,z,t,sgn in gates:
        nex=out[:]
        for a,v in enumerate(out):
            q=1+(x&z).bit_count()+2*(par(z&a)^sgn)
            nex[a^x]=plus(nex[a^x],scale(imul(v,q),t))
        out=nex
    return out

def selector_q(gates,a,s):
    flip=a; q=0
    for i,(x,z,t,sgn) in enumerate(gates):
        if s>>i&1:
            q+=1+(x&z).bit_count()+2*(par(z&flip)^sgn^(t<0))
            flip^=x
    return q%4

def pauli_checks(rng):
    tables=0; reductions=0; dropped=0; lowcert=0; diagonal=0
    for z in range(50):
        n=2+z%3; m=4+z%5
        values=[F(-1),F(1),F(1,2),F(-1,3),F(0),F(2)]
        G=[(rng.randrange(1<<n),rng.randrange(1<<n),rng.choice(values),
            rng.randrange(2)) for _ in range(m)]
        A=[g[0] for g in G]; m,E,vals,C,k=prepare(A)
        d=[abs(g[2]) for g in G]; a=rng.randrange(1<<n)
        P=pauli_exact(n,G,a)
        diagonal+=sum(x==0 for x in A)
        den=prod(1+t*t for t in d)
        for b in range(1<<n):
            fiber=[s for s,c in enumerate(vals) if c==a^b]
            ev=Z
            for s in fiber:
                ev=plus(ev,scale(imul(ONE,selector_q(G,a,s)),prod(d[i] for i in inds(s))))
            assert P[b]==ev
            tables+=1
            if not fiber:continue
            I=best_basis(C,k,d,2)
            J=sum(1<<j for j in range(m) if not (I>>j&1) and d[j]!=1)
            norm0=prod(1+d[i] for i in inds(I))
            est=defaultdict(lambda:Z)
            for s in fiber:
                pr=F(prod(d[i] for i in inds(I&s)))/norm0
                est[s&J]=plus(est[s&J],scale(imul(ONE,selector_q(G,a,s)),pr))
            calc=Z
            eta=F(1,8)
            Ftrim={}
            for v,p in est.items():
                w=norm0*prod(d[j] for j in inds(v))
                calc=plus(calc,scale(p,w))
                if norm(p)>=4*eta**2:Ftrim[v]=p
                else:dropped+=1
            assert calc==ev
            # Use exact F as the incoming table for the trimming fixture.
            assert sum(norm(v) for b,v in est.items() if b not in Ftrim)<=9*eta
            ct=Z
            for v,p in Ftrim.items():ct=plus(ct,scale(p,norm0*prod(d[j] for j in inds(v))))
            # K_2(I)^4 is rational; K_2(I)^2 uses only square-root
            # factors paired here and can be reduced directly.
            Ksq=norm0**2
            for j,t in enumerate(d):
                if not (I>>j&1) and t!=1:Ksq*=1+t*t
            Ksq/=den
            assert Ksq*Ksq==norm_power(d,I,2)
            assert norm(plus(ct,scale(ev,-1)))/den<=9*eta*Ksq
            lowcert+=Ksq<=1
            reductions+=1
    assert dropped>0 and lowcert>0 and diagonal>0
    return tables,reductions,dropped,lowcert,diagonal

def conditioned_checks(rng):
    n=4; tests=0; switched=0
    for it in range(20):
        m=6; G=[]
        for i in range(m):
            x=3 if i<3 else 12
            z=rng.randrange(16)
            t=rng.choice([F(1,37),F(1),F(-2),F(0),F(-1,4),F(3)])
            G.append((x,z,t,rng.randrange(2)))
        D=[abs(g[2]) for g in G]
        R=(1<<min(range(3),key=lambda i:halfnorm_squared(D[i])))|\
          (1<<min(range(3,6),key=lambda i:halfnorm_squared(D[i])))
        d0=prod(1+D[i]*D[i] for i in range(6) if not R>>i&1)
        a=rng.randrange(16)
        fin=pauli_exact(n,G,a)
        out=[Z]*16
        for s in submasks(R):
            v=[Z]*16; v[a]=ONE
            for i,(xm,zm,t,sg) in enumerate(G):
                if (R>>i&1) and not (s>>i&1):continue
                v1=([Z]*16 if R>>i&1 else v[:])
                tt=F(-1 if t<0 else 1) if R>>i&1 else t
                for b,w in enumerate(v):
                    h=1+(xm&zm).bit_count()+2*(par(zm&b)^sg)
                    v1[b^xm]=plus(v1[b^xm],scale(imul(w,h),tt))
                v=v1
            assert sum(norm(w) for w in v)==d0
            w0=prod(D[i] for i in inds(s))
            out=[plus(f,scale(g,w0)) for f,g in zip(out,v)]
            tests+=1; switched+=bool(s)
        assert out==fin
    return tests,switched

if __name__=="__main__":
    rng=Random(963730)
    print("PASS:",algebra(rng),"[rank instances, positive defects, square-proposal bases];",
          pauli_checks(rng),"[Pauli amplitudes, signed fiber folds, trimmed entries,"
           " small certified bounds, diagonal gates];",
          conditioned_checks(rng),"[fixed triple branches, active fixed Paulis]")
