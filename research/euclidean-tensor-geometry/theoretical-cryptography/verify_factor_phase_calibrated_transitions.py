#!/usr/bin/env python3
"""Exact moving Gaussian anchors and common-lift phase checks."""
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



from itertools import product

def fock_C(n,x):
    A=[[O]*(2*n) for _ in range(2*n)]
    for i in range(2*n):
        A[i][i]=ONE
    for j in range(n):
        z=scl((-1)**((x>>j)&1),I)
        A[2*j][2*j+1]=z
        A[2*j+1][2*j]=neg(z)
    return tuple(map(tuple,A))


def R_action(C,g):
    typ=g[0]
    d=len(C)
    if typ=='z':return C
    if typ=='p':
        a=g[1]
        return tuple(tuple(scl((-1)**((i==a)!=(j==a)),C[i][j])
                           for j in range(d)) for i in range(d))
    a,b,t,s=g[1:]
    t2,s2=t*t-s*s,2*t*s
    U=[list(row) for row in C]
    U[a]=[add(scl(t2,x),scl(s2,y)) for x,y in zip(C[a],C[b])]
    U[b]=[sub(scl(t2,y),scl(s2,x)) for x,y in zip(C[a],C[b])]
    V=[row[:] for row in U]
    for i in range(d):
        V[i][a]=add(scl(t2,U[i][a]),scl(s2,U[i][b]))
        V[i][b]=sub(scl(t2,U[i][b]),scl(s2,U[i][a]))
    return tuple(map(tuple,V))


def pair(a,b,x):
    y,q=apply(b,x)
    z,p=apply(a,y)
    return z,mul(p,q)


def image_word(g,x):
    typ=g[0]
    if typ=='z':
        return [(x,g[1])]
    if typ=='p':
        return [apply(g[1],x)]
    a,b,t,s=g[1:]
    y,p=pair(a,b,x)
    return [(x,scl(t,ONE)),(y,scl(s,p))]


def inverse_image(g,y):
    typ=g[0]
    if typ=='z':
        return [(y,g[1])]
    if typ=='p':
        x,p=apply(g[1],y)
        assert apply(g[1],x)==(y,conj(p))
        return [(x,conj(p))]
    a,b,t,s=g[1:]
    x,p=pair(a,b,y)
    assert pair(a,b,x)==(y,neg(conj(p)))
    return [(y,scl(t,ONE)),(x,scl(-s,conj(p)))]


def greedy(G,n):
    x=0
    p=Q(1)
    for j in range(n):
        A=tuple(range(j+1))
        q=G(A,x,x)
        y=x+(1<<j)
        r=G(A,y,y)
        assert q[1]==r[1]==0 and min(q[0],r[0])>=0 and q[0]+r[0]==p
        if r[0]>q[0]:
            x=y
        p=max(q[0],r[0])
    assert p>=Q(1,1<<n)
    return x,p


def track(n,gates,word,store_direct=True):
    C=fock_C(n,word)
    x=word
    r=ONE
    direct=[ONE if j==word else O for j in range(1<<n)]
    changes=0
    checks=0
    for g in gates:
        prior=gamma_oracle(C)
        Cnew=R_action(C,g)
        after=gamma_oracle(Cnew)
        xnew,pnew=greedy(after,n)
        coords=tuple(range(n))
        den=prior(coords,x,x)
        assert den==mul(r,conj(r)) and den[0]>=Q(1,1<<n)
        v=O
        for y,c in inverse_image(g,xnew):
            v=add(v,mul(c,div(prior(coords,y,x),den)))
            checks+=1
        r=mul(r,v)
        assert mul(r,conj(r))==(pnew,Q(0))
        changes+=xnew!=x
        x=xnew
        C=Cnew
        if store_direct:
            w=[O]*len(direct)
            for j,z in enumerate(direct):
                for y,p in image_word(g,j):
                    w[y]=add(w[y],mul(p,z))
            direct=w
            E,pot=cov(direct,n)
            assert E==C and pot==ONE
            assert direct[x]==r
    A=tuple(range(n))
    G=gamma_oracle(C)
    den=G(A,x,x)
    w=[mul(r,div(G(A,y,x),den)) for y in range(1<<n)]
    if store_direct:
        assert w==direct
    return (w,C,x,changes,checks)


rng=Random(31041)
words=0
steps=0
changes=0
for n in range(1,6):
    for trial in range(4):
        gates=[]
        for rep in range(11):
            k=rng.randrange(5)
            if k==0:
                gates.append(('z',(Q(5,13),Q(12,13))))
            elif k==1:
                gates.append(('p',rng.randrange(2*n)))
            else:
                a,b=rng.sample(range(2*n),2)
                t,s=rng.choice([(Q(3,5),Q(4,5)),(Q(0),Q(1)),(Q(12,13),Q(-5,13))])
                gates.append(('r',a,b,t,s))
        x0=rng.randrange(1<<n)
        w,C,anchor,c,s=track(n,gates,x0)
        words+=len(w)
        steps+=s
        changes+=c
assert changes>0
pin=track(1,[('p',0)],0)
assert pin[0]==[O,ONE] and pin[2]==1
for n in range(1,5):
    gates=[]
    for j in range(6):
        a,b=rng.sample(range(2*n),2)
        gates.append(('r',a,b,Q(3,5),Q(4,5)))
    a,C,x,_,_=track(n,gates,0)
    # c_0 c_1 c_0 c_1 = -I but its action on every Majorana is identity.
    z=(Q(7,25),Q(24,25))
    comp=gates+[('p',1),('p',0),('p',1),('p',0),('z',z)]
    b,D,y,_,_=track(n,comp,0)
    assert C==D and x==y
    omega=div(a[x],b[x])
    assert omega==neg(conj(z))
    assert a==[mul(omega,u) for u in b]
# A known-phase one-mode occupation rotation fixes vacuum rather than just
# its ray: the scalar exactly compensates the spin half-angle.
z=(Q(3,5),Q(4,5))
s=[('z',z),('r',0,1,z[0],-z[1])]
assert track(1,s,0)[0]==[ONE,O]
assert track(1,s,1)[0]==[O,mul(z,z)]
print("PASS exact primitive phase updates and arbitrary final words",steps,words,changes)
print("PASS odd-zero anchor, common-phase identity-action lifts, passive vacuum phase",1,4,2)
