#!/usr/bin/env python3
"""Exact Fourier density, support-sector and rank-padding checks."""
from fractions import Fraction
from itertools import product
from math import comb
from random import Random

if not __debug__:
    raise RuntimeError("Run with ordinary Python, not -O.")

ZE=(0,0,0,0)
ON=(1,0,0,0)
def zadd(a,b):return tuple(x+y for x,y in zip(a,b))
def zmulz(a,k):
    v=[0]*4
    for j,x in enumerate(a):
        l=(j+k)%8
        v[l%4]+=x if l<4 else -x
    return tuple(v)
def dot(x,y):return (x&y).bit_count()&1
def hp(a,b,s=0):return (a,b,((a&b).bit_count()+2*s)%4)
def trans(p): return (p[0],p[1],(p[2]+2*dot(p[0],p[1]))%4)
def join(p,q,n):
    return (p[0]^(q[0]<<n),p[1]^(q[1]<<n),(p[2]+q[2])%4)
I=(0,0,0)
def act(v,p,s=0):
    return {w^p[0]:zmulz(x,2*p[2]+4*dot(w,p[1])+s) for w,x in v.items()}
def add(v,w):
    d=v.copy()
    for i,a in w.items():
        b=zadd(a,d.get(i,ZE))
        if b==ZE:d.pop(i,None)
        else:d[i]=b
    return d
def phase(v,k):return {i:zmulz(a,k) for i,a in v.items()}
def scale(v,k):return {i:tuple(k*u for u in a) for i,a in v.items()}
def proj(v,p,k):return add(v,act(v,p,k))
def compare(v,d,w,e):
    return scale(v,1<<max(0,e-d))==scale(w,1<<max(0,d-e))

def get_modes(n,axes,sg):
    v={0:ON};d=0
    for p,s in zip(axes,sg):
        left=join(p,I,n);right=join(I,trans(p),n)
        if s==0:v=proj(v,join(p,trans(p),n),0);d+=1
        else:
            v=proj(proj(v,left,4 if s==1 else 0),right,0 if s==1 else 4)
            d+=2
    return v,d

def direct_grid(n,axes,ks):
    v={0:ON};d=0
    for p,j in zip(axes,ks):
        if j==0:continue
        elif j==2:v=act(v,join(p,trans(p),n))
        else:
            # Conjugation with (I - i P)/sqrt(2) or its inverse.
            s=-2 if j==1 else 2
            v=proj(proj(v,join(p,I,n),s),join(I,trans(p),n),-s);d+=1
    return v,d

def support_sector(n,axes,flags,ks):
    v={0:ON};d=0
    for p,f,k in zip(axes,flags,ks):
        v=proj(v,join(p,trans(p),n),4*f);d+=1
        if f:
            assert k in (-1,1)
            v=proj(v,join(p,I,n),-2*k)
            v=add(phase(v,1),phase(v,-1));d+=1 # multiply by sqrt(2)/2
    return v,d

def gadd(a,b):return a[0]+b[0],a[1]+b[1]
def gmul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def gconj(a):return a[0],-a[1]
def gabs(a):return a[0]*a[0]+a[1]*a[1]
def gsum(t):
    a=b=0
    for x,y in t:a+=x;b+=y
    return a,b
def rank2(vs):
    basis={}
    for v in vs:
        while v:
            q=v.bit_length()
            if q in basis:v^=basis[q]
            else:basis[q]=v;break
    return len(basis)
def nuclear_sq(n,v,d):
    if not v:return Fraction(0)
    assert all(z[1]==z[3]==0 for z in v.values())
    m=1<<n
    a=[[v.get(j*m+i,ZE)[::2] for j in range(m)] for i in range(m)]
    g=[[gsum(gmul(a[i][k],gconj(a[j][k])) for k in range(m))
        for j in range(m)] for i in range(m)]
    tr=sum(g[i][i][0] for i in range(m))
    tr2=sum(gabs(z) for row in g for z in row)
    assert tr>0 and (tr*tr)%tr2==0
    rank=tr*tr//tr2
    assert rank&(rank-1)==0
    for i,j in product(range(m),repeat=2):
        b=gsum(gmul(g[i][k],g[k][j]) for k in range(m))
        assert (tr*b[0],tr*b[1])==(tr2*g[i][j][0],tr2*g[i][j][1])
    assert tr&(tr-1)==0
    return Fraction(rank*tr,1<<(2*d))

def reduce_sum(terms):
    d=max(q for a,q in terms); v={}
    for a,q in terms: v=add(v,scale(a,1<<(d-q)))
    return v,d
def tr_p(n,v,p):
    r=ZE
    for x,a in v.items():
        i=x&((1<<n)-1); j=x>>n
        if i^p[0]==j:
            r=zadd(r,zmulz(a,2*p[2]+4*dot(i,p[1])))
    return r
