#!/usr/bin/env python3
"""Exact Jordan--Wigner Wick entries and tree density-matrix reconstruction."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError("run without -O")

O=(Q(0),Q(0))
I=(Q(0),Q(1))
ONE=(Q(1),Q(0))


def add(a,b): return (a[0]+b[0],a[1]+b[1])
def neg(a): return (-a[0],-a[1])
def sub(a,b): return add(a,neg(b))
def conj(a): return (a[0],-a[1])
def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def scl(a,b): return (a*b[0],a*b[1])
def nz(a): return bool(a[0] or a[1])
def div(a,b): return scl(1/(b[0]**2+b[1]**2),mul(a,conj(b)))
def summ(A): 
    r=O
    for a in A: r=add(r,a)
    return r


def apply(c,x):
    j,b=divmod(c,2)
    sg=(-1)**((x&((1<<j)-1)).bit_count())
    if not b:
        return x^(1<<j),(Q(sg),Q(0))
    sg*=(-1)**((x>>j)&1)
    return x^(1<<j),(Q(0),Q(sg))


def rotate(v,c,d):
    w=[scl(Q(3,5),x) for x in v]
    for j,a in enumerate(v):
        k,z=apply(d,j)
        l,y=apply(c,k)
        w[l]=add(w[l],scl(Q(4,5),mul(mul(y,z),a)))
    return w


def cov(v,n):
    Z=summ(mul(a,conj(a)) for a in v)
    C=[[O]*(2*n) for _ in range(2*n)]
    for c,d in product(range(2*n),repeat=2):
        g=[]
        for j,a in enumerate(v):
            if not nz(a):continue
            k,z=apply(d,j); l,y=apply(c,k)
            g.append(mul(conj(v[l]),mul(mul(y,z),a)))
        C[c][d]=div(summ(g),Z)
    return tuple(map(tuple,C)), Z


def pf(M):
    n=len(M)
    p=ONE
    while n:
        j=next((j for j in range(1,n) if nz(M[0][j])),None)
        if j is None:
            return O
        if j!=1:
            M[1],M[j]=M[j],M[1]
            for r in M:
                r[1],r[j]=r[j],r[1]
            p=neg(p)
        z=M[0][1]
        p=mul(p,z)
        B=[[O]*(n-2) for _ in range(n-2)]
        for i in range(2,n):
            for j in range(i+1,n):
                v=sub(mul(M[1][i],M[0][j]),mul(M[0][i],M[1][j]))
                b=add(M[i][j],div(v,z))
                B[i-2][j-2]=b
                B[j-2][i-2]=neg(b)
        M=B;n-=2
    return p


def wick(C,letters):
    if len(letters)%2:
        return O
    k=len(letters)
    M=[[O]*k for _ in range(k)]
    for i in range(k):
        for j in range(i+1,k):
            v=summ(mul(mul(a,b),C[u][w]) for u,a in letters[i] for w,b in letters[j])
            M[i][j]=v;M[j][i]=neg(v)
    return pf(M)


def gamma_oracle(C):
    @lru_cache(None)
    def rho(A,x,y):
        # rho[x,y] = expectation of |y><x|.
        seq=[]; phase=ONE
        for j in A:
            u,v=(x>>j)&1,(y>>j)&1
            a=((2*j,scl(Q(1,2),ONE)),(2*j+1,scl(Q(1,2),I)))
            b=tuple((s,conj(t)) for s,t in a)
            if u==v:
                seq.extend((a,b) if u==0 else (b,a))
            else:
                for h in range(j):
                    seq.extend((((2*h,ONE),),((2*h+1,ONE),)))
                    phase=mul(phase,neg(I))
                seq.append(a if v==0 else b)
        return mul(phase,wick(C,seq))
    return rho


def full_rho(v,Z,n):
    @lru_cache(None)
    def rho(A,x,y):
        M=sum(1<<j for j in A)
        return div(summ(mul(v[k^x],conj(v[k^y])) for k in range(1<<n) if not k&M),Z)
    return rho


def solve(M,y):
    n=len(M)
    A=[list(r)+[z] for r,z in zip(M,y)]
    for i in range(n):
        j=next((j for j in range(i,n) if nz(A[j][i])),None)
        if j is None:return None
        A[i],A[j]=A[j],A[i]
        a=A[i][i];A[i]=[div(u,a) for u in A[i]]
        for j in range(n):
            if j!=i and nz(A[j][i]):
                a=A[j][i];A[j]=[sub(u,mul(a,v)) for u,v in zip(A[j],A[i])]
    return [r[-1] for r in A]


def reconstruct(T,rr,FF,counts):
    A,ch=T
    children=[reconstruct(t,rr,FF,counts) for t in ch]
    if not ch:
        keys=list(range(2)); rows=[0,1<<A[0]]
    else:
        keys=list(product(*(range(len(s[0])) for s in children)))
        rows=[sum(s[0][j] for s,j in zip(children,key)) for key in keys]
    R=[];G=[]
    for x in rows:
        h=[FF(A,x,y) for y in R]
        p=FF(A,x,x)
        if R:
            coeff=solve(G,h)
            assert coeff is not None
            p=sub(p,summ(mul(conj(g),v) for g,v in zip(h,coeff)))
        assert p[0]>=0 and p[1]==0
        if nz(p):
            for a,u in zip(G,h):
                a.append(u)
            G.append([conj(u) for u in h]+[FF(A,x,x)])
            R.append(x)
    assert R
    D={}
    for key,x in zip(keys,rows):
        h=[FF(A,x,y) for y in R]
        D[key]=solve(G,h)
        for y in rows:
            assert FF(A,x,y)==summ(mul(v,rr(A,j,y)) for v,j in zip(D[key],R))
            counts[0]+=1
    return R,D,children,A


def amp(F,x):
    R,D,C,A=F
    if not C:
        return D[(x>>A[0])&1]
    cs=[amp(c,x) for c in C]
    out=[O]*len(R)
    for tau,y in D.items():
        p=ONE
        for j,u in zip(tau,cs):
            p=mul(p,u[j])
        for i,b in enumerate(y):
            out[i]=add(out[i],mul(p,b))
    return out


def gettree(A,rng):
    if len(A)==1:
        return tuple(A),()
    B=list(A)
    rng.shuffle(B)
    mid=rng.randrange(1,len(A))
    return tuple(sorted(A)),(gettree(B[:mid],rng),gettree(B[mid:],rng))


def main():
    rng=Random(331762)
    qcounts=[0];full=0
    for n in range(2,6):
        for i in range(3):
            v=[O]*(1<<n);v[rng.randrange(1<<n)]=ONE
            for _ in range(7*n):
                a,b=rng.sample(range(2*n),2)
                v=rotate(v,a,b)
            C,Z=cov(v,n)
            g=gamma_oracle(C); r=full_rho(v,Z,n)
            T=gettree(range(n),rng)
            R=reconstruct(T,r,g,qcounts)
            assert len(R[0])==1 and nz(v[R[0][0]])
            for x in range(1<<n):
                assert mul(amp(R,x)[0],v[R[0][0]])==v[x]
                full+=1
    # Product in grouped fermionic mode order can be entangled as a qubit cut.
    n=4; v=[O]*16
    for i in (0,5,10):v[i]=ONE
    v[15]=neg(ONE)
    C,Z=cov(v,n)
    for j,k in product((0,1,4,5),(2,3,6,7)):
        assert C[j][k]==O
    g=gamma_oracle(C)
    assert g((0,2),0,0)==g((0,2),5,5)==(Q(1,2),Q(0))
    assert g((0,2),0,5)==O
    print("PASS rational Gaussian cases=12 Gram clauses=%d amplitudes=%d JW sign example=1"%(qcounts[0],full))


if __name__=="__main__":
    main()
