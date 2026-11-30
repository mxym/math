"""Exact neutral-sector counterexample at two fixed alternating-frame joins."""
import numpy as np
from math import isqrt
from random import Random
from statistics import median
import sys
from fractions import Fraction as F
from time import perf_counter
from verify_factor_nonflat_matching_gram import matchings, phase
from verify_factor_alternating_fourier_frame import run as fast
from verify_factor_paired_suffix_sectors import refexact

if not __debug__:raise RuntimeError("Use ordinary Python mode.")
P=65521
assert all(P%q for q in range(2,isqrt(P)+1))

def right(n,M,d):
    t=n//2;u,v=[w for w in next(g for g in M[(d-1)%len(M)] if t in g) if w!=t]
    R=np.array([((1<<t)<<n)|z for z in (0,1<<u,1<<v,(1<<u)|(1<<v))],dtype=np.int64)
    A=np.array([1,1,1,-1],dtype=np.int64)
    return R,A

def update(R,A,n,j,g,p,neutral=False):
    # Store twice the local real Pauli-adjoint coefficients; uniform
    # factors of 2 are inverted only in the independent matrix test.
    G=sum(1<<i for i in g)
    C=(R>>n if j&1 else R)&G
    c=(R&(R>>n))&G
    keep=c==0 if neutral else slice(None)
    Rs=[R[keep]];As=[(A*(1+(C==0)))[keep]]
    D=G
    while D:
        X=C&D
        par=((X>>g[0])^(X>>g[1])^(X>>g[2]))&1
        I=(C!=0)&(par==0)
        if neutral:I&=(X==c)
        if np.any(I):
            Rs.append(R[I]^(D if j&1 else D<<n));As.append(A[I]*((-1)**(1+D.bit_count())))
        D=(D-1)&G
    Q=np.concatenate(Rs);B=np.concatenate(As)
    if not len(Q):return Q,B
    o=np.argsort(Q,kind='stable')
    Q=Q[o];X=np.r_[0,np.flatnonzero(Q[1:]!=Q[:-1])+1]
    # At most four predecessor codes per output: one fixed conserved
    # triple, at most four compatible changed triples (one if all zero).
    assert np.max(np.diff(X,append=len(Q)))<=4
    V=np.add.reduceat(B[o],X)%p;c=V!=0
    return Q[X[c]],V[c]
def cut_input(n,M,d,k,p):
    R,A=right(n,M,d)
    for j in range(d-2,k,-1):
        for g in M[j%len(M)]:
            R,A=update(R,A,n,j,g,p)
            assert len(R)<=300_000
    # These gates are disjoint. An odd incoming charge on any one
    # local triple cannot reach an all-neutral output on that triple.
    Z=R&(R>>n);good=np.ones(len(R),dtype=bool)
    for g in M[k%len(M)]:
        good&=(((Z>>g[0])^(Z>>g[1])^(Z>>g[2]))&1)==0
    return R[good],A[good]
def fw(T):
    n=(T.size-1).bit_length()
    for j in range(n):
        Q=T.reshape(-1,2,1<<j);a=Q[:,0].copy();b=Q[:,1].copy()
        Q[:,0]=a+b;Q[:,1]=a-b
def prefix(n,M,k,p):
    X=np.arange(1<<n,dtype=np.int64);R=np.ones(len(X),dtype=np.int64)
    for j in range(k):
        G=M[j%len(M)]
        if not j&1:
            R*=phase(X,G).astype(np.int64);R%=p
            continue
        Q=R.reshape((2,)*n)
        for g in G:
            v=[]
            for i in range(8):
                c=[slice(None)]*n
                for h,w in enumerate(g):
                    u=(i>>h)&1;c[n-1-w]=slice(u,u+1)
                v.append(Q[tuple(c)])
            a=v[0].copy()
            for i,B in enumerate(v[1:],1):
                if i.bit_count()&1:a-=B
                else:a+=B
            a=(a*pow(4,-1,p))%p
            for i,B in enumerate(v):
                if i.bit_count()&1:B+=a
                else:B-=a
                B%=p
    if k&1:fw(R);R%=p
    return R

def grouped_suffix(n,M,d,k,p):
    R,A=cut_input(n,M,d,k,p)
    mask=(1<<n)-1
    control=R>>n if k&1 else R&mask
    o=np.argsort(control,kind='stable');control=control[o];R=R[o];A=A[o]
    if not len(R):return
    div=np.r_[0,np.flatnonzero(control[1:]!=control[:-1])+1,len(R)]
    groups=[]
    for l,r in zip(div[:-1],div[1:]):
        c=int(control[l]);f=0
        for g in M[k%len(M)]:
            w=sum((c>>x)&1 for x in g)
            if 0<w<3:f+=3-w
        groups.append((int(l),int(r),c,f))
    groups.sort(key=lambda z: (-(z[1]-z[0])*(1<<z[3]),z[2]))
    for l,r,c,_ in groups:
        Q,W=R[l:r],A[l:r]
        for g in M[k%len(M)]:
            Q,W=update(Q,W,n,k,g,p,True)
            assert len(Q)<=1<<n
        assert np.all(((Q>>n)&Q)==0)
        if not len(Q):continue
        z=Q&mask if k&1 else Q>>n
        assert np.all((z&c)==0)
        assert np.all((Q>>n if k&1 else Q&mask)==c)
        yield c,z,Q,W

