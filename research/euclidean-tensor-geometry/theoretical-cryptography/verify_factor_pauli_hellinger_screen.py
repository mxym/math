#!/usr/bin/env python3
"""Exact finite replays for the binary Pauli Hellinger screen; use normal Python."""
from fractions import Fraction as F
from itertools import product
from math import isqrt, prod
from random import Random

if not __debug__:
    raise RuntimeError("exact replay requires assertions")

def reduced(vs):
    piv={}
    for x in vs:
        while x:
            j=x.bit_length()-1
            if j in piv: x^=piv[j]
            else:
                piv[j]=x
                break
    return list(piv.values())
def rank(vs): return len(reduced(vs))
def generated(B):
    S=[0]
    for x in B: S += [x^y for y in S]
    return S
def components(x):
    while x:
        v=x&-x
        yield v.bit_length()-1
        x^=v
def apply(A,x):
    out=0
    for j in components(x): out^=A[j]
    return out
def sym(x,y,b):
    mask=(1<<b)-1
    return (((x&mask)&(y>>b)).bit_count()+((y&mask)&(x>>b)).bit_count())&1

def transpose(A):
    return [sum(((x>>j)&1)<<i for i,x in enumerate(A)) for j in range(len(A))]
def blocks(bs):
    offs=[2*sum(bs[:i]) for i in range(len(bs))]
    masks=[((1<<(2*b))-1)<<o for b,o in zip(bs,offs)]
    return offs,masks
def flow(x,y,bs):
    offs,masks=blocks(bs)
    return sum(sym((x&m)>>o,(y&m)>>o,b) for b,o,m in zip(bs,offs,masks))&1
def dual(A,bs):
    sw=[]
    for b,o in zip(bs,blocks(bs)[0]): sw += [o+(j+b)%(2*b) for j in range(2*b)]
    AT=transpose(A)
    return [sum(1<<sw[k] for k in components(AT[sw[j]])) for j in range(len(A))]
def half_rank(B,bs):
    G=[sum(flow(x,y,bs)<<i for i,y in enumerate(B)) for x in B]
    r=rank(G)
    assert r%2==0
    return r//2
def quota(B,bs):
    _,masks=blocks(bs)
    return min(sum(bs[i] for i in range(len(bs)) if t>>i&1)
             + rank(Bj&sum(masks[i] for i in range(len(bs)) if not(t>>i&1)) for Bj in B)
               for t in range(1<<len(bs)))

def state(a,b):
    n=1<<b
    Z=sum(x*x+y*y for x,y in a)
    w=[]
    for z in range(n):
        for x in range(n):
            re=im=0
            for y,(ar,ai) in enumerate(a):
                br,bi=a[y^x]
                sg=(-1)**((y&z).bit_count()&1)
                re+=sg*(ar*br+ai*bi)
                im+=sg*(ai*br-ar*bi)
            w.append(F(re*re+im*im,Z**2))
    assert w[0]==1 and max(w[1:])<1 and sum(w)==n
    assert rank([j for j,p in enumerate(w) if p])==2*b
    assert all(n*w[j]==sum(p*(-1)**sym(j,k,b) for k,p in enumerate(w)) for j in range(len(w)))
    return w

W={
    1:state([(1,0),(2,1)],1),
    2:state([(1,1),(1,0),(2,3),(1,-1)],2),
    3:state([(1,0),(-1,0),(1,0),(0,1),(0,0),(0,0),(0,0),(1,0)],3)
}
# The local types are primitive after all proper Clifford splits, not just
# the pair cut in the given coordinate basis. For width three a larger split
# has complement of dimension two, so it suffices to check planes.
prim=0
for b in (2,3):
    R=range(1,4**b)
    planes={frozenset((0,x,y,x^y)) for x in R for y in R if sym(x,y,b)}
    for C in planes:
        assert sum(W[b][j] for j in C)<2
        prim+=1
assert prim==356
P={b:[v/F(2**b) for v in w] for b,w in W.items()}
D={b:[sum(p[x]*p[x^s] for x in range(len(p))) for s in range(len(p))] for b,p in P.items()}
U=min(d[0] for d in D.values())
Z=min(1-d[t]/d[0] for d in D.values() for t in range(1,len(d)))
Tau=min(2*min(d[0],d[j]) for b,d in D.items() for j in (1<<k for k in range(2*b)))
assert min(U,Z,Tau)>0

