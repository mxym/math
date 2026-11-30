#!/usr/bin/env python3
"""Exact orientation-mixture checks for all product Clifford ports."""
from fractions import Fraction as F
from itertools import product
from math import comb
from random import Random

if not __debug__:
    raise RuntimeError("run without -O")

P0=(F(0),F(0))
ONE=(F(1),F(0))
def bit(x,i): return (x>>i)&1
def parity(x): return x.bit_count()&1
def cp(a,b): return a[0]+b[0],a[1]+b[1]
def cm(a,b): return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def cj(a): return a[0],-a[1]
def ng(a): return -a[0],-a[1]
def nm(a): return a[0]*a[0]+a[1]*a[1]
def prod(xs):
    a=F(1)
    for x in xs: a*=x
    return a
def apply(R,x): return sum(parity(r&x)<<i for i,r in enumerate(R))
def mkrows(f,m): return [sum(bit(f(1<<j),i)<<j for j in range(m)) for i in range(m)]
def rank(rows):
    D={}
    for a in rows:
        while a:
            i=a.bit_length()-1
            if i not in D:
                D[i]=a; break
            a^=D[i]
    return len(D)
def bits(inx): return sum(1<<i for i in inx)
def both(mask,n): return sum(3<<(2*i) for i in range(n) if bit(mask,i))

def symp(actions,v):
    for kind,i,j in actions:
        x=bit(v,2*i); z=bit(v,2*i+1)
        if kind=="H":
            if x!=z: v^=3<<(2*i)
        elif kind=="S":
            v^=x<<(2*i+1)
        elif kind=="CX":
            v^=(x<<(2*j))^(bit(v,2*j+1)<<(2*i+1))
        elif kind=="CZ":
            v^=(x<<(2*j+1))^(bit(v,2*j)<<(2*i+1))
        else: raise ValueError(kind)
    return v

def state(actions,a):
    n=(len(a)-1).bit_length()
    H=0
    for kind,i,j in actions:
        B=[P0]*(1<<n)
        for x,z in enumerate(a):
            if kind=="H":
                q=1<<i; l=x&~q
                B[l]=cp(B[l],z)
                B[l|q]=cp(B[l|q],ng(z) if bit(x,i) else z)
            elif kind=="S":
                B[x]=(-z[1],z[0]) if bit(x,i) else z
            elif kind=="CX":
                B[x^(bit(x,i)<<j)]=z
            elif kind=="CZ":
                B[x]=ng(z) if bit(x,i) and bit(x,j) else z
        H+=kind=="H"; a=B
    return a,H

def rd(a,l,H):
    n=(len(a)-1).bit_length()
    R=((1<<n)-1)^l
    B={}
    for x,u in enumerate(a):
        for y,v in enumerate(a):
            if (x^y)&R: continue
            p,q=x&l,y&l
            B[p,q]=cp(B.get((p,q),P0),cm(u,cj(v)))
    return sum(nm(v) for v in B.values())/2**(2*H)

def projection(M,cut):
    n=len(M)//2
    mask=both(cut,n)
    inv={apply(M,x):x for x in range(1<<(2*n))}
    assert len(inv)==1<<(2*n)
    return mkrows(lambda v: inv[apply(M,v)&mask],2*n)
def adj(M):
    n=len(M)
    return [sum(bit(M[j^1],i^1)<<j for j in range(n)) for i in range(n)]
def gfcols(x):
    return [i for i in range(x.bit_length()) if bit(x,i)]
def sp(S,j):
    p=0
    for i,s in enumerate(S):
        if bit(j,i): p^=s
    return p

