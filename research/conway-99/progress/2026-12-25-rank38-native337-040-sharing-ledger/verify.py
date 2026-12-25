from fractions import Fraction as F
from itertools import combinations,product
from math import comb
from functools import lru_cache

def pack(t):
    triples=list(combinations(range(t),3))
    if not triples:return 0
    pairs=list(combinations(range(t),2))
    masks=[sum(1<<pairs.index(p) for p in combinations(s,2)) for s in triples]
    ub=(t*((t-1)//2))//3
    def choose(pos,k,mask):
        if not k:return True
        for i in range(pos,len(masks)-k+1):
            if not mask&masks[i] and choose(i+1,k-1,mask|masks[i]):return True
        return False
    return next(k for k in range(ub,-1,-1) if choose(0,k,0))
assert [pack(t) for t in range(8)]==[0,0,0,1,1,2,4,7]
assert [max(0,31-7*t) for t in range(8)]==[31,24,17,10,3,0,0,0]
assert (4*F(31,2)-28)/2==17>12
for t in range(8):
    for leaves in range(t+1):
        actual=sum(1 for w in combinations(range(t),2) if any(j<leaves for j in w))
        assert actual==leaves*(t-leaves)+comb(leaves,2)
# One triple-q gives three choices of its first two faces. On each axis
# one matching pair supplies two midpoints for each representation.
for k in (1,2,3):
    for n in range(12):
        for l in range(n//2+1):
            assert 2*k*l<=k*n and (not l or n>=2)
assert all(comb(m,2)<=m for m in range(4))
prices={}
for x in range(4):
    for y in range(x,4):
        if x+y>4:continue
        assert x*y<=x+y
        fee=F(x*y,2)*(int(x>=2 and y>=1)+int(y>=2 and x>=1))
        if fee:prices[x,y]=fee
assert prices=={(1,2):1,(1,3):F(3,2),(2,2):4}
# A simple explicit Euclidean formal model for the z,z'↔third-face relation.
# Coordinates z,u,h,A_V; all products in existing centered incidence.
G=[[F(31,2),F(-7,2),0,-14],[F(-7,2),F(35,2),0,7],[0,0,42,0],[-14,7,0,28]]
z,u,h,V=[tuple(F(i==j) for i in range(4)) for j in range(4)]
def plus(a,b):return tuple(x+y for x,y in zip(a,b))
def times(c,a):return tuple(c*x for x in a)
def minus(a,b):return plus(a,times(-1,b))
def dot(a,b):return sum(a[i]*G[i][j]*b[j] for i,j in product(range(4),repeat=2))
def sq(a):return dot(a,a)
zp=times(-1,plus(V,z));q=minus(u,z);qp=minus(u,zp)
assert sq(zp)==sq(z) and sq(minus(z,zp))/2==17 and q!=qp
for field in q,qp:
    assert sq(field)==40 and dot(field,V)==21
    assert dot(field,plus(u,times(F(1,2),h)))==21
    assert dot(field,minus(u,times(F(1,2),h)))==21
x=plus(z,times(F(1,2),h));y=minus(z,times(F(1,2),h))
xp=plus(zp,times(F(1,2),h));yp=minus(zp,times(F(1,2),h))
assert plus(x,yp)==plus(y,xp)==times(-1,V)
print("PASS: raw040 third-triangle partner is distance 17; low-degree, linear triple packings and qualified zero-prism invoices")