Q2=2**35
def root_bounds(v):
    a=v.numerator*Q2**2
    t=isqrt(a//v.denominator)
    return F(t,Q2),F(t+(t*t*v.denominator!=a),Q2)

local_cache={}
def local(b,d,a):
    key=b,d,a
    if key not in local_cache:
        p=P[b]
        if a==0:
            return D[b][d],D[b][d]
        if d==0:
            return D[b][a],D[b][a]
        vals=(root_bounds(p[x]*p[x^d]*p[x^a]*p[x^d^a]) for x in range(len(p)))
        l,h=map(sum,zip(*vals))
        local_cache[key]=(l,min(h,D[b][d]))
    return local_cache[key]

def affinity(A,bs):
    offs,masks=blocks(bs)
    lo=hi=F(0)
    for d in range(1<<len(A)):
        a=apply(A,d)
        if any(not D[b][(d&m)>>o] for b,o,m in zip(bs,offs,masks)): continue
        x,y=zip(*(local(b,(d&m)>>o,(a&m)>>o) for b,o,m in zip(bs,offs,masks)))
        lo+=prod(x); hi+=prod(y)
    assert lo<=hi
    return lo,min(hi,F(1))

def direct_purity(B,bs):
    f=len(B)-half_rank(B,bs)
    offs,masks=blocks(bs)
    ans=sum(prod(W[b][(x&m)>>o] for b,o,m in zip(bs,offs,masks)) for x in generated(B))
    return ans/F(2**f)

def pivots(keys,vals):
    B={}
    result=[]
    for j,x in zip(keys,vals):
        while x:
            i=x.bit_length()-1
            if i in B: x^=B[i]
            else:
                B[i]=x
                result.append(j)
                break
    return result

def splitminor(A,bs):
    _,masks=blocks(bs); n=len(A); full=(1<<n)-1
    rows=cols=[]
    AT=transpose(A)
    for T in range(1<<len(bs)):
        R=sum(m for i,m in enumerate(masks) if T>>i&1)
        J=list(components(full^R))
        js=pivots(J,[A[j]&R for j in J])
        if len(js)>len(cols):
            C=sum(1<<j for j in js)
            iset=list(components(R))
            ii=pivots(iset,[AT[i]&C for i in iset])
            assert len(ii)==len(js)
            rows,cols=ii,js
    return rows,cols

def block_approx(A,bs):
    offs,masks=blocks(bs)
    owner=[i for i,b in enumerate(bs) for j in range(2*b)]
    I,J=splitminor(A,bs)
    h=len(I)
    rmask=sum(1<<i for i in I)
    used=set(owner[x] for x in I+J)
    t={x&rmask:x for x in generated([A[j] for j in J])}
    assert len(t)==2**h
    R=[x^t[x&rmask] for x in A]
    for i,x in enumerate(R):
        for j in components(x):
            assert owner[i] in used or owner[j] in used or owner[i]==owner[j]
    Q=[x&masks[owner[i]] if owner[i] not in used else 0 for i,x in enumerate(R)]
    s0=rank(x^y for x,y in zip(Q,A))
    assert s0<=(8*max(bs)+1)*h
    adj=dual(Q,bs); sq=[apply(Q,x) for x in Q]
    bad={owner[i] for i,(a,b,c) in enumerate(zip(Q,adj,sq)) if not a==b==c}
    assert len(bad)<=5*s0
    P0=[x if owner[i] not in bad else 0 for i,x in enumerate(Q)]
    assert P0==dual(P0,bs) and P0==[apply(P0,x) for x in P0]
    error=rank(x^y for x,y in zip(P0,A))
    assert error<=(1+10*max(bs))*s0
    # Independently thin the maximal minor to distinct row and column blocks.
    def thin(keys):
        d={}
        for j in keys:
            if owner[j] not in d: d[owner[j]]=j
        return list(d.values())
    J=thin(J)
    cmask=sum(1<<j for j in J)
    AT=transpose(A)
    I=thin(pivots(I,[AT[i]&cmask for i in I]))
    rmask=sum(1<<i for i in I)
    assert rank(A[j]&rmask for j in J)==len(I)
    assert len(I)*(2*max(bs))**2>=h
    return P0,error,h,len(I)

def local_comp(P0,bs):
    offs,masks=blocks(bs)
    N=0; bound=F(1)
    for b,o,m in zip(bs,offs,masks):
        Pi=[(P0[i]&m)>>o for i in range(o,o+2*b)]
        if rank(Pi) in (0,2*b): continue
        H=max(sum(local(b,d,apply(Pi,d)^v)[1] for d in range(4**b)) for v in range(4**b))
        assert H<1
        bound*=H; N+=1
    return N,bound

rng=Random(122826)
count=radchecks=0
cross=localsplits=0
for bs in ((1,2),(2,2),(3,1),(1,1,1,1)):
    offs,masks=blocks(bs)
    n=2*sum(bs)
    modes=[((1<<(o+j))|(1<<(o+j+b))) for b,o in zip(bs,offs) for j in range(b)]
    for trial in range(16):
        grab=sum(m for m in modes if rng.randrange(2))
        vels=[rng.randrange(1,1<<n) for _ in range(trial%8)]
        def rot(x,vs):
            for v in vs:
                if flow(x,v,bs): x^=v
            return x
        pi=[rot(rot(1<<i,reversed(vels))&grab,vels) for i in range(n)]
        assert dual(pi,bs)==pi and [apply(pi,x) for x in pi]==pi
        M=reduced(pi); r=half_rank(M,bs)
        assert r*2==len(M)
        Hlo,Hhi=affinity(pi,bs)
        assert 0<=Hlo<=Hhi<=1
        assert direct_purity(M,bs)**2<=Hhi
        P0,error,h,s=block_approx(pi,bs)
        N,localbound=local_comp(P0,bs)
        if h: cross+=1
        if N: localsplits+=1
        assert Hhi<=(1-Tau*U*Z/2)**s
        assert Hhi<=2**error*localbound
        E=quota(M,bs)-r
        assert 0<=E<=max(bs)*N+2*error
        count+=1
        L=reduced(rng.randrange(1<<n) for _ in range(rng.randrange(n+1)))
        R=reduced(x for x in generated(L) if all(not flow(x,y,bs) for y in L))
        M=[]
        for x in L:
            if rank(R+M+[x])>len(R)+len(M): M.append(x)
        assert half_rank(M,bs)*2==len(M) and len(L)==len(R)+len(M)
        assert direct_purity(L,bs)<=min(direct_purity(M,bs),direct_purity(R,bs))
        assert quota(M,bs)>=quota(L,bs)-len(R)
        radchecks+=1
assert count==64 and radchecks==64 and cross>30 and localsplits>5
print("PASS",prim,"primitive local split checks;",count,"exact-interval Hellinger screens;",
      radchecks,"radical splits;",cross,"nonzero cross ranks;",localsplits,"proper-block completions")