def mulp(p,q):
    return (p[0]^q[0],p[1]^q[1],(p[2]+q[2]+2*dot(p[1],q[0]))%4)

rng=Random(993882)
counts=[0]*7
for i in range(24):
    n=rng.randrange(1,4); t=rng.randrange(1,5)
    axes=[hp(rng.randrange(1<<n),rng.randrange(1<<n),rng.randrange(2)) for _ in range(t)]
    ks=[rng.choice([-1,1]) for _ in axes]
    raw={g:direct_grid(n,axes,g) for g in product(range(4),repeat=t)}
    modes={}
    for s in product([-1,0,1],repeat=t):
        v,d=get_modes(n,axes,s); modes[s]=v,d
        coeff,cd=reduce_sum([(phase(w,-2*sum(x*y for x,y in zip(g,s))),e+2*t)
                              for g,(w,e) in raw.items()])
        assert compare(v,d,coeff,cd)
        counts[0]+=1
        ns=nuclear_sq(n,v,d); rank=rank2(p[0] for p,z in zip(axes,s) if z)
        assert ns<=Fraction(1,1<<(2*rank))
        if not any(s):assert ns==1
        counts[1]+=bool(v)
    for f in product(range(2),repeat=t):
        v,d=support_sector(n,axes,f,ks)
        seq=[(phase(a,sum(x*y for x,y in zip(s,ks))),q) for s,(a,q) in modes.items()
             if tuple(int(x!=0) for x in s)==f]
        w,e=reduce_sum(seq)
        assert compare(v,d,w,e)
        counts[2]+=1

    # Form a tied scalar by merging alternate occurrences, independently
    # of whether its frequency is extremal or central.
    groups=[j%2 for j in range(t)]
    sizes=[groups.count(x) for x in range(2)]
    binmap={}
    O=hp(rng.randrange(1<<n),rng.randrange(1<<n),rng.randrange(2))
    for s,(a,d) in modes.items():
        freq=tuple(sum(z for j,z in enumerate(s) if groups[j]==k) for k in range(2))
        base=(tr_p(n,a,O),d)
        binmap.setdefault(freq,[]).append(base)
    rk=rank2(p[0] for p in axes)
    for fr,terms in binmap.items():
        A,D=reduce_sum([({0:a} if a!=ZE else {},b) for a,b in terms])
        c=A.get(0,ZE)
        assert c[1]==c[3]==0
        B=Fraction(1,1<<rk)
        for m,k in zip(sizes,fr):B*=comb(2*m,m-abs(k))
        assert Fraction(gabs(c[::2]),1<<(2*D))<=min(B,Fraction(1))**2
        counts[6]+=1

# Exact saturation for every rank, with a Hermitian cos-selecting readout:
# O=(product Z) times the stabilizer projector to unanimous Y eigenvalues.
for t in range(1,6):
    for n in range(1,min(t,3)+1):
        axes=[hp(1<<(i%n),1<<(i%n)) for i in range(t)]
        assert rank2(p[0] for p in axes)==n
        stab=[hp(1|(1<<j),1|(1<<j)) for j in range(1,n)]
        ops=[]
        for bit in product(range(2),repeat=n-1):
            p=hp(0,(1<<n)-1)
            for a,q in zip(bit,stab):
                if a:p=mulp(p,q)
            ops.append(p)
        for s in product([-1,0,1],repeat=t):
            v,d=get_modes(n,axes,s)
            got=ZE
            for p in ops:got=zadd(got,tr_p(n,v,p))
            expect=Fraction(1,1<<n) if s==(1,)*t or s==(-1,)*t else Fraction(0)
            assert got[1:]==(0,0,0)
            assert Fraction(got[0],1<<(d+n-1))==expect
            counts[3]+=1
        v,d=get_modes(n,axes,(1,)*t)
        assert nuclear_sq(n,v,d)==Fraction(1,1<<(2*n))
        counts[4]+=1

# A genuinely interleaved fixture has nontrivial Schmidt rank even though
# it includes nonzero signed coordinates.
axes=[hp(1,0),hp(2,2),hp(3,0),hp(0,3)]
for s in product([-1,0,1],repeat=len(axes)):
    v,d=get_modes(2,axes,s)
    if any(s) and v:
        tr=sum(gabs(a[::2]) for a in v.values())
        if nuclear_sq(2,v,d)>Fraction(tr,1<<(2*d)): counts[5]+=1
assert counts[5]>0
print("DFT matrices / nonzero flat spectra / T sectors / sharp readout modes / sharp ranks / nontrivial Schmidt / tied bins:",
      *counts)
print("PASS")
