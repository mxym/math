#!/usr/bin/env python3
"""Independent finite exact test using only dependent projection streams."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product

A="abcd"
pairs=("a","b","c","d","ab","bc")
zero=tuple("" for _ in pairs)
one={zero:F(1)}

def trace(s): return tuple("".join(x for x in s if x in a) for a in pairs)
def mulkey(x,y): return tuple(a+b for a,b in zip(x,y))
def clean(p): return {w:c for w,c in p.items() if c!=0}
def plus(P,Q,c=1):
    R=defaultdict(F,P)
    for w,z in Q.items(): R[w]+=c*z
    return clean(R)
def mul(P,Q):
    R=defaultdict(F)
    for x,a in P.items():
        for y,b in Q.items(): R[mulkey(x,y)]+=a*b
    return clean(R)
def power(P,j):
    R=one
    for _ in range(j): R=mul(R,P)
    return R
def tens(words):
    p=defaultdict(F)
    for w,c in words: p[trace(w)]+=c
    assert sum(p.values())==1
    return dict(p)
def scale(p,c): return {z:c*v for z,v in p.items()}
def mask(p): return {i for i,v in enumerate(next(iter(p))[:4]) if v}
def independent(P,Q):
    m,n=mask(P),mask(Q)
    return not m&n and not any({x,y} in ({0,1},{1,2}) for x in m for y in n)
def length(z): return sum(map(len,z[:4]))
def bnf(U,j,q): return plus(one,power(U,j),q)
def collapse(seq,directions):
    p=one
    for i,j,q in seq: p=mul(p,bnf(directions[i],j,q))
    return p

def trim(p):
    while p and not p[-1]: p.pop()
    return p
def sprod(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]+=x*y
    return trim(c)
def rem(a,b):
    a=list(a)
    while len(a)>=len(b):
        d=len(a)-len(b); z=a[-1]/b[-1]
        for j,y in enumerate(b): a[d+j]-=z*y
        trim(a)
    return a
def gcd(a,b):
    while b: a,b=b,rem(a,b)
    return [x/a[-1] for x in a] if a else []
def coords(P,U):
    w0=max(U); b=U[w0]
    def C(Q):
        R={}
        for w,z in Q.items():
            if all(y.startswith(x) for x,y in zip(w0,w)):
                R[tuple(y[len(x):] for x,y in zip(w0,w))]=z/b
        return R
    out=defaultdict(dict); P0=P; j=0
    while P0:
        P1=C(P0); Rj=plus(P0,mul(U,P1),-1)
        assert not C(Rj)
        for z,c in Rj.items(): out[z][j]=c
        P0=P1; j+=1
    return {z:[coeff.get(i,F(0)) for i in range(max(coeff)+1)] for z,coeff in out.items()}
def divisor(P,U):
    g=[]
    for p in coords(P,U).values():
        g=gcd(g,p)
        if len(g)==1: return [F(1)]
    return [x/g[0] for x in g]
def eval_poly(f,U):
    p={}
    for j,c in enumerate(f):
        if c: p=plus(p,power(U,j),c)
    return p

directions=[
    tens([("ab",F(1,3)),("ba",F(2,3))]),
    tens([("ab",F(2,3)),("ba",F(1,3))]),
    tens([("a",F(1))]),tens([("b",F(1))]),
    tens([("d",F(1))]),tens([("c",F(1))]),
    tens([("abc",F(1,2)),("bca",F(1,2))]),
]
symbols=[(i,1,F(1)) for i in range(7)]+[(0,2,F(2)),(4,2,F(3))]
vectors=compared=nonlocal_n=barrier_n=removed=0
laws={}
for n in range(4):
  for seq in product(symbols,repeat=n):
    P=collapse(seq,directions); vectors+=1
    for i,U in enumerate(directions):
        expected=[F(1)]; kept=[]; stopped=False
        for elem in seq:
            j,e,q=elem
            if stopped:
                kept.append(elem)
            elif j==i:
                expected=sprod(expected,[F(1)]+[F(0)]*(e-1)+[q])
            elif independent(U,directions[j]):
                kept.append(elem)
            else:
                stopped=True; kept.append(elem)
        assert divisor(P,U)==expected
        compared+=1
        if len(expected)>1:
            assert mul(eval_poly(expected,U),collapse(kept,directions))==P
            removed+=1
            if seq[0][0]!=i: nonlocal_n+=1
        if stopped and any(j==i for j,_,_ in kept): barrier_n+=1
    # Canonical least representative by adjacent allowed swaps.
    # For the small words in this loop use a complete orbit, not a sorting heuristic.
    todo=[seq]; orbit={seq}
    while todo:
        s=todo.pop()
        for k in range(len(s)-1):
            i,j=s[k][0],s[k+1][0]
            if i==j or independent(directions[i],directions[j]):
                v=s[:k]+s[k:k+2][::-1]+s[k+2:]
                if v not in orbit: orbit.add(v);todo.append(v)
    key=tuple(sorted(P.items()))
    old=laws.setdefault(key,min(orbit))
    assert old==min(orbit)

# The example in the proof has both kinds of intervening factor.
seq=((0,1,F(1)),(4,1,F(3)),(0,2,F(2)),(3,1,F(4)),(0,1,F(5)))
p=collapse(seq,directions)
assert divisor(p,directions[0])==[F(1),F(1),F(2),F(2)]
assert divisor(p,directions[4])==[F(1),F(3)]
assert divisor(p,directions[1])==[F(1)]

# Finite rational valuation illustration with repeated length and odds.
u=tens([("abc",F(1,2)),("bca",F(1,2))])
assert set(map(length,u))=={3}
tags=(2,3,5,7)
def tag(s):
    x=1
    for a,p in zip(s[:4],tags): x*=p**len(a)
    return x
assert {tag(s) for s in u}=={30}
p=mul(bnf(u,1,F(11,13)),bnf(directions[1],1,F(11,13)))
ordinary=defaultdict(F); tagged=defaultdict(F)
for s,w in p.items():
    ordinary[length(s)]+=w; tagged[length(s)]+=w*tag(s)
q=F(11,13)
assert clean(ordinary)=={0:F(1),2:q,3:q,5:q*q}
assert clean(tagged)=={0:F(1),2:6*q,3:30*q,5:180*q*q}
print("positive laws / directional gcds / exact removals:",vectors,compared,removed)
print("nonlocal removals / stopped directions / different laws:",nonlocal_n,barrier_n,len(laws))
print("ordered barrier and scalar tag examples: PASS")
