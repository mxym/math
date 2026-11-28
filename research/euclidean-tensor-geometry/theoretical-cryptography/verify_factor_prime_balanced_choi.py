#!/usr/bin/env python3
"""Exact qutrit cyclotomic checks for the balanced Choi extension."""
from fractions import Fraction as F
from itertools import product
from random import Random
if not __debug__:
    raise RuntimeError("Run without -O")

class C:
    __slots__=("a","b")
    def __init__(self,a=0,b=0):
        self.a,self.b=F(a),F(b)
    def __add__(self,x):
        y=x if isinstance(x,C) else C(x)
        return C(self.a+y.a,self.b+y.b)
    __radd__=__add__
    def __neg__(self):
        return C(-self.a,-self.b)
    def __sub__(self,x):
        return self+(-(x if isinstance(x,C) else C(x)))
    def __rsub__(self,x):
        return (-self)+x
    def __mul__(self,x):
        y=x if isinstance(x,C) else C(x)
        ac=self.a*y.a
        bd=self.b*y.b
        return C(ac-bd,self.a*y.b+self.b*y.a-bd)
    __rmul__=__mul__
    def __truediv__(self,x):
        return C(self.a/x,self.b/x)
    def star(self):
        return C(self.a-self.b,-self.b)
    def __eq__(self,x):
        y=x if isinstance(x,C) else C(x)
        return self.a==y.a and self.b==y.b
    def __bool__(self):
        return bool(self.a or self.b)
    def sym(self):
        assert not self.b
        return self.a
    def __repr__(self):
        return f"C({self.a},{self.b})"

idroot=[C(1),C(0,1),C(-1,-1)]
def omega(k):
    return idroot[k%3]
def eye(n):
    return [[C(i==j) for j in range(n)] for i in range(n)]
def add(A,B,a=1,b=1):
    return [[a*x+b*y for x,y in zip(u,v)] for u,v in zip(A,B)]
def star(A):
    return [[c.star() for c in w] for w in zip(*A)]
def trace(A):
    return sum(A[i][i] for i in range(len(A)))
def mul(A,B):
    return [[sum(r*b for r,b in zip(u,v)) for v in zip(*B)] for u in A]
def app(A,v):
    return [sum(a*b for a,b in zip(row,v)) for row in A]
def dot(a,b):
    return sum(u.star()*v for u,v in zip(a,b))
def norm(a):
    return dot(a,a).sym()
def ten(A,B):
    return [[a*b for a in v for b in w] for v in A for w in B]
def tv(a,b):
    return [u*v for u in a for v in b]
def outer(v):
    return [[u*w.star() for w in v] for u in v]

def W(a,b):
    # omega^(ab/2) X^a Z^b; inverse of two in F3 equals two.
    A=[[C() for _ in range(3)] for _ in range(3)]
    for x in range(3):
        A[(x+a)%3][x]=omega(2*a*b+b*x)
    return A

def eigen(a,b):
    if not a:
        return [(omega(b*j),v) for j,v in enumerate(eye(3))]
    ans=[]
    for k in range(3):
        vals=[C(),C(),C()]
        vals[0]=C(1)
        for j in range(2):
            x=j*a%3
            vals[(x+a)%3]=vals[x]*omega(2*a*b+b*x-k)
        ans.append((omega(k),vals))
    for l,v in ans:
        assert app(W(a,b),v)==[l*u for u in v]
    for i,(_,v) in enumerate(ans):
        for j,(_,w) in enumerate(ans):
            assert dot(w,v)==(3 if i==j else 0)
    return ans

cat=[C(0),C(1),C(-1)]
pure=[[z/2 for z in row] for row in outer(cat)]
rho=add(pure,eye(3),F(1,2),F(1,6))
assert trace(rho)==1
f={}
wd={x:W(*x) for x in product(range(3),repeat=2)}
for x,J in wd.items():
    v=trace(mul(pure,J))
    mag=(v.star()*v).sym()
    assert mag==(1 if x==(0,0) else F(1,4))
    v=trace(mul(rho,J))
    f[x]=(v.star()*v).sym()
    enum=eigen(*x)
    costs=[(dot(a,app(rho,a))/norm(a)).sym() for _,a in enum]
    assert all(c>=0 for c in costs) and sum(costs)==1
    assert sum(l*c for (l,_),c in zip(enum,costs))==v

# V|i>=|i,i>, qutrit repetition isometry via a SUM and one stabilizer ancilla.
# The Choi state is GHZ and has entropy one at every proper nonempty subset.
for A in (0,1,2,3):
    # Explicit pullback of both output Weyl labels through the SUM.
    groups={}
    for a0,b0,a1,b1 in product(range(3),repeat=4):
        if not (A&1) and (a0 or b0):
            continue
        if not (A&2) and (a1 or b1):
            continue
        if (a1-a0)%3:
            continue
        h=(a0,(b0+b1)%3)
        groups[h]=groups.get(h,0)+1
    k=groups[(0,0)]
    assert all(v==k for v in groups.values())
    local=sum(groups[u]*f[u] for u in groups)/3**A.bit_count()
    if A==0:
        assert local==1
    elif A in (1,2):
        assert local==sum(rho[i][i].sym()**2 for i in range(3))
    else:
        assert local==trace(mul(rho,rho)).sym()
    for T in (0,1):
        supported=sum(k for x in groups if T or x==(0,0))
        kk=0
        while 3**kk<supported:
            kk+=1
        assert 3**kk==supported
        E=A.bit_count()+T-kk
        assert E==(0 if A+T==0 or (A,T)==(3,1) else 1)
    beta=F(1,4)
    # e_A=1 for one output of the repetition code, zero for empty/full.
    eA=int(A in (1,2))
    assert local<=((1+2*beta)**2/F(3))**eA

alpha=[C(1),C(2,1),C(-1)]
tau=[[v/norm(alpha) for v in row] for row in outer(alpha)]
mixed_effect=add(tau,eye(3),F(1,2),F(1,6))
# Root input reference set is empty, D=3; scaled residual kernel is diagonal.
K=[[3*rho[i][i] if i==j else C() for j in range(3)] for i in range(3)]
assert sum(mixed_effect[i][j]*K[i][j] for i in range(3) for j in range(3))/3==sum(
    mixed_effect[i][i]*rho[i][i] for i in range(3))

rng=Random(19928)
testK=[K]
for _ in range(2):
    vectors=[[C(rng.randrange(-3,4),rng.randrange(-2,3)) for j in range(9)] for _ in range(2)]
    testK.append(add(outer(vectors[0]),outer(vectors[1])))
tomocount=0
for B in testK:
    n=len(B)
    out=[[C() for _ in range(n)] for _ in range(n)]
    for x,y in (product(wd,wd) if n==9 else ((x,None) for x in wd)):
        J=ten(wd[x],wd[y]) if y is not None else wd[x]
        E=[(a*b,tv(v,w)) for a,v in eigen(*x) for b,w in eigen(*y)] if y is not None else eigen(*x)
        Tr=sum(l.star()*dot(v,app(B,v))/norm(v) for l,v in E)
        assert Tr==trace(mul(star(J),B))
        out=add(out,J,1,Tr/n)
        tomocount+=1
    assert out==B

print("PASS 9 Hesse/polygon Weyl values; 8 mixed-isometry entropy cuts; direct scaled partial query;",
      tomocount,"exact logical Weyl tomography terms")
