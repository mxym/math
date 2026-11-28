#!/usr/bin/env python3
"""Finite exact algebra for finite-mode Gaussian-ended matrix products."""
from fractions import Fraction as F
from itertools import product
from math import comb

def mat(a,b,c,d): return (F(a),F(b),F(c),F(d))
I = mat(1,0,0,1)
O = mat(0,0,0,0)
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def neg(a): return tuple(-x for x in a)
def sub(a,b): return add(a,neg(b))
def scale(x,a): return tuple(x*y for y in a)
def mul(a,b):
    return (a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],
            a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3])
def trans(a): return a[0],a[2],a[1],a[3]
def det(a): return a[0]*a[3]-a[1]*a[2]
def inv(a): return scale(1/det(a),(a[3],-a[1],-a[2],a[0]))
def tr(a): return a[0]+a[3]
def inner(a,b): return sum(x*y for x,y in zip(a,b))
def outer(a): return a[0]**2,a[0]*a[1],a[0]*a[1],a[1]**2
def total(xs):
    s=O
    for x in xs: s=add(s,x)
    return s

grid=[mat(F(a,10),F(b,10),F(b,10),F(c,10))
      for a,b,c in product(range(-1,2),repeat=3)]
count=0
for x,y in product(grid,repeat=2):
    sx,sy=add(I,x),add(I,y)
    precision=sub(add(inv(sx),inv(sy)),I)
    assert mul(mul(sx,precision),sy)==sub(I,mul(x,y))
    assert det(sx)*det(precision)*det(sy)==det(sub(I,mul(x,y)))
    count+=1
print('noncommuting precision/determinant identities:',count)

laws=[
    [(F(1,3),(1,0)),(F(1,3),(1,2)),(F(1,3),(-1,1))],
    [(F(1,2),(0,2)),(F(1,4),(2,0)),(F(1,4),(1,-2))],
    [(F(3,4),(1,1)),(F(1,4),(1,-1))]
]
count=0
for x,law in product(grid,laws):
    sigma=total(scale(w,outer(a)) for w,a in law)
    mz=[(w,sub(outer(a),sigma)) for w,a in law]
    e=sum(w*tr(mul(mul(mul(x,z),x),z)) for w,z in mz)
    var=sum(w*inner(x,z)**2 for w,z in mz)
    predicted=var+tr(mul(x,sigma))**2-tr(mul(mul(mul(x,sigma),x),sigma))
    assert e==predicted
    count+=1
print('heterogeneous conditional quartic cancellations:',count)

h1=mat(1,0,0,-1)
h2=mat(0,1,1,0)
assert inner(h1,h2)==0 and inner(h1,h1)==inner(h2,h2)==2
assert mul(h1,h2)!=mul(h2,h1)

# Rational independent scalar quadrature, exact for Gaussian moments through order four.
quad=[(F(1,2),0),(F(1,6),1),(F(1,6),-1),(F(1,12),2),(F(1,12),-2)]
assert [sum(w*x**k for w,x in quad) for k in range(5)]==[1,0,1,0,3]
points=[(w*v,(x,y)) for (w,x),(v,y) in product(quad,repeat=2)]
def vector_mul(a,x): return a[0]*x[0]+a[1]*x[1],a[2]*x[0]+a[3]*x[1]
B=lambda t: add(scale(2,t),scale(F(1,3)*inner(h1,t),h1))
norm=F(1,20)
count=0
for z in (I,mat(1,F(1,3),0,1),mat(1,0,F(-1,4),F(3,2)),mat(0,1,2,-1)):
    x=sub(mul(z,trans(z)),I)
    ts=[(w,sub(outer(vector_mul(z,a)),I)) for w,a in points]
    eR=[F(0),F(0)]
    eS=F(0)
    for (wa,a),(wb,b),(wc,c) in product(ts,repeat=3):
        w=wa*wb*wc
        t=total((a,b,c))
        for j,h in enumerate((h1,h2)): eR[j]+=w*inner(h,t)
        eS+=w*norm*(inner(a,B(b))+inner(a,B(c))+inner(b,B(c)))
    assert eR==[3*inner(h1,x),3*inner(h2,x)]
    assert eS==norm*comb(3,2)*inner(x,B(x))
    count+=len(ts)**3
print('score conditional-mean quadrature triples:',count)

latent1=[(F(1,2),-1),(F(1,2),1)]
latent2=[(F(3,4),0),(F(1,8),-2),(F(1,8),2)]
def moments(law,n):
    return [sum(w*x**k for w,x in law) for k in range(n+1)]
assert moments(latent1,2)==moments(latent2,2)==[1,0,1]
assert moments(latent1,4)[-1]==1 and moments(latent2,4)[-1]==4
assert [sum(w*(-1)**abs(z) for w,z in law) for law in (latent1,latent2)]==[-1,1]
for m in range(3,41):
    summaries=[]
    for law in (latent1,latent2):
        scales=[(w,1+F(z,m)) for w,z in law]
        mu=sum(w*s for w,s in scales)
        esecond=sum(w*s**2 for w,s in scales)
        summaries.append((mu,F(2,m*m)*esecond,esecond-mu**2))
    assert summaries[0]==summaries[1]==(F(1),F(2,m*m)*(1+F(1,m*m)),F(1,m*m))
print('equal scatter moments / unequal latent laws:',38)

def signature(g,k): return g*(1+k)/2,1+g*k/2
assert signature(F(1),F(0))==(F(1,2),F(1))
assert signature(F(1,2),F(1))==(F(1,2),F(5,4))
print('equal ordinary signature / unequal radial variance: PASS')
