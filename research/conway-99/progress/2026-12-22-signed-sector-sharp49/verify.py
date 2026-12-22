#!/usr/bin/env python3
"""An actual integer solution of the signed H-sector equations (not a graph realization)."""
from itertools import product
import sys
mode=sys.argv[1] if len(sys.argv)>1 else "333"; assert mode in ("333","335")
scale=5 if mode=="333" else 1
weight=9568 if mode=="333" else 5250
count=(7,-1,1,1,0,0,0,0,1,-1,-4,-3,-3,-5,-4,-4,0,-1,0,0,0,0,-1,4) if mode=="333" else (1,0,1,0,1,0,0,1,-28,0,0,0,0,0,0,0,3,3,2,2,1,2,2,1)
F=tuple(range(7)); W=list(product(F,repeat=6)); mult=lambda s,v:tuple(s*x%7 for x in v)
def dot(x,y):return scale*sum(a*b for a,b in zip(x,y))%7
def first(x):return next((a for a in x if a),0)
def av(t):return min(t,(-t)%7)
def key(x):return (av(x[0]),*sorted(map(av,x[1:])))
def sig(x):return (x[0] in (1,2,3))-(x[0] in (4,5,6))
def rref2(t,s):
    u=mult(pow(first(t),-1,7),t);i=next(i for i in range(6) if u[i])
    v=tuple((b-s[i]*a)%7 for a,b in zip(u,s))
    if not any(v):return None
    v=mult(pow(first(v),-1,7),v);j=next(j for j in range(6)if v[j])
    u=tuple((a-u[j]*b)%7 for a,b in zip(u,v))
    return (i,j,u,v) if i<j else (j,i,v,u)
X=[x for x in W if dot(x,x)==4]
Y=[x for x in W if first(x)==1 and dot(x,x)==0]
assert (len(X),len(Y))==(16856,2752)
ks=sorted({key(x)for x in X if sig(x)})
coef=dict(zip(ks,count))
f=lambda x:sig(x)*coef.get(key(x),0)
assert len(ks)==24 and sum(abs(f(x))for x in X)==2*weight
orb={}
for t in Y:
    # Projective scalars allow flipping first coordinate in addition to the five tail signs.
    o=min(key(mult(i,t))for i in range(1,7));orb.setdefault(o,t)
assert len(orb)==11
planes=set()
for t in orb.values():
    hs={rref2(t,s) for s in Y if dot(t,s)==0} - {None}
    assert len(hs)==50
    planes.update(hs)
assert len(planes)==549
rhsmap={2:-1,5:1,3:-25,4:25} if mode=="333" else {2:-4,5:4,3:13,4:-13,0:0}; n=0
for i,j,u,v in planes:
    other=[a for a in range(6) if a not in (i,j)]
    h=[tuple((a*x+b*y)%7 for x,y in zip(u,v))for a,b in product(F,repeat=2)]
    num=0
    for a in product(F,repeat=4):
        y=[0]*6
        for t,x in zip(other,a):y[t]=x
        if dot(y,y)!=4 or dot(u,y) or dot(v,y):continue
        z=sum(f(tuple((s+t)%7 for s,t in zip(y,q)))for q in h)
        rhs=7*rhsmap[scale*y[0]%7] if not u[0] and not v[0] else 0
        assert z==rhs
        num+=1
    assert num==8;n+=num
print('PASS: 49 same-signed',mode,'marks on one ray, other signed arrays zero. Target Lee mass',weight)
print('11 singular-point orbits; 549 representative planes; all',n,'oriented sector equations hold over Z.')
