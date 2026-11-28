#!/usr/bin/env python3
"""Exact quotient, maximum-coset and conditioned-mixture checks."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb
from random import Random

def add(x,y):
    return tuple(a+b for a,b in zip(x,y))
def sub(x,y):
    return tuple(a-b for a,b in zip(x,y))
def q(x):
    return x[0]%2,x[1]%2,*x[2:]
def conv(P,Q,red=lambda x:x):
    out=defaultdict(F)
    for x,w in P.items():
        for y,v in Q.items():
            out[red(add(x,y))]+=w*v
    return dict(out)
def push(P,shift,red):
    out=defaultdict(F)
    for x,p in P.items():out[red(sub(x,shift))]+=p
    return dict(out)
def convolve(Ps,zero,red=lambda x:x):
    ans={zero:F(1)}
    for P in Ps:ans=conv(ans,P,red)
    return ans

S=((0,0,0),(2,0,0),(0,2,0),(2,2,0),(1,0,1),(3,0,1),(0,1,2))
rng=Random(47911)
panels=branches=masses=edges=0
for case in range(14):
    ps=[]
    for i in range(3+case%2):
        pts=rng.sample(S,2+rng.randrange(4))
        raw=[rng.randrange(1,7) for _ in pts]
        ps.append(dict(zip(pts,(F(r,sum(raw)) for r in raw))))
    anc=[];conditional=[];options=[];defects=F(0)
    for p in ps:
        g=push(p,(0,0,0),q)
        j=max(g,key=g.get)
        a=min(x for x in p if q(x)==j)
        anc.append(a)
        conditional.append({x:w/g[j] for x,w in p.items() if q(x)==j})
        d={x:w for x,w in p.items() if q(x)!=j}
        s=sum(d.values())
        defects+=s
        assert sum(v*w for x,v in p.items() for y,w in p.items()
                   if x<y and q(x)!=q(y))>=s/len(S)
        options.append([(None,g[j])]+list(d.items()))
    for x,y in combinations(S,2):
        old=sum(p.get(x,0)*p.get(y,0) for p in ps)
        new=sum(p.get(x,0)*p.get(y,0) for p in conditional)
        assert new>=old-defects
        edges+=1
    total=convolve(ps,(0,0,0))
    a=tuple(sum(x[i] for x in anc) for i in range(3))
    quot=convolve([push(p,u,q) for p,u in zip(ps,anc)],(0,0,0),q)
    assert quot==push(total,a,q)
    got=defaultdict(F)
    for branch in product(*options):
        shift=(0,0,0); w=F(1); active=[]
        for (x,v),p in zip(branch,conditional):
            w*=v
            if x is None:active.append(p)
            else:shift=add(shift,x)
        for x,v in convolve(active,(0,0,0)).items():
            got[add(x,shift)]+=v*w
            masses+=1
        branches+=1
    assert got==total
    panels+=1

for n in range(2,10):
    # Exact free-and-torsion quotient in the four-dimensional example.
    lam=F(3,8);p=F(2,7)
    z=(0,0,0,0)
    P=convolve([{z:1-lam/n,(1,0,1,0):lam/n}]*n
               +[{z:1-p,(0,1,0,1):p}],z,q)
    assert len(P)==2*(n+1)
    for k in range(n+1):
        for b in (0,1):
            assert P[k%2,b,k,b]==comb(n,k)*(lam/n)**k*(1-lam/n)**(n-k)*(p if b else 1-p)
print("conditioned panels / branches / evaluated masses / pair checks / mixed quotients:",
      panels,branches,masses,edges,8)
