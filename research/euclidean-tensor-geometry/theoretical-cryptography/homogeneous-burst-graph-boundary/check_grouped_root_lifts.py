# Dense grouped interpolation and implicit branches over rational/quadratic fields.
from fractions import Fraction as F
from itertools import product
from math import comb
import random

class A:
    def __init__(self,a=0,b=0):
        if isinstance(a,A):
            self.a,self.b=a.a,a.b
        else:
            self.a,self.b=F(a),F(b)
    def __add__(self,v):
        v=A(v)
        return A(self.a+v.a,self.b+v.b)
    __radd__=__add__
    def __neg__(self):
        return A(-self.a,-self.b)
    def __sub__(self,v):
        return self+-A(v)
    def __rsub__(self,v):
        return A(v)+-self
    def __mul__(self,v):
        v=A(v)
        return A(self.a*v.a+2*self.b*v.b,self.a*v.b+self.b*v.a)
    __rmul__=__mul__
    def __truediv__(self,v):
        v=A(v)
        d=v.a*v.a-2*v.b*v.b
        assert d
        return self*A(v.a/d,-v.b/d)
    def __eq__(self,v):
        v=A(v)
        return self.a==v.a and self.b==v.b
    def __bool__(self):
        return bool(self.a or self.b)

def trim(L):
    L=list(L)
    while L and not L[-1]:
        L.pop()
    return L
def add(U,V):
    W=[0]*max(len(U),len(V))
    for i,x in enumerate(U):
        W[i]+=x
    for i,x in enumerate(V):
        W[i]+=x
    return trim(W)
def mul(U,V,bound=None):
    if not U or not V:
        return []
    n=len(U)+len(V)-1
    if bound is not None:
        n=min(n,bound)
    W=[0]*n
    for i,x in enumerate(U[:n]):
        for j,y in enumerate(V[:n-i]):
            W[i+j]+=x*y
    return trim(W)
def ev(U,x):
    y=0
    for a in reversed(U):
        y=y*x+a
    return y
def coefprod(vals):
    Q=[A(1)]
    for v in vals:
        Q=mul(Q,[-v,A(1)])
    return Q
def fit(values):
    Q=[]
    N=[A(1)]
    for t,y in enumerate(values,1):
        delta=(y-ev(Q,t))/ev(N,t)
        Q=add(Q,[x*delta for x in N])
        N=mul(N,[A(-t),A(1)])
    return Q

def branched(B,v,t,D):
    # B as a list indexed by the Y degree, with T polynomials.
    R=[]
    for u in B:
        R.append([sum(c*comb(j,i)*t**(j-i) for j,c in enumerate(u) if j>=i)
                  for i in range(len(u))])
    b=A(sum(j*ev(u,t)*ev([0]* (j-1)+[1],v) for j,u in enumerate(B) if j))
    assert b
    H=[v]
    def residual(P,limit=None):
        z=[]
        s=[A(1)]
        for f in P:
            z=add(z,mul(f,s,limit))
            s=mul(s,H,limit)
        return z
    for i in range(1,D+1):
        K=residual(R,i+1)
        H.append(-A(K[i] if i<len(K) else 0)/b)
    h=trim([sum(c*comb(j,i)*(-t)**(j-i) for j,c in enumerate(H) if j>=i)
            for i in range(len(H))])
    H=h
    return h,not residual(B)
def interp(h,D):
    data=[coefprod([ev(z,t) for z in h]) for t in range(1,len(h)*D+2)]
    P=[fit([z[k] for z in data]) for k in range(len(h)+1)]
    for c in P:
        assert all(not A(x).b for x in c)
    return P

rng=random.Random(98657)
panels=fold=lift=roots=norms=0
for chart in range(42):
    D=4
    # Include coinciding sample values despite distinct polynomials.
    h=[[0,A(2),0,0,A(1)],
       [0,A(1),0,0,A(2)]]
    for a in (-1,1):
        h.append([0,A(3,a),0,0,A(3,-a)])
    if chart%2:
        h.extend(h[2:])
    rng.randint(3,3); rng.randint(3,3)  # Keep the fixed fixture stream.
    if chart%3:
        h.append([0,A(rng.randrange(4,9)),0,0,A(rng.randrange(4,9))])
    unique=[]
    for s in h:
        if s not in unique:
            unique.append(s)
    B=interp(h,D)
    C=interp(unique,D)
    fold+=len(h)-len(unique)
    t=next(t for t in range(1,12) if all(ev(u,t)!=ev(v,t)
               for i,u in enumerate(unique) for v in unique[i+1:]))
    for v in unique:
        q,ok=branched(C,ev(v,t),t,D)
        assert ok and q==v
        lift+=1
    for t in (2,3,11):
        assert [ev(u,t) for u in B]==coefprod([ev(v,t) for v in h])
        assert [ev(u,t) for u in C]==coefprod([ev(v,t) for v in unique])
        roots+=len(h)
    # The conjugate pair's norm is a rational polynomial without a root-field union.
    H=mul(add([A(1)],h[2]),add([A(1)],h[3]))
    assert all(not A(c).b for c in H)
    assert H==add(mul([1,A(3),0,0,A(3)],[1,A(3),0,0,A(3)]),
                  [0,0,-2,0,0,4,0,0,-2])
    norms+=1
    panels+=1
# Positive simple roots at the specialization need not lift to polynomial branches.
P=[[A(24),A(-1)],[A(-10)],[A(1)]]
for v in (A(3),A(7)):
    h,ok=branched(P,v,3,6)
    assert not ok
# A false candidate matches even the two-variable tagged polynomial but has extra support.
obs={(0,0,0),(1,0,0),(0,0,1),(0,2,0)}
can={(0,0,0),(1,0,0),(0,0,1),(1,0,1)}
tag=lambda x:(sum(x),sum((i+1)*z for i,z in enumerate(x)))
assert set(map(tag,obs))==set(map(tag,can)) and not can<=obs
print("grouped panels / repeated branches / exact lifts / sample roots / norms:",panels,fold,lift,roots,norms)
print("false polynomial branches / tagged support aliases:",2,1)
print("PASS grouped interpolation, algebraic lifting, and support guard")
