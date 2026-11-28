#!/usr/bin/env python3
from collections import Counter
from fractions import Fraction as F
from math import gcd,prod
from random import Random

def refine(A):
    rows={i:Counter({a:1}) if a>1 else Counter() for i,a in enumerate(A)}
    B=set(A)-{1}
    steps=0
    while True:
        pair=next(((a,b,gcd(a,b)) for a in sorted(B) for b in sorted(B) if a<b and gcd(a,b)>1),None)
        if pair is None:break
        a,b,g=pair;new={g,a//g,b//g}-{1}
        for z in rows.values():
            x,y=z.pop(a,0),z.pop(b,0)
            z[g]+=x+y;z[a//g]+=x;z[b//g]+=y;z.pop(1,None)
        B=(B-{a,b})|new
        steps+=1
    for i,a in enumerate(A):
        assert prod(g**f for g,f in rows[i].items() if f)==a
    assert all(gcd(a,b)==1 for a in B for b in B if a!=b)
    return sorted(B),rows,steps

def vector(B,rows,nums,p):
    d=Counter()
    for x in p:
        if x:
            for g,t in rows[nums[x.numerator]].items():d[g]-=x*t
            for g,t in rows[nums[x.denominator]].items():d[g]+=x*t
    return [d[z] for z in B]

def rank(z):
    z=[list(v) for v in z];row=0
    if not z:return 0
    for j in range(len(z[0])):
        p=next((i for i in range(row,len(z)) if z[i][j]),None)
        if p is None:continue
        z[row],z[p]=z[p],z[row]
        for i in range(row+1,len(z)):
            a=z[i][j]/z[row][j]
            z[i]=[x-a*y for x,y in zip(z[i],z[row])]
        row+=1
    return row

def test(p,q):
    PQ=[a*b for a in p for b in q]
    sources=[p,q,PQ,[F(1,2)]*2,[F(1)],[F(1,3)]*3,[F(1,6)]*6]
    N=sorted({x for D in sources for y in D for x in [y.numerator,y.denominator] if x} | {2})
    B,rows,steps=refine(N)
    z=[vector(B,rows,{a:j for j,a in enumerate(N)},P) for P in sources]
    assert all(w==u+v for u,v,w in zip(z[0],z[1],z[2]))
    assert all(w==u+v for u,v,w in zip(z[3],z[5],z[6]))
    assert all(x==0 for x in z[4])
    assert rank(z)==rank([z[i] for i in [0,1,3,5]])>=2
    return steps,len(B)

r=Random(817)
counts=steps=bases=0
for it in range(280):
    x=[r.randrange(1,24) for j in range(r.randrange(1,8))]
    y=[r.randrange(1,24) for j in range(r.randrange(1,8))]
    p=[F(a,sum(x)) for a in x];q=[F(a,sum(y)) for a in y]
    a,b=test(p,q);steps+=a;bases+=b;counts+=1
a,b=test([F(1,2**300+1),F(2**300,2**300+1)],[F(1,3**400+1),F(3**400,3**400+1)])
print("exact dependence panels / gcd refinements / coprime atoms / large bases:",counts,steps,bases,b)