def disjoint(P):
    n=len(P)//2
    I=[];J=[];W=list(range(n))
    while True:
        m=len(I)
        pair=None
        for i,j in product(W,repeat=2):
            if i==j: continue
            for a,b in product(range(2),repeat=2):
                ix,jx=2*i+a,2*j+b
                q=bits(J+[jx])
                if rank([P[k]&q for k in I+[ix]])==m+1:
                    pair=(i,j,ix,jx); break
            if pair: break
        if pair is None: break
        i,j,ix,jx=pair
        W.remove(i); W.remove(j); I.append(ix); J.append(jx)
    mask=bits(J)
    pivot=[P[i]&mask for i in I]
    k=len(I)
    D=[0]*(2*n)
    for i in W:
        for z in (2*i,2*i+1):
            j=next(k for k in range(1<<len(I)) if sp(pivot,k)==P[z]&mask)
            D[z]=(P[z]^sp([P[i] for i in I],j))&(3<<(2*i))
    E=[x^y for x,y in zip(P,D)]
    e=rank(E)
    assert e<=9*k
    DD=mkrows(lambda x: apply(D,apply(D,x))^apply(D,x),2*n)
    assert rank(DD)<=3*e
    DS=[a^b for a,b in zip(D,adj(D))]
    assert rank(DS)<=2*e
    D0=[0]*(2*n)
    mask0=0
    for i in range(n):
        if (D[2*i],D[2*i+1])==(1<<(2*i),1<<(2*i+1)):
            D0[2*i:2*i+2]=D[2*i:2*i+2]
            mask0|=1<<i
        elif (D[2*i],D[2*i+1])!=(0,0):
            assert DD[2*i] or DD[2*i+1] or DS[2*i] or DS[2*i+1]
    K=rank([x^y for x,y in zip(P,D0)])
    assert K<=11*e
    return k,mask0,K

def weights(ab):
    a,b=ab
    X=2*(a[0]*b[0]+a[1]*b[1])
    Y=2*(a[0]*b[1]-a[1]*b[0])
    Z=nm(a)-nm(b)
    assert X*X+Y*Y+Z*Z==1
    return (F(1),X*X,Z*Z,Y*Y)
def pprod(t,x):
    return prod(r[(x>>(2*i))&3] for i,r in enumerate(t))

def expected(t,P,eta):
    n=len(t); x=F(0); y=F(0)
    for w in range(1<<(2*n)):
        u=apply(P,w); v=w^u
        b=sum(bool((u>>(2*i))&3) and bool((v>>(2*i))&3) for i in range(n))
        x+=pprod(t,u)*pprod(t,v)
        y+=pprod(t,w)*eta**b
    return x/2**n,y/2**n

