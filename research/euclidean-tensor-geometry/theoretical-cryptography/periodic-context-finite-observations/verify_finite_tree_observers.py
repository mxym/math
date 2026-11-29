#!/usr/bin/env python3
"""Exact controls for periodicity and typed observational quotients."""
from functools import lru_cache,reduce
from fractions import Fraction
from itertools import product
from math import lcm
from random import Random

def I(n):
    return tuple(tuple(int(i==j) for j in range(n)) for i in range(n))

def mm(A,B):
    return tuple(tuple(sum(a*b for a,b in zip(row,col)) for col in zip(*B)) for row in A)

def powm(A,m):
    T=I(len(A))
    while m:
        if m&1:
            T=mm(T,A)
        A=mm(A,A)
        m//=2
    return T

def polyprod(p,q):
    ans=[0]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q):
            ans[i+j]+=a*b
    return tuple(ans)

def exactdiv(p,q):
    p=list(p)
    assert q[-1]==1
    ans=[0]*(len(p)-len(q)+1)
    for i in reversed(range(len(ans))):
        a=p[i+len(q)-1]
        ans[i]=a
        for j,b in enumerate(q):
            p[i+j]-=a*b
    assert not any(p)
    return tuple(ans)

@lru_cache(None)
def cyc(m):
    p=(-1,)+(0,)*(m-1)+(1,)
    for j in range(1,m):
        if m%j==0:
            p=exactdiv(p,cyc(j))
    return p

def evalp(p,A):
    n=len(A)
    Z=tuple((0,)*n for _ in range(n))
    for a in reversed(p):
        Z=mm(Z,A)
        Z=tuple(tuple(x+a*(i==j) for j,x in enumerate(row)) for i,row in enumerate(Z))
    return Z

def nil(n):
    return tuple(tuple(int(j==i+1) for j in range(n)) for i in range(n))

def companion(p):
    s=len(p)-1
    return tuple(tuple(-p[i] if j==s-1 else int(i==j+1) for j in range(s)) for i in range(s))

def embed(A,n):
    s=len(A)
    return tuple(tuple(A[i][j] if i<s and j<s else 0 for j in range(n)) for i in range(n))

rng=Random(19820717)
cyc_count=0
good=0
bad=0
for n in range(1,5):
    orders=[j for j in range(1,2*n*n+1) if len(cyc(j))-1<=n]
    p=reduce(polyprod,(cyc(j) for j in orders),(0,)*n+(1,))
    L=lcm(*orders)
    assert len(p)-1<=n+2*n**3
    As=[I(n),nil(n)]+[embed(companion(cyc(j)),n) for j in orders]
    As.extend(tuple(tuple(rng.randrange(-1,2) for j in range(n)) for i in range(n))
              for _ in range(256))
    for A in As:
        q=not any(c for row in evalp(p,A) for c in row)
        assert q==(powm(A,n)==powm(A,n+L))
        good+=q
        bad+=not q
        cyc_count+=1
print("periodic polynomial panels:",cyc_count,good,bad)

def independent(vals):
    piv={}
    basis=[]
    for v in sorted(vals):
        h=[Fraction(c) for c in v]
        for j,b in sorted(piv.items()):
            c=h[j]
            h=[x-c*y for x,y in zip(h,b)]
        j=next((i for i,a in enumerate(h) if a),None)
        if j is not None:
            piv[j]=[x/h[j] for x in h]
            basis.append(v)
    return basis

# A typed multilinear evaluator. Unseen coordinates can grow, but a finite
# observer quotient factors each local construction exactly.
sorts=("A","B","S")
constants={"A":{(1,2)},"B":{(-1,3)},"S":set()}
rules=[
 ("A",("A",),lambda x:(-x[0],2*x[1])),
 ("B",("B",),lambda x:(x[0],-2*x[1])),
 ("A",("A","B"),lambda x,y:(x[0]*y[0],2*x[1]*y[1])),
 ("B",("B","A"),lambda x,y:(x[0]*y[0],-y[1]*x[1])),
 ("S",("A",),lambda x:x),
 ("S",("B",),lambda x:x),
]
eye2=((1,0),(0,1))
def raw_eval(rules,h):
    vals={s:set(constants[s]) for s in sorts}
    for _ in range(h):
        new={s:set(vals[s]) for s in sorts}
        for A,cs,F in rules:
            new[A].update(F(*t) for t in product(*(vals[s] for s in cs)))
        vals=new
    return vals

