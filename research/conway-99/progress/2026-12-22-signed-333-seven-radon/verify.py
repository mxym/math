#!/usr/bin/env python3
"""Five exact rows excluding an isolated seven-unit signed 333 imbalance. Standard library."""
from itertools import product
from collections import Counter
from math import factorial
p=7; d=(1,0,0,0,0,0)
def dot(x,y):return 5*sum(a*b for a,b in zip(x,y))%7
def key(x):return (min(x[0],(-x[0])%7),*sorted(min(a,(-a)%7) for a in x[1:]))
def sign(x):return (x[0] in (1,2,3))-(x[0] in (4,5,6))
def add(x,y,z,i,j):return tuple((a+i*b+j*c)%7 for a,b,c in zip(x,y,z))
def first(x):return next((a for a in x if a),0)
# At the five displayed rows the 24-column restricted system has 0 = 1 over F7.
W=(0,0,0,1,2,3)
cert=[
 (4,(0,1,1,0,2,1),(6,0,1,0,1,4)),
 (3,(1,1,3,0,1,4),(0,4,0,0,1,4)),
 (3,(1,2,2,0,2,1),(0,2,3,0,3,5)),
 (3,(1,1,3,0,1,4),(0,1,2,0,0,0)),
 (3,(0,0,1,0,3,5),(5,1,0,0,0,0))]
assert 2**5*factorial(5)==3840 and 3840%7!=0
assert dot(d,d)==5 and dot(W,W)==0
Q2=lambda v,w:sum(a*b for a,b in zip(v,w))%7
s3=[(1,2),(1,5),(2,1),(2,6)]
s7=[(0,2),(2,0),(3,3),(3,4)]
F={2:-1,5:1,3:-25,4:25}
M333=[[25,-25,-1,1],[-1,-1,25,25],[-1,25,-1,-25],[25,-1,-25,-1]]
assert all(F[Q2(x,y)]==M333[i][j] for i,x in enumerate(s7) for j,y in enumerate(s3))
# n=4 norm class, independent unknowns after the averaging; orientation zero orbit has forced zero.
V=list(product(range(7),repeat=6));X=[x for x in V if dot(x,x)==4]
keys={key(x)for x in X if sign(x)}
assert len(X)==16856 and len(keys)==24
# In the 5-dimensional d-perp, 400 singular points and 400 maximal planes.
cone=[x for x in V if x[0]==0 and first(x)==1 and dot(x,x)==0]
assert len(cone)==400
npairs=sum(dot(x,y)==0 for j,x in enumerate(cone)for y in cone[:j])
assert npairs==400*28
total=Counter();rhs=0;bs=[]
for m,U,y in cert:
 assert dot(U,U)==dot(U,W)==dot(y,U)==dot(y,W)==0 and dot(y,y)==4
 H={add((0,)*6,U,W,i,j)for i,j in product(range(7),repeat=2)}
 assert len(H)==49
 c=Counter()
 for h in H:
  x=tuple((a+b)%7 for a,b in zip(y,h))
  assert dot(x,x)==4
  if sign(x):c[key(x)]+=sign(x)
 b=0 if dot(d,U)or dot(d,W) else F[dot(y,d)]
 for k,v in c.items():total[k]+=m*v
 bs.append(b);rhs+=m*b
assert all(total[k]%7==0 for k in keys)
assert rhs%7==1
print('PASS: 333 block in all sixteen quotient positions; 400 eligible planes, 8428 signed pairs and 24 orbit unknowns.')
print('PASS: five marked physical H-sector rows; weighted left side is zero modulo 7, right side',bs,'gives',rhs%7,'.')
