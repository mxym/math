#!/usr/bin/env python3
"""Exact finite certificates for the two-qubit envelope and block axis bound."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod
from random import Random

if not __debug__:
    raise RuntimeError("exact replay requires assertions")

def basis(vectors):
    B={}
    for x in vectors:
        while x:
            j=x.bit_length()-1
            if j in B: x^=B[j]
            else:
                B[j]=x
                break
    return list(B.values())

def rank(vectors): return len(basis(vectors))
def span(B):
    vals=[0]
    for x in B: vals+= [x^y for y in vals]
    return vals

def sym(x,y,b):
    m=(1<<b)-1
    return (((x&m)&(y>>b)).bit_count()+((y&m)&(x>>b)).bit_count())&1

def lags(b):
    pools={(0,)}
    for k in range(b):
        nxt=set()
        for L in pools:
            for x in range(1,4**b):
                if x not in L and all(sym(x,y,b)==0 for y in L):
                    nxt.add(tuple(sorted((*L,*(x^y for y in L)))))
        pools=nxt
    return sorted(pools)

def planes2():
    return sorted({frozenset((0,a,b,a^b)) for a in range(1,16)
                   for b in range(1,16) if sym(a,b,2)})

def numerator(a,x,z):
    re=im=0
    for y,(ar,ai) in enumerate(a):
        br,bi=a[y^x]
        sig=(-1)**((y&z).bit_count()&1)
        re+=sig*(ar*br+ai*bi)
        im+=sig*(ai*br-ar*bi)
    return re*re+im*im
def spec(a,n):
    norm=sum(x*x+y*y for x,y in a)
    return [F(numerator(a,j&((1<<n)-1),j>>n),norm**2) for j in range(4**n)]

L1,L2,L3=lags(1),lags(2),lags(3)
assert (len(L1),len(L2),len(L3))==(3,15,135)
C2=planes2()
assert len(C2)==20
# The explicit F_2-linear isometry to even subsets modulo the full set.
E=[]
for x in range(16):
    m=0
    for j,t in enumerate((3,24,6,48)):
        if x>>j&1: m^=t
    if m.bit_count()==4: m^=63
    E.append(m)
assert len(set(E))==16 and E[0]==0 and all(t.bit_count()==2 for t in E[1:])
assert all(sym(a,b,2)==((E[a]&E[b]).bit_count()&1) for a in range(16) for b in range(16))
matchings={(a,b,c) for a,b,c in combinations(range(1,16),3)
           if (E[a]|E[b]|E[c])==63}
assert matchings=={L[1:] for L in L2}

rng=Random(281119)
names=list(range(1,16))
two=0
for _ in range(128):
    a=[(rng.randrange(-4,5),rng.randrange(-4,5)) for i in range(4)]
    if all(x==(0,0) for x in a): continue
    w=spec(a,2)
    assert sum(w)==4 and w[0]==1 and min(w)>=0
    for x in range(16):
        assert 4*w[x]==sum((-1)**sym(x,y,2)*w[y] for y in range(16))
    for v in range(6):
        assert sum(w[j] for j in names if (E[j]>>v)&1)==1
    for c in combinations(range(6),3):
        mask=sum(1<<i for i in c)
        assert sum(w[j] for j in names if E[j]&mask==E[j])<=1
    for C in C2:
        assert F(0)<=sum(w[j] for j in C if j)<=1
    two+=1

a=[(1,0),(-1,0),(1,0),(0,1),(0,0),(0,0),(0,0),(1,0)]
S={3,6,7,9,10,18,19,21,33,35,36,41,42,43,47,49,52,58,62}
def linear(weights): return sum((1+(j==21))*weights[j] for j in S)
w=spec(a,3)
assert sum(w)==8 and w[0]==1
assert max(linear([int(j in L) for j in range(64)]) for L in L3)==3
assert linear(w)==F(16,5)>3

def gs(x,y,bs,offs):
    ans=0
    for b,o in zip(bs,offs):
        m=(1<<(2*b))-1
        ans^=sym((x>>o)&m,(y>>o)&m,b)
    return ans

def F_info(B,bs,offs):
    r0=rank(sum(gs(x,y,bs,offs)<<i for i,y in enumerate(B)) for x in B)
    assert r0%2==0
    return len(B)-r0//2,r0//2

def quota(B,bs,offs):
    l=len(B); dims=list(zip(bs,offs))
    v=[sum(((x>>j)&1)<<i for i,x in enumerate(B)) for j in range(2*sum(bs))]
    sets=[list(range(o,o+2*b)) for b,o in dims]
    best=l
    for T in product((0,1),repeat=len(bs)):
        cost=sum(T[i]*bs[i] for i in range(len(bs)))
        best=min(best,cost+rank(v[j] for i in range(len(bs)) if not T[i] for j in sets[i]))
    literal=max(rank(v[j] for sub in chosen for j in sub)
                for chosen in product(*(list(combinations(s,bs[i])) for i,s in enumerate(sets))))
    assert literal==best
    return best

def step(B,i,L,bs,offs):
    b=bs[i]; o=offs[i]; mask=(1<<(2*b))-1
    oldF,oldR=F_info(B,bs,offs)
    restricted=[x for x in span(B) if ((x>>o)&mask) in L]
    restr=basis(restricted)
    midF,midR=F_info(restr,bs,offs)
    stripped=basis(x&~(mask<<o) for x in restr)
    endF,endR=F_info(stripped,bs,offs)
    a=len(restr)-len(stripped)
    assert endR==midR and endF==midF-a and oldF>=midF
    return stripped,a,oldF-midF

moments=paths=0
for bs in ((1,2),(2,2),(1,1,2),(2,2,1)):
    offs=[2*sum(bs[:i]) for i in range(len(bs))]
    dim=2*sum(bs)
    for _ in range(19):
        B=basis(rng.randrange(1<<dim) for i in range(rng.randrange(dim+1)))
        ell=len(B)
        f,r=F_info(B,bs,offs)
        m=quota(B,bs,offs)
        assert m>=r
        alph=[L1 if b==1 else L2 for b in bs]
        probs=[]
        eta=F(1)
        for b,A in zip(bs,alph):
            N=[rng.randrange(1,8) for t in A]
            D=sum(N)
            weights=[F(n,D) for n in N]
            probs.append(list(zip(A,weights)))
            eta=min(eta,*[1-sum(p for L,p in zip(A,weights) if x in L)
                           for x in range(1,4**b)])
            if b==2:
                eta=min(eta,*[sum(p for L,p in zip(A,weights) if C&set(L)=={0}) for C in C2])
        assert eta>0
        E=F(0)
        for vals in product(*probs):
            Ls,P=zip(*vals)
            rows=[]
            for i,(A,b,o) in enumerate(zip(Ls,bs,offs)):
                for t in basis(A):
                    rows.append(sum(sym((x>>o)&((1<<(2*b))-1),t,b)<<j for j,x in enumerate(B)))
            d=ell-rank(rows)
            E+=prod(P)*2**d
        assert E<=2**f*(1-eta**2/2)**((m-r+7)//8)
        moments+=1
        for _ in range(3):
            chosen=[rng.choice(A) for A in alph]
            order=list(range(len(bs))); rng.shuffle(order)
            intact=sum(all(((x>>o)&((1<<(2*b))-1)) in A
                           for A,b,o in zip(chosen,bs,offs)) for x in span(B))
            C=B
            tot_a=tot_loss=0
            for i in order:
                C,a,loss=step(C,i,chosen[i],bs,offs)
                tot_a+=a; tot_loss+=loss
            assert C==[] and 2**tot_a==intact and tot_a+tot_loss==f
            paths+=1

assert two==128 and moments==76 and paths==228
print("PASS",two,"two-qubit exact spectra and matching constraints;",
      len(L3),"three-qubit Lagrangians, witness 16/5 vs 3;",
      moments,"weighted block moments;",paths,"projection/penalty paths")
