#!/usr/bin/env python3
"""Independent exact recognition and arithmetic/torsion examples."""
from fractions import Fraction as Q
from collections import defaultdict
from itertools import product,combinations
from math import isqrt, lcm
from random import Random

def trim(P): return {x:a for x,a in P.items() if a}
def add(F,G,s=1):
    return trim({k:F.get(k,0)+s*G.get(k,0) for k in set(F)|set(G)})
def mul(F,G):
    out=defaultdict(Q)
    for x,a in F.items():
        for y,b in G.items(): out[tuple(i+j for i,j in zip(x,y))]+=a*b
    return trim(out)
def minus(x,y): return tuple(i-j for i,j in zip(x,y))
def bar(x): return tuple(-i for i in x)
def pull(P): return {bar(x):a for x,a in P.items()}

# Pairs a,b representing a+b sqrt(c), including a symmetric input c=0.
def qm(a,b,c): return a[0]*b[0]+c*a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def qa(a,b): return a[0]+b[0],a[1]+b[1]
def qd(a,b,c):
    d=b[0]*b[0]-c*b[1]*b[1]
    assert d
    return qm(a,(b[0]/d,-b[1]/d),c)
def positive(z,c):
    a,b=z
    if not a: return b>0 and c>0
    if not b or a*b>0: return a>0
    return (a>0) == (a*a>c*b*b)
def nz(z): return z!=(0,0)
def triples(P,c):
    out=defaultdict(lambda:(Q(0),Q(0)))
    for x,y,z in product(P,repeat=3):
        u=minus(y,x)+minus(z,x)
        out[u]=qa(out[u],qm(qm(P[x],P[y],c),P[z],c))
    return {u:z for u,z in out.items() if nz(z)}
def symtable(B):
    out={}
    for x in set(B)|set(pull(B)):
        a,b=qa(B.get(x,(0,0)),B.get(bar(x),(0,0)))
        assert not b
        if a: out[x]=a/2
    return out
def normalized(P):
    m=min(P)
    return {minus(x,m):w for x,w in P.items()}
def allowed(U,V):
    return normalized(U)==V or normalized(pull(U))==V
def nr(x):
    p,q=isqrt(x.numerator),isqrt(x.denominator)
    return Q(p,q) if p*p==x.numerator and q*q==x.denominator else None

