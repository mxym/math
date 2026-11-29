#!/usr/bin/env python3
"""Exact residual anchors, unequal matching and rational orthogonal checks."""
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



from itertools import combinations, permutations

def nrm(v):
    return sum(x*x for row in v for x in row)


def det(A):
    A=[r[:] for r in A]
    ans=Q(1)
    for i in range(len(A)):
        j=next((j for j in range(i,len(A)) if A[j][i]),None)
        if j is None:
            return Q(0)
        if i!=j:
            A[i],A[j]=A[j],A[i]
            ans=-ans
        p=A[i][i]
        ans*=p
        for j in range(i+1,len(A)):
            t=A[j][i]/p
            for k in range(i+1,len(A)):
                A[j][k]-=t*A[i][k]
    return ans


def trans(A):
    return [list(r) for r in zip(*A)]


def mulm(A,B):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]


def identity(n):
    return [[Q(i==j) for j in range(n)] for i in range(n)]


def house(v):
    norm=sum(t*t for t in v)
    return [[Q(i==j)-2*v[i]*v[j]/norm for j in range(len(v))]
            for i in range(len(v))]


rng=Random(4433)
for n in range(1,10):
    M=identity(n)
    for _ in range(4):
        v=[Q(rng.randint(-5,6),13) for j in range(n)]
        if not any(v):
            v[0]=Q(1)
        H=house(v)
        assert mulm(H,trans(H))==identity(n) and det(H)==-1
        M=mulm(H,M)
    assert det(M)==1
    if n>1:
        A=[r[:] for r in M]
        for r in A:
            r[0]=-r[0]
        assert det(A)==-1
        assert nrm([[a-b for a,b in zip(x,y)] for x,y in zip(M,A)])==4


def gr(R,a,c):
    v,w=R[a][:],R[c][:]
    t2,s2=Q(-7,25),Q(24,25)
    R[a]=[t2*x+s2*y for x,y in zip(v,w)]
    R[c]=[t2*y-s2*x for x,y in zip(v,w)]


def wedge_mass(R,ii,jj):
    return sum((R[a][c]*R[b][d]-R[a][d]*R[b][c])**2
               for a,b in combinations(ii,2) for c,d in combinations(jj,2))


def assn(W,a,b):
    X=[[W[i][j] if i<a and j<b else Q(0)
        for j in range(max(a,b))] for i in range(max(a,b))]
    return max(sum(X[p[j]][j] for j in range(len(X))) for p in permutations(range(len(X))))


mchecks=0
for d, n in [(4,4),(8,3)]:
    q=d*(d-1)//2
    for a,b in [(0,0),(0,2),(3,0),(2,1),(2,2),(3,2),(1,3),(3,3)]:
        R=identity(d*n)
        for _ in range(7):
            i,j=rng.sample(range(d*n),2)
            gr(R,i,j)
        ir=rng.sample(range(n),a)
        jr=rng.sample(range(n),b)
        ii=[list(range(i*d,i*d+d)) for i in ir]
        jj=[list(range(j*d,j*d+d)) for j in jr]
        W=[[sum(R[i][j]**2 for i in u for j in v)/d for v in jj] for u in ii]
        lq=sum(wedge_mass(R,u,v) for u in ii for v in jj)
        loss_c=q*b-lq
        loss_d=q*a-lq
        assert min(loss_c,loss_d)>=0
        assert q*abs(a-b)<=max(loss_c,loss_d)
        energy=sum(x*x for row in W for x in row)
        assert lq<=q*energy
        assert assn(W,a,b)>=energy
        assert d*(min(a,b)-assn(W,a,b))<=d*max(loss_c,loss_d)/q
        mchecks+=1


def c_apply(v,i):
    w=[O]*len(v)
    for x,z in enumerate(v):
        y,p=apply(i,x)
        w[y]=mul(z,p)
    return w


def c_linear(v,L):
    w=[O]*len(v)
    for i,a in enumerate(L):
        if a:
            w=[add(x,scl(a,z)) for x,z in zip(w,c_apply(v,i))]
    return w


def run_spin(v,rr,odd):
    for i,j in rr:
        v=rotate(v,i,j)
    return c_apply(v,odd) if odd is not None else v


checks=0
oddrefs=0
for n in range(2,6):
    words=list(range(1<<n))
    for rep in range(3):
        rr=[rng.sample(range(2*n),2) for t in range(5+n)]
        odd=rng.randrange(2*n) if rep%2 else None
        R=identity(2*n)
        for i,j in rr:
            gr(R,i,j)
        if odd is not None:
            R=[row if i==odd else [-x for x in row] for i,row in enumerate(R)]
        assert det(R)==(-1 if odd is not None else 1)
        x0=rng.randrange(1<<n)
        vv=[ONE if x==x0 else O for x in words]
        direct=run_spin(vv,rr,odd)
        C,Z=cov(direct,n)
        assert Z==ONE
        oddrefs+=bool((x0.bit_count()+(odd is not None))%2)
        g=gamma_oracle(C)
        a=0
        prev=Q(1)
        for j in range(n):
            idx=tuple(range(j+1))
            lo=g(idx,a,a)[0]
            hi=g(idx,a^(1<<j),a^(1<<j))[0]
            assert lo+hi==prev
            if hi>lo:
                a^=1<<j
            prev=max(lo,hi)
        assert prev>=Q(1,1<<n)
        amps=[g(tuple(range(n)),x,a) for x in words]
        assert amps==[mul(z,conj(direct[a])) for z in direct]
        rt=trans(R)
        variants=[()] + [(i,) for i in range(n)] + list(combinations(range(n),2))
        for inds in variants:
            xx=x0
            ph=ONE
            for i in inds:
                xx,z=apply(2*i,xx)
                ph=mul(ph,z)
            # Moving the Majoranas through V with its ordinary adjoint gives
            # one column of the covariance action per selected input direction.
            w=amps
            for i in inds:
                w=c_linear(w,rt[2*i])
            w=[mul(conj(ph),z) for z in w]
            ref=run_spin([ONE if x==xx else O for x in words],rr,odd)
            assert w==[mul(z,conj(direct[a])) for z in ref]
            checks+=len(words)
assert oddrefs>0
print("PASS unequal rectangular active pair checks",mchecks,"rational reflection dimensions",9)
print("PASS same-phase residual Gaussian columns",checks,"odd reference cases",oddrefs)
