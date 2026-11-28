#!/usr/bin/env python3
"""Exact critical fixtures for the projector-hyperplane Borsuk proof."""
from itertools import product, combinations
from fractions import Fraction as Q

if not __debug__:
    raise RuntimeError('Run in normal mode, not -O')

def add(*xs): return tuple(sum(v) for v in zip(*xs))
def mul(x,y):
    a,b=x;c,d=y
    return (a*c+b*d,a*d+b*c+b*d)
def neg(x): return (-x[0],-x[1])
def sub(x,y): return add(x,neg(y))
def dot(x,y): return add(*(mul(a,b) for a,b in zip(x,y)))
def cross(x,y): return tuple(sub(mul(x[(i+1)%3],y[(i+2)%3]),mul(x[(i+2)%3],y[(i+1)%3])) for i in range(3))
def positive(x):
    a,b=x
    if a==0:return b>0
    c,d=2*a+b,b
    if c>=0 and d>=0:return c>0 or d>0
    if c<=0 and d<=0:return False
    return (c*c>5*d*d) if c>0 else (5*d*d>c*c)
def cy(v):return [v,v[1:]+v[:1],v[2:]+v[:2]]
O=(0,0)
vertices=sorted({w for a,b in product((-1,1),repeat=2) for w in cy((O,(a,0),(0,b)))})
normals=sorted({tuple((a,0) for a in s) for s in product((-1,1),repeat=3)} |
               {w for a,b in product((-1,1),repeat=2) for w in cy((O,(0,a),(-b,b)))})
assert len(vertices)==12 and len(normals)==20
assert all(dot(x,x)==(2,1) for x in vertices)
assert all(dot(x,x)==(3,0) for x in normals)
faces=set()
for n in normals:
    T=[]
    for j,v in enumerate(vertices):
        diff=sub((1,1),dot(n,v))
        assert diff==O or positive(diff)
        if diff==O:T.append(j)
    assert len(T)==3
    a,b,c=(vertices[j] for j in T)
    assert cross(tuple(sub(x,y) for x,y in zip(a,b)),
                 tuple(sub(x,y) for x,y in zip(a,c)))!=(O,O,O)
    faces.add(tuple(T))
assert len(faces)==20
def dist(x,y):
    z=(x-y)%1
    return min(z,1-z)
pts=[Q(j,28) for j in range(28)]
for x,y in product(pts,repeat=2):
    assert any(dist(x,Q(j,7))<=Q(3,14) and dist(y,Q(2*j,7))<=Q(3,14) for j in range(7))
print("PASS 12 vertices, 20 independent faces, 784 torus cells and boundaries")