def decode(S):
    if not S or any(a<=0 for a in S.values()) or sum(S.values())!=1 or pull(S)!=S: return None
    d=len(next(iter(S)))//2; z=(0,)*d
    H=defaultdict(Q)
    for x,s in S.items(): H[x[:d]]+=s
    T=add(mul(S,S),mul(mul({x+z:a for x,a in H.items()},
                          {z+x:a for x,a in H.items()}),
                      {x+x:a for x,a in H.items()}),-1)
    if T:
        e=max(T); c=T[e]
        if c<=0 or any(x%2 for x in e): return None
        h=tuple(x//2 for x in e); last=h
        R={x:a/c for x,a in T.items()}; F={h:Q(1)}
        den=lcm(*(v.denominator for v in R.values()))
        cap=max(1,sum(map(abs,R.values())))
        while True:
            E=add(R,mul(F,F),-1)
            if not E: break
            lead=max(E); x=minus(lead,h); v=E[lead]/2
            if x>=last or len(F)>=2*len(H)**3 or v.denominator>den or abs(v)>cap: return None
            F[x]=v; last=x
        if pull(F)!={x:-a for x,a in F.items()}: return None
        v=nr(c)
        if v is not None:
            B={x:(a,Q(0)) for x,a in add(S,{x:v*a for x,a in F.items()}).items()}
            c=Q(0)
        else:
            B={x:(S.get(x,Q(0)),F.get(x,Q(0))) for x in set(S)|set(F)}
    else:
        c=Q(0); B={x:(a,Q(0)) for x,a in S.items()}
    if not B or not all(positive(x,c) for x in B.values()): return None
    g=max(x[:d] for x in B)
    W={x[d:]:a for x,a in B.items() if x[:d]==g}
    Z=tuple(map(sum,zip(*W.values())))
    P={x:qd(a,Z,c) if c else (a[0]/Z[0],Q(0)) for x,a in W.items()}
    if triples(P,c)!=B: return None
    if symtable(B)!=S: return None
    return P,c

rng=Random(7296); ordinary=bad=quadratic=big=0
for d in (1,2,3):
    for k in (1,2,3,4):
        for i in range(12):
            pts=set()
            while len(pts)<k:
                x=tuple(rng.randrange(-6,7) for _ in range(d))
                v=(1<<240) if i%3==0 else 1
                pts.add(tuple(v*t+((j+1)*t*t if v!=1 else 0) for j,t in enumerate(x)))
            seq=[rng.randrange(1,32) for _ in pts]
            P={x:(Q(a,sum(seq)),Q(0)) for x,a in zip(sorted(pts),seq)}
            S=symtable(triples(P,0))
            ans=decode(S)
            assert ans is not None and ans[1]==0 and allowed(P,ans[0])
            ordinary+=1; big+=i%3==0
            x=(0,)*d+(1,)*(d-1)+((1<<260)+12*k+i,)
            g={x:Q(1,2),bar(x):Q(1,2)}
            assert decode(g) is None
            bad+=1

# Equivalent radicals need only their positive scale; optionally the sign is reflected.
for c in (2,3,5,7,13,41):
    for j in range(1,8):
        P={(0,):(Q(1,4),Q(j,1000)), (7,):(Q(1,2),Q(0)), (14,):(Q(1,4),-Q(j,1000))}
        S=symtable(triples(P,Q(c)))
        W,g=decode(S)
        scale=nr(g/Q(c))
        assert g>0 and scale
        assert allowed(P,{x:(a,scale*b) for x,(a,b) in W.items()})
        conjugate={x:(a,-b) for x,(a,b) in W.items()}
        assert conjugate==normalized(pull(W))
        quadratic+=1

def cyclic(w):
    ans=defaultdict(int)
    for a,b,c in product(range(4),repeat=3): ans[((b-a)%4,(c-a)%4)]+=w[a]*w[b]*w[c]
    return ans
p=(15,10,5,10); q=(13,14,7,6)
assert cyclic(p)==cyclic(q)
gap=min(sum(abs(p[r]-q[(s*r+b)%4]) for r in range(4))
        for s in (-1,1) for b in range(4))
assert Q(gap,80)==Q(1,10)
def lifted(w,M,x,y):
    lo=max(0,-x,-y); hi=min(4*M-1,4*M-1-x,4*M-1-y)
    if lo>hi: return 0
    return sum(((hi-r)//4 - (lo-1-r)//4)*w[r]*w[(r+x)%4]*w[(r+y)%4] for r in range(4))
checks=0
for M in (1,2,3,4,7,12,20):
    grid=range(1-4*M,4*M)
    diff=sum(abs(lifted(p,M,x,y)-lifted(q,M,x,y)) for x,y in product(grid,repeat=2))
    assert Q(diff,2*(40*M)**3)<=Q(4,M)
    checks+=len(grid)**2
A=[Q(1,2),Q(5,12),Q(1,12)]; B=[Q(1,6),Q(7,12),Q(1,4)]
def pair(w,d): return sum(w[j+d]*w[j] for j in range(3-d))
assert all(pair(A,j)==pair(B,j) for j in range(3)) and A not in (B,B[::-1])
print("exact reconstruction / wide exponent cases / malformed tables / quadratic conjugate roots:",ordinary,big,bad,quadratic)
print("cyclic lift residue pair cells / persistent dihedral lower bound:",checks,Q(gap,80))
print("three-site pair ambiguity: exact")
# A positive probability table can pass the square-root stage but fail positivity
# of both oriented lifts: it comes from a signed mass-one Laurent polynomial.
w=Q(-1,100000)
P={(i,):(w if i==1 else (1-w)/4,Q(0)) for i in range(5)}
B=triples(P,0); S=symtable(B)
assert min(S.values())>0 and sum(S.values())==1 and min(a for a,b in B.values())<0
H=defaultdict(Q)
for (x,y),s in S.items(): H[x]+=s
T=add(mul(S,S),mul(mul({(x,0):a for x,a in H.items()},
                      {(0,x):a for x,a in H.items()}),
                  {(x,x):a for x,a in H.items()}),-1)
D={x:(B.get(x,(0,0))[0]-B.get(bar(x),(0,0))[0])/2 for x in B}
assert T==mul(trim(D),trim(D)) and decode(S) is None
print("positive non-law with exact rational odd square / input cells: rejected",len(S))
