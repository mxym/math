#!/usr/bin/env python3
"""Direct finite checks for the balanced product-port Clifford receiver."""
from fractions import Fraction as F
from itertools import product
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

rng=Random(20261129)
ab=((F(17,19),F(0)),(F(6,19),F(6,19)))
b2=((F(17,19),F(0)),(F(-6,19),F(6,19)))
opts=(ab, b2)
ct=jit=0
for it in range(118):
    n=2+it%4
    q=(1<<n)-1
    gs=[]
    for _ in range(2+it%21):
        i,j=rng.sample(range(n),2)
        gs.append((rng.choice(("H","S","CX","CZ")),i,j))
    T=mkrows(lambda v: symp(gs,v),2*n)
    assert rank(T)==2*n
    assert adj(T)==mkrows({apply(T,x):x for x in range(1<<(2*n))}.__getitem__,2*n)
    A=[rng.choice(opts) for _ in range(n)]
    a=[ONE]
    for c,d in A: a=[cm(x,s) for s in (c,d) for x in a]
    v,H=state(gs,a)
    t=[weights(x) for x in A]
    eta=max(r[i]*r[j]/r[i^j] for r in t for i,j in product(range(1,4),repeat=2))
    alpha=min(2*w for r in t for w in r)
    assert eta<1 and alpha>0
    c0=1-alpha*(1-eta)/4
    last=0
    for i in range(n+1):
        l=(1<<i)-1
        P=projection(T,l)
        assert P==adj(P)
        assert P==mkrows(lambda x:apply(P,apply(P,x)),2*n)
        S=[x for x in range(1<<(2*n)) if apply(P,x)==x]
        p=sum(pprod(t,x) for x in S)/2**i
        p0=rd(v,l,H)
        assert p==p0 and p0==rd(v,q^l,H)
        r,D,K=disjoint(P)
        exp,cent=expected(t,P,eta)
        assert p*p==exp<=cent<=c0**r
        e=entropy(T,D,l)
        assert 2*e<=3*K
        score,sz,newmask=min((entropy(T,a,l),a.bit_count(),a) for a in range(1<<n))
        assert score<=e and newmask&last==last and abs(sz-i)<=score
        last=newmask
        if n<=3:
            J=[P0]*(1<<(2*n))
            for x in range(1<<n):
                st=[P0]*(1<<n);st[x]=ONE
                st,h=state(gs,st)
                for y,w in enumerate(st): J[x|(y<<n)]=w
            assert rd(J,newmask|(l<<n),h+n)==F(1,2**score)
            jit+=1
        ct+=1
print("PASS",ct,"Clifford cut purities, block screens and nested entropy witnesses,",
      jit,"explicit Choi reductions")