def outside(rules,V):
    W={s:set() for s in sorts}
    W["S"]={(1,0)}
    while True:
        nxt={s:set(W[s]) for s in sorts}
        for A,cs,F in rules:
            for i,B in enumerate(cs):
                menus=[(None,) if j==i else V[C] for j,C in enumerate(cs)]
                for t in product(*menus):
                    R=[F(*(t[:i]+(e,)+t[i+1:])) for e in eye2]
                    for p in W[A]:
                        nxt[B].add(tuple(sum(a*b for a,b in zip(p,u)) for u in R))
        nxt={s:set(independent(nxt[s])) for s in sorts}
        if all(len(nxt[s])==len(W[s]) for s in sorts):
            return nxt
        W=nxt

V=raw_eval(rules,4)
W=outside(rules,{s:independent(V[s]) for s in sorts})
assert all(len(W[s])==1 and all(x and not y for x,y in W[s]) for s in sorts)
assert {x[0] for x in V["S"]}=={-1,1}
assert len(V["S"])>2 and any(abs(x[1])>20 for x in V["S"])
for result,cs,F in rules:
    known={}
    for xs in product(*(V[s] for s in cs)):
        key=tuple(v[0] for v in xs)
        value=F(*xs)[0]
        assert key not in known or known[key]==value
        known[key]=value
extended=rules+[("S",("A",),lambda x:(x[0]+x[1],0))]
Ve=raw_eval(extended,4)
We=outside(extended,{s:independent(Ve[s]) for s in sorts})
assert len(We["A"])==2 and len(We["B"])==2
assert len({x[0] for x in Ve["S"]})>2

A=((1,1),(0,-1))
B=((1,0),(0,-1))
T=mm(A,B)
assert mm(A,A)==mm(B,B)==I(2)
assert all(powm(T,j)[0][1]==-j for j in range(1,41))
print("typed quotient controls:", [len(V[s]) for s in sorts],
      [len(W[s]) for s in sorts],[len(We[s]) for s in sorts],40)

# Distinct lines (1,a,a^2) in rational three-space, with signed radii.
# The two consecutive degrees avoid taking ambiguous roots.
lines=[(1,a,a*a) for a in range(-5,6)]
raw=[tuple(t*c for c in v) for v,t in product(lines,range(-5,6))]
maskchecks=0
for a in range(-5,6):
    recovered=set()
    for x,y,z in raw:
        g=reduce(lambda t,b:t*(y-b*x),(b for b in range(-5,6) if b!=a),1)
        P,Q=g*x,g*x*x
        if P:
            assert Fraction(Q,P)==x and (y,z)==(a*x,a*a*x)
            recovered.add(Fraction(Q,P))
        maskchecks+=1
    assert recovered==set(range(-5,6))-{0}
print("finite-line radial masks:",len(lines),maskchecks)

# Observer-independent defects for an exact diagonal unary model.
# All powers act on a raw 2D reachable space. Only the first output
# coordinate can be finite, even though all root forms are allowed.
T=((-1,0),(0,2))
p=reduce(polyprod,(cyc(j) for j in (1,2,3,4,6)),(0,0,1))
defects=set()
for i,j,k in product(range(7),repeat=3):
    H=powm(T,i)
    E=powm(T,j)
    v=mm(powm(T,k),((1,0),(1,0)))
    D=mm(mm(E,evalp(p,H)),v)
    defects.add((D[0][0],D[1][0]))
basis=independent(defects)
assert len(basis)==1 and basis[0][0]==0 and basis[0][1]!=0
print("finite-observer defect span:",343,len(defects),len(basis))
