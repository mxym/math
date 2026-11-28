#!/usr/bin/env python3
"""Finite exact/interval checks for the odd-prime conditioned Hellinger method."""
from fractions import Fraction as F
from itertools import product
from math import isqrt, prod
from random import Random

if not __debug__:
    raise RuntimeError("exact replay requires assertions")

B=2**39
def sqrt_interval(x):
    N=x.numerator*B**2
    t=isqrt(N//x.denominator)
    return F(t,B),F(t+(t*t*x.denominator!=N),B)
def add(x,y,p): return tuple((a+b)%p for a,b in zip(x,y))
def sub(x,y,p): return tuple((a-b)%p for a,b in zip(x,y))
def sc(x,a,p): return tuple(x_i*a%p for x_i in x)
def zero(n): return (0,)*n
def sym(x,y,p,blocks):
    off=0
    s=0
    for b in blocks:
        for i in range(off,off+b):
            s+=x[i]*y[i+b]-y[i]*x[i+b]
        off+=2*b
    return s%p

def qutrit_weight(a,b):
    p=3
    modes=list(product(range(p),repeat=b))
    idx={v:j for j,v in enumerate(modes)}
    N=sum(x*x for x in a)
    out={}
    for x in modes:
        for z in modes:
            c=[0]*3
            for y in modes:
                t=sum(k*l for k,l in zip(y,z))%3
                c[t]+=a[idx[y]]*a[idx[add(y,x,3)]]
            u,v,w=c
            out[x+z]=F(u*u+v*v+w*w-u*v-u*w-v*w,N*N)
    assert sum(out.values())==3**b and out[zero(2*b)]==1 and max(w for x,w in out.items() if any(x))<1
    for x,w in out.items():
        T=[sum(v for z,v in out.items() if sym(x,z,3,(b,))==j) for j in range(3)]
        assert T[1]==T[2] and 3**b*w==T[0]-T[1]
    return out

class Local:
    def __init__(self,p,Q):
        self.p=p
        self.Q=Q
        self.n=len(next(iter(Q)))
        self.z=zero(self.n)
        assert sum(Q.values())==1 and all(x==self.z or w<Q[self.z] for x,w in Q.items())
        self.D={d:sum(Q[x]*Q[sub(x,d,p)] for x in Q) for d in Q}
        self.cache={}
    def terms(self,d,a):
        p=self.p; Q=self.Q; key=d,a
        dp=sub(d,sc(a,2,p),p)
        if key not in self.cache:
            if not self.D[d]*self.D[dp]:
                self.cache[key]=((F(0),F(0)),(F(0),F(0)))
            else:
                exact=[Q[x]*Q[sub(x,d,p)]*Q[sub(x,a,p)]*Q[add(sub(x,d,p),a,p)]
                       for x in Q]
                ul,uh=map(sum,zip(*(sqrt_interval(y) for y in exact)))
                gl,gh=map(sum,zip(*(sqrt_interval(y/(self.D[d]*self.D[dp])) for y in exact)))
                self.cache[key]=((ul,uh),(gl,min(gh,F(1))))
        return self.cache[key]
    def zero_loss(self):
        z=max(self.terms(self.z,a)[1][1] for a in self.Q if a!=self.z)
        assert z<1
        return 1-z

W1=qutrit_weight([1,3,2],1)
W2=qutrit_weight([1,2,1,0,-1,3,2,1,-2],2)
p3=Local(3,{x:w/3 for x,w in W1.items()})
p3b=Local(3,{x:w/9 for x,w in W2.items()})
A=list(W2)
planes=set()
for x in A:
    for y in A:
        if sym(x,y,3,(2,)):
            planes.add(frozenset(add(sc(x,c,3),sc(y,d,3),3) for c in range(3) for d in range(3)))
assert len(planes)==90 and all(sum(W2[x] for x in C)<3 for C in planes)
# Test orbit strictness also with sparse, non-Weyl distributions at p=5.
P5={x:(2+3*x[0]+x[1])%7 for x in product(range(5),repeat=2)}
P5[(0,0)]=9
tot=sum(P5.values())
p5=Local(5,{x:F(w,tot) for x,w in P5.items()})
zeta=p3.zero_loss()
assert p3b.zero_loss()>0 and p5.zero_loss()>0
u=p3.D[(0,0)]
tau=min(2*min(u,p3.D[v]) for v in ((0,1),(1,0)))
assert tau>0

rng=Random(251128)
def trans(x,seq,p,bs):
    for v,s in seq: x=add(x,sc(v,s*sym(x,v,p,bs),p),p)
    return x
def project(x,L,seq,bs):
    p=3
    back=trans(x,[(v,-s) for v,s in seq[::-1]],p,bs)
    return trans(tuple(y if i in L else 0 for i,y in enumerate(back)),seq,p,bs)

replays=losses=0
for trial in range(18):
    p=3
    bs=(1,1)
    V=list(product(range(p),repeat=4))
    seq=[(rng.choice(V),1) for _ in range(trial%6)]
    pr={x:project(x,{0,1},seq,bs) for x in V}
    assert all(pr[pr[x]]==pr[x] and sym(pr[x],y,p,bs)==sym(x,pr[y],p,bs) for x in V for y in V)
    Q={x:p3.Q[x[:2]]*p3.Q[x[2:]] for x in V}
    lo0=hi0=F(0)
    for x in V:
        for y in V:
            a=pr[sub(x,y,p)]
            xl,xh=sqrt_interval(Q[x]*Q[y]*Q[sub(x,a,p)]*Q[add(y,a,p)])
            lo0+=xl; hi0+=xh
    lo=hi=hi_ag=F(0)
    for d,a in pr.items():
        dl,dr=d[:2],d[2:]
        al,ar=a[:2],a[2:]
        (l1,h1),(g1,G1)=p3.terms(dl,al)
        (l2,h2),(g2,G2)=p3.terms(dr,ar)
        lo+=l1*l2
        hi+=h1*h2
        hi_ag+=p3.D[dl]*p3.D[dr]*G1*G2
    assert lo<=hi0 and lo0<=hi and max(lo,lo0)<=hi_ag
    v=sum(W1[x[:2]]*W1[x[2:]] for x in set(pr.values()))/3
    assert v*v<=min(hi,hi0) 
    nonlocal_map=any(any(pr[x][2:]) for x in V if not any(x[2:])) or any(
                 any(pr[x][:2]) for x in V if not any(x[:2]))
    if nonlocal_map:
        # Thin to one entry across distinct blocks; the local support
        # directions used here are the canonical positive-mass differences.
        assert min(hi,hi0)<=1-tau*u*zeta/2
        losses+=1
    replays+=1

# Local virtual split in a full two-carrier input, with and without shifts.
affine=0
for t in ((0,0,0,0),(1,0,0,0),(0,2,1,0),(1,1,1,1)):
    P=lambda d:(d[0],0,d[2],0)
    out=sum(p3b.terms(d,add(P(d),t,3))[0][1] for d in W2)
    assert out<1
    affine+=1

def rankp(A,p):
    A=[list(row) for row in A]
    r=0
    for j in range(len(A[0])):
        u=next((i for i in range(r,len(A)) if A[i][j]%p),None)
        if u is None: continue
        A[r],A[u]=A[u],A[r]
        for i in range(r+1,len(A)):
            c=A[i][j]*pow(A[r][j],-1,p)%p
            A[i]=[(f-c*g)%p for f,g in zip(A[i],A[r])]
        r+=1
    return r

activations=0
for p in (3,5,7):
    for t in range(22):
        h=1+t%4
        while True:
            A=[[rng.randrange(p) for _ in range(h)] for _ in range(h)]
            if rankp(A,p)==h:break
        v=[rng.randrange(p) for _ in range(h)]
        w=F(rng.randrange(0,17),17)
        val=sum(w**sum((y+sum(x*z for x,z in zip(row,c)))%p!=0 for row,y in zip(A,v))
                for c in product((0,1),repeat=h))/2**h
        assert val<=((1+w)/2)**h
        activations+=1

assert losses>4 and replays==18 and activations==66
print("PASS",len(planes),"qutrit local split checks;",replays,"Hellinger regroupings and purity bounds;",
      losses,"strict crossed cases;",affine,"affine local strict losses;",activations,"odd-field activation tests")