def join_exact(n,M,d,k,cutcap,p=P):
    assert n<=18 and d%2==0 and 0<=k<d-1
    assert (1<<n)*(p-1)**2<1<<63
    G=prefix(n,M,k,p);X=np.arange(len(G),dtype=np.int64)
    seen=0;back=0;groups=0
    for c,z,Q,W in grouped_suffix(n,M,d,k,p):
        # This dense prefix check is diagnostic only; it never
        # evaluates the completed circuit or uses its known bias.
        T=G*G[X^c];fw(T)
        seen+=int(np.count_nonzero(T[z]%p));back+=len(Q);groups+=1
        if seen>cutcap:break
    return seen,back,groups

def parts(n,G):
    C=[1<<i for i in range(n)]
    for B in G:
        for g in B:
            q=0
            for i in g:q|=C[i]
            for i in range(n):
                if (q>>i)&1:C[i]=q
    return set(C)

def rank(rows):
    D={}
    for x in rows:
        while x:
            b=x.bit_length()
            if b not in D:D[b]=x;break
            x^=D[b]
    return len(D)

def linear_charges(n,M,d,k):
    G=[M[j%len(M)] for j in range(d-1)]
    L=parts(n,G[:k]);R=parts(n,G[k:]);C=parts(n,G)
    r=rank(L|R);assert r==len(L)+len(R)-len(C)
    E=(d-2)*n;V=(d-1)*(n//3)
    q=sum(3**(n-i.bit_count()) for i in range(1<<n)
          if all((i&a).bit_count()%2==0 for a in L|R))
    assert r==1 and q==((1<<(2*n))+(1<<n))//2
    return {'left/right components':(len(L),len(R)),
            'internal free charge bits':E-V+len(C),
            'seam charge rank':r,'seam weighted label count':q}

def character(a,b):
    return 1-2*((a&b).bit_count()&1)
def check_small():
    R=Random(601271);tested=0
    p=P
    for n in (3,6):
        N=1<<n
        H=np.array([[character(a,b) for b in range(N)] for a in range(N)],dtype=np.int64)
        ix=np.arange(N)
        for _ in range(10):
            M=[]
            for it in range(3):
                s=R.sample(range(n),n);M.append([tuple(s[j:j+3]) for j in range(0,n,3)])
            d=R.choice((2,4,6));k=R.randrange(d-1)
            Us=[]
            for j in range(d-1):
                D=phase(ix,M[j%len(M)]).astype(np.int64)
                U=(H@(D[:,None]*H)*pow(N,-1,p))%p if j&1 else np.diag(D)%p
                Us.append(U)
            O=np.zeros((N,N),dtype=np.int64)
            rs,ws=right(n,M,d)
            for i,v in zip(rs,ws):
                a,b=int(i)&(N-1),int(i)>>n
                O[ix^a,ix]+=v*np.array([character(int(j),b) for j in ix])
            O=(O*pow(2,-1,p))%p
            for U in reversed(Us[k:]):O=(((U.T@O)%p)@U)%p
            B=np.ones(N,dtype=np.int64)
            for U in Us[:k]:B=(U@B)%p
            q=pow(2,1+(d-1-k)*(n//3),p)
            A={int(x):int(y) for c,z,Q,W in grouped_suffix(n,M,d,k,p) for x,y in zip(Q,W)}
            expect={};join=0
            for a in range(N):
                for b in range(N):
                    if a&b:continue
                    sgn=np.array([character(int(x),b) for x in ix])
                    v=int(((O[ix^a,ix]@sgn)*pow(N,-1,p))%p)
                    if not v:continue
                    expect[(b<<n)|a]=v*q%p
                    join+=int(((B[ix^a]*B)@sgn)%p!=0)
            assert A==expect
            assert join_exact(n,M,d,k,1<<(2*n),p)[:2]==(join,len(expect))
            tested+=1
    return tested

def bench(n,d,k):
    start=perf_counter();C=linear_charges(n,matchings(n),d,k)
    r=join_exact(n,matchings(n),d,k,1<<n);elapsed=perf_counter()-start
    assert r[0]>1<<n
    print(n,d,'cut',k,C,flush=True)
    print('neutral join exact modular witness',r,'entry budget',1<<n,'audit ms',1000*elapsed,flush=True)
    ts=[]
    for j in range(9):
        t=perf_counter();b,e,*_=fast(n,matchings(n),d,True);ts.append(perf_counter()-t)
        assert abs(F(b)-refexact(n))<=e
    print('complete alternating frame median ms',1000*median(ts),flush=True)

if __name__=='__main__':
    assert sys.argv[1:] in ([],['--test'])
    if sys.argv[1:]:print('independent small full-matrix comparisons',check_small(),flush=True)
    for n,d,k in ((15,16,12),(18,10,5)):bench(n,d,k)

