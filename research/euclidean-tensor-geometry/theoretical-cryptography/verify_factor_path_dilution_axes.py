"""Exact tail factors, radical-gap and three-axis root checks."""
from fractions import Fraction as F
from itertools import product
from math import comb
from random import Random

if not __debug__:
    raise RuntimeError("normal Python3 required")

def par(x):
    return x.bit_count()&1

def lab(x,z):
    return par(x&z)

def sym(a,b):
    return par((a[0]&b[1])^(a[1]&b[0]))

def rank(vs):
    piv={}
    for x in vs:
        while x and x.bit_length() in piv:
            x^=piv[x.bit_length()]
        if x:piv[x.bit_length()]=x
    return len(piv)

def expand(L):
    s=[(0,0)]
    for a,b in L:
        s += [(a^x,b^z) for x,z in s]
    return s

def xmask(M,z):
    return sum(par(row&z)<<i for i,row in enumerate(M))

def hdiff(W,n):
    bad={a for a in range(1<<n) if any(x==(z&a) for x,z in W[1:])}
    return bad

def root_sum(W,A):
    T=F(0)
    for x,z in W[1:]:
        if x&~z&~A: continue
        u=((x|z)&A).bit_count()
        w=(z&~A).bit_count()
        T+=F(1,(3**u)*(2**w))
    return T

def extend(M,D,roots,lengths):
    new=M[:]+[0]*sum(lengths)
    at=len(M)
    for i,ell in zip(roots,lengths):
        for other in range(at,at+ell):
            new[i]|=1<<other
            new[other]|=1<<i
            i=other
        at+=ell
    return new

rng=Random(128192)
tail=bybase=0
for n in range(2,6):
    for step in range(22):
        M=[0]*n
        for i in range(n):
            for j in range(i+1,n):
                if rng.randrange(2): M[i]|=1<<j; M[j]|=1<<i
        R=rng.randrange(1,1<<n)
        roots=sorted(rng.sample(range(n),1+step%min(3,n)))
        le=[rng.randrange(1,4) for _ in roots]
        G=extend(M,R,roots,le)
        tally={}
        for z1 in range(1<<len(G)):
            zz=z1&((1<<n)-1)
            if par(zz&R): continue
            x=xmask(G,z1)
            if not x&~z1:
                tally[zz]=tally.get(zz,F(0))+F(1,1<<z1.bit_count())
        for z in range(1<<n):
            if par(z&R):continue
            x=xmask(M,z)
            val=F(1)
            for i in range(n):
                a,b=x>>i&1,z>>i&1
                if not (a or b):continue
                if i not in roots:
                    val*= F(1,2) if b else 0
                else:
                    q=F((-1)**le[roots.index(i)],1<<le[roots.index(i)])
                    val*= (1+q/2)/3 if b else (1-q)/3
            assert val==tally.get(z,F(0))
            bybase+=1
        tail+=1

# A sharp rank-two exterior symplectic chart with exactly two root labels.
M=[8,4,2,1]; R=3; i=2
W=sorted((xmask(M,z),z) for z in range(16) if not par(z&R))
assert W[0]==(0,0)
valid=[(x,z) for x,z in W[1:] if not (x&~z&~(1<<i))]
assert {(x,z) for x,z in valid}=={(13,11),(15,15)}
assert all((x|z)>>i&1 for x,z in valid)
assert root_sum(W,1<<i)==F(1,12)

def radical(W,L):
    return [p for p in W if all(not sym(p,b) for b in L)]

hered=trees=good_nonzero=0
for n in range(1,7):
    for run in range(80):
        L=[]
        while len(L)<n:
            a,b=rng.randrange(1<<n),rng.randrange(1<<n)
            if rank([x|(z<<n) for x,z in L]+[a|(b<<n)])>len(L):
                L.append((a,b))
        W=expand(L)
        rad=radical(W,L)
        if hdiff(rad,n):continue
        s=rank([sum(sym(u,v)<<i for i,v in enumerate(L)) for u in L])//2
        bad=hdiff(W,n)
        if bad:
            assert F(len(bad),1<<n)>=F(1,1<<(2*s))
            good_nonzero+=1
        for Lc in product([-1,0,1],repeat=n):
            mask=sum(1<<i for i,st in enumerate(Lc) if st!=-1)
            bits=sum(1<<i for i,st in enumerate(Lc) if st==1)
            keep=[u for u in range(1<<n) if u&mask==bits]
            b=[u for u in keep if u in bad]
            if b:
                for t in keep:
                    assert min((t^v).bit_count() for v in b)<=2*s
                    hered+=1
        trees+=1

def purity(t):
    return sum(F(comb(t,j)*(2**t),3**t*(2**min(j,t-j+1)))
               for j in range(t+1))-1
bb=[purity(t) for t in range(65)]
assert bb[0]==bb[1]==0 and bb[2]==F(1,9)
assert all(x<=y<=F(1,2) for x,y in zip(bb,bb[1:]))

one=multi=0
for n in range(2,8):
    for step in range(35):
        L=[]
        while len(L)<n-1:
            p=(rng.randrange(1<<n),rng.randrange(1<<n))
            if all(not sym(p,b) for b in L):
                if rank([x|(z<<n) for x,z in L]+[p[0]|(p[1]<<n)])>len(L):
                    L.append(p)
        W=expand(L)
        if step<15:
            A=1<<rng.randrange(n)
            if any(not ((x|z)&A) and not (x&~z) for x,z in W[1:]):
                continue
            h=root_sum(W,A)
            assert not h or h>=F(1,12)
            one+=1
        else:
            tt=rng.randrange(2,n+1)
            A=sum(1<<i for i in rng.sample(range(n),tt))
            assert root_sum(W,A)>=bb[tt]
            multi+=1
print("finite tail graphs:",tail,"conditional base masses:",bybase)
print("admissible nonisotropic spaces:",trees,
      "nonempty:",good_nonzero,"hereditary subcube points:",hered)
print("one-root and multi-root tests:",one,multi,"exact b_2:",bb[2])
print("path dilution: exact checks pass")
