#!/usr/bin/env python3
from collections import Counter
from fractions import Fraction as F
from math import gcd,prod
from random import Random

def bits(n):return [j for j in range(n.bit_length()) if n>>j&1]
def nonzero(d):return {k:v for k,v in d.items() if k!=1 and v}

def zero_log(q):
    """Combine equal logs then refine one gcd at a time; no expanded powers."""
    q=Counter(nonzero(q))
    while True:
        L=sorted(nonzero(q))
        pair=next(((a,b,gcd(a,b)) for i,a in enumerate(L) for b in L[i+1:] if gcd(a,b)>1),None)
        if pair is None:return not nonzero(q)
        a,b,g=pair;u=q.pop(a);v=q.pop(b)
        q[g]+=u+v;q[a//g]+=u;q[b//g]+=v
        q.pop(1,None)

def H(p,d,m):
    for x in p:
        if x:
            d[x.numerator]-=m*x;d[x.denominator]+=m*x

def single(xs):
    C=2*prod(a for a,b in xs)
    B=2+max([1,(C*sum(abs(b) for a,b in xs)).bit_length()]
                    +[(C*abs(b)*a).bit_length() for a,b in xs])
    W=1<<B
    out=[]
    for a,b in xs:
        if b>0:out.extend((F(1<<j,W*a),B-j) for j in bits(C*b*a))
        else:out.extend((F(a<<j,W),B-j) for j in bits(C*(-b)//a))
    out.extend((F(1<<j,W),B-j) for j in bits(W-C*sum(abs(b) for a,b in xs)))
    p=[x for x,j in out]
    assert min(p)>0 and sum(p)==1
    return p,sum(x*j for x,j in out),F(C,W)

def star(xs):
    C=2*prod(a for a,b in xs)
    d=sum((C//a)*b*sum(j<<j for j in bits(a)) for a,b in xs)
    assert d%2==0
    W=1<<(1+(C*sum(abs(b) for a,b in xs)+abs(d)+4).bit_length())
    groups=[]
    for a,b in xs:
        vals=[(C//a)*abs(b)*(1<<j) for j in bits(a)]
        groups.append((b>0,vals))
    if d:groups.append((d>0,[abs(d)//2]*2))
    groups.extend([(True,[1,1]),(False,[1,1])])
    groups.append((True,[W-sum(sum(l) for s,l in groups)]))
    A=[];B=[]
    for sign,l in groups:
        a,b=[F(j,W) for j in l],[F(sum(l),W)]
        if sign:A.extend(a);B.extend(b)
        else:A.extend(b);B.extend(a)
    assert sum(A)==sum(B)==1 and all(min(x)>0 for x in (A,B))
    assert any(y and len(l)>1 for y,l in groups) and any(not y and len(l)>1 for y,l in groups)
    return A,B,F(C,W)

r=Random(911)
fixtures=[[],[(2,1)],[(2,-1)],[(9,1),(3,-2)],[(2**100+17,2**120),(2**80+3,-3**60)],
          [(16,2**100),(2,-2**102)],[(2**151,3**91),(2**151,-3**91)]]
for _ in range(330):
    fixtures.append([(r.randrange(2,33),b) for b in [r.randrange(-13,14) for j in range(r.randrange(1,7))] if b])
single_count=joint_count=atoms=0
for xs in fixtures:
    p,t,s=single(xs)
    d=Counter(); H(p,d,F(1));d[2]-=t
    for a,b in xs:d[a]-=s*b
    assert t>=0 and zero_log(d)
    single_count+=1;atoms+=len(p)
    A,B,s=star(xs)
    d=Counter();H(A,d,F(1));H(B,d,F(-1))
    for a,b in xs:d[a]-=s*b
    assert zero_log(d)
    joint_count+=1;atoms+=len(A)+len(B)
print("single-threshold identities / dyadic-star identities / listed marginal atoms:",single_count,joint_count,atoms)