def entropy(M,a,b):
    n=len(M)//2
    rr=[1<<i for i in range(2*n) if not bit(a,i//2)]
    rr += [v for i,v in enumerate(M) if not bit(b,i//2)]
    return a.bit_count()+b.bit_count()-(2*n-rank(rr))

def diagonal_magic(M,magic,N,dom):
    R=list(range(magic)); C=list(range(N))
    outside=[i for i in range(N)]
    I=[]; J=[]
    while True:
        m=len(I)
        pos=None
        for i in outside:
            if i>=magic: continue
            for j in outside:
                if i==j: continue
                for a,b in product(range(2),repeat=2):
                    u,v=2*i+a,2*j+b
                    if not bit(dom,v): continue
                    if rank([M[p]&bits(J+[v]) for p in I+[u]])==m+1:
                        pos=i,j,u,v
                        break
                if pos: break
            if pos: break
        if not pos: break
        i,j,u,v=pos
        outside.remove(i); outside.remove(j)
        I.append(u);J.append(v)
    D=[0]*(2*magic)
    for i in outside:
        if i>=magic: continue
        for u in (2*i,2*i+1):
            row=next(sp([M[v] for v in I],g) for g in range(1<<len(I))
                     if (sp([M[v] for v in I],g)^M[u])&bits(J)==0)
            D[u]=(M[u]^row)&(3<<(2*i))
    E=[a^b for a,b in zip(M,D)]
    k0=rank(E)
    assert k0<=9*len(I)
    return D,k0,len(I)

def entropy_iso(F,magic,N,I,S,dom):
    a=[1<<i for i in range(2*magic) if not bit(I,i//2)]
    a+=[v&dom for i,v in enumerate(F) if not bit(S,i//2)]
    d=(2*magic+N-magic)-rank(a)
    return I.bit_count()+S.bit_count()-d

def sympar(v,w):
    swap=((v&sum(1<<i for i in range(0,v.bit_length()+2,2)))<<1)|(
          (v&sum(1<<i for i in range(1,v.bit_length()+2,2)))>>1)
    return parity(swap&w)

def weights_axes(v):
    return [(i,w) for i,w in enumerate(v) if i and w]

rng=Random(20261130)
opts=(((F(17,19),F(0)),(F(6,19),F(6,19))),
      ((F(4,5),F(0)),(F(3,5),F(0))),
      ((F(5,13),F(0)),(F(0),F(12,13))),
      ((F(3,5),F(0)),(F(4,5),F(0))))
zero=(ONE,P0)
cuts=axis_entries=zero_component=0
for t in range(98):
    N=2+t%4
    magic=(t//4)%(N+1)
    anc=N-magic
    act=[rng.choice(opts) for i in range(magic)]+[zero]*anc
    W=[weights(v) for v in act]
    axs=[weights_axes(w) for w in W]
    assert all(len(A)>=2 for A in axs[:magic])
    delta=min(p for A in axs for a,p in A)
    assert delta>0
    if any(len(A)==2 for A in axs): zero_component+=1
    g=[]
    for k in range(1+t%23):
        i,j=rng.sample(range(N),2)
        g.append((rng.choice(("CX","CZ","H","S")),i,j))
    F0=mkrows(lambda v:symp(g,v),2*N)
    st0=[ONE]
    for c,d in act: st0=[cm(x,s) for s in (c,d) for x in st0]
    st,h=state(g,st0)
    dom=((1<<(2*magic))-1)|sum(2<<(2*i) for i in range(magic,N))
    xanc=sum(1<<(2*i) for i in range(magic,N))
    # Choose physical representatives of the basis axes for each index.
    axes=[]
    for i,A in enumerate(axs):
        if i<magic: axes += [u<<(2*i) for u,p in A[:2]]
        else: axes += [0,2<<(2*i)]
    for mx in range(N+1):
        S=(1<<mx)-1
        P=projection(F0,S)
        r0=rank([q&dom for i,q in enumerate(P) if bit(xanc,i)])
        transformed=[]
        for l in axes[:2*magic]:
            row=sum(sympar(l,apply(P,p))<<k for k,p in enumerate(axes) if p)
            transformed.append(row)
        D,k,r=diagonal_magic(transformed,magic,N,dom)
        # Translate the block diagonal back to physical row and column coordinates.
        def d_phys(v):
            out=0
            for i,A in enumerate(axs[:magic]):
                axis=axes[2*i:2*i+2]
                z=v&(3<<(2*i))
                label=next(j for j in range(4) if sp(axis,j)==z)
                w=(apply(D,label<<(2*i))>>(2*i))&3
                out^=next(j<<(2*i) for j in range(4)
                          if sympar(axis[0],j<<(2*i))==bit(w,0)
                          and sympar(axis[1],j<<(2*i))==bit(w,1))
            return out
        dp=[sum(bit(d_phys(1<<j),i)<<j for j in range(2*magic))
            for i in range(2*magic)]
        assert rank([(P[i]&dom)^u for i,u in enumerate(dp)])==k<=9*r
        dc=mkrows(lambda v:apply(dp,apply(dp,v))^apply(dp,v),2*magic)
        assert rank(dc)<=r0+4*k
        assert rank([a^b for a,b in zip(dp,adj(dp))])<=2*k
        dim=0
        moments=0
        for row in product(*axs):
            dirs=[a<<(2*i) for i,(a,p) in enumerate(row)]
            K=[sum(sympar(l,apply(P,v))<<j for j,v in enumerate(dirs)) for l in dirs]
            rr=rank(K)
            assert rr%2==0 and all(not bit(z,i) for i,z in enumerate(K))
            wt=prod(p for a,p in row)
            dim+=wt
            moments+=wt/2**(rr//2)
            axis_entries+=1
        assert dim==1 and rd(st,S,h)==moments
        assert moments<=(1-delta/4)**((r0+1)//2)
        assert moments<=(1-delta*delta/4)**r
        cuts+=1

sample=0
for n in range(1,7):
    for t in range(5):
        while True:
            U=[rng.randrange(1<<n) for _ in range(n)]
            if rank(U)==n: break
        pq=[F(rng.randrange(2,9),10) for _ in range(2*n)]
        delta=min(pq)
        value=0
        for s in range(1<<n):
            for t in range(1<<n):
                p=prod(q if bit(s,i) else 1-q for i,q in enumerate(pq[:n]))
                p*=prod(q if bit(t,i) else 1-q for i,q in enumerate(pq[n:]))
                k=rank([u&t for i,u in enumerate(U) if bit(s,i)])
                value+=p*F(3,4)**k
        assert value<=(1-delta*delta/4)**n
        sample+=1
print("PASS",cuts,"exact arbitrary-profile cut purities,",axis_entries,
      "axis laws,",zero_component,"zero-Bloch circuits and",sample,"rank-retention checks")
