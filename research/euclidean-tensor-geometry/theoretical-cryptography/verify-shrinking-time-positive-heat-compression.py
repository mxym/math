#!/usr/bin/env python3
"""Exact finite checks for the unequal-band heat-grid and positive correction."""
from fractions import Fraction as F
from itertools import product

def norm(v): return sum(x*x for x in v)
def dot(u,v): return sum(x*y for x,y in zip(u,v))

N=0
for a,b,j,u in product((F(1,3),F(3,5),F(7,11)),
                       (F(1,2),F(3,7),F(9,13)),
                       product(range(-2,3),repeat=2),
                       product(range(-2,3),repeat=2)):
    t=a+b
    s=a*b/t
    left=a*norm(u)+b*norm(tuple(x-y for x,y in zip(j,u)))
    right=s*norm(j)+t*norm(tuple(y-b*x/t for x,y in zip(j,u)))
    assert left==right
    N+=1
print('Gaussian alias square completions:',N)

def ball(r):
    return [x for x in product(range(-r,r+1),repeat=2) if norm(x)<=r*r]
qa,qb=F(4,5),F(2,3)
checks=aliases=0
for U,M,J in ((1,3,(3,4)),(2,5,(5,6)),(3,7,(8,9))):
    I,O=ball(U),ball(M)
    assert min(J)>2*U
    for ph in product(range(2),repeat=2):
        for k in O:
            C=F(0)
            n=0
            for u in I:
                if all((x+y)%m==0 for x,y,m in zip(k,u,J)):
                    C+=qa**norm(u)*qb**norm(k)*(-1)**(dot(u,ph)&1)
                    n+=1
            assert n<=1
            if norm(k)<=U*U:
                assert C==(qa*qb)**norm(k)*(-1)**(dot(k,ph)&1)
            elif n: aliases+=1
            checks+=1
print('unequal-band coefficient rows / nonzero high aliases:',checks,aliases)

# Closed-form threshold alpha0 in Q(sqrt(17)).
def add(a,b): return a[0]+b[0],a[1]+b[1]
def scale(c,a): return c*a[0],c*a[1]
def mul(a,b): return a[0]*b[0]+17*a[1]*b[1],a[0]*b[1]+a[1]*b[0]
alpha=(F(9,8),F(-1,8))
b=add((F(1),F(0)),scale(-1,alpha))
assert scale(4,mul(b,b))==alpha
assert add(add(mul(alpha,alpha),alpha),(-1,0))==(F(53,32),F(-13,32))
assert 53**2<13**2*17
checks=0
for m in range(2,60):
    for n in range(m//2+1,m):
        a=F(n,m)
        if 4*(1-a)**2<a: continue
        assert a*a<1-a
        assert 1/a**2>=1/(1-a)
        assert 4*(1-a)/a>=1/(1-a)
        checks+=1
for q in range(3,30):
    lam=F(q*q)
    a=1-F(1,q)
    assert (1-a)**2*lam==1
    assert 1/(q*a)==F(1,q-1)
print('split and transition inequalities:',checks)

# Exact high-mode compensation as finite row probabilities.
mass=F(1,9)
C=(F(1,1000),F(1,1200),F(1,2000))
psi=((1,0,-1,0),(0,1,0,-1),(1,-1,1,-1))
G0=[1-sum(c*g[y] for c,g in zip(C,psi))/mass for y in range(4)]
G=[[g+F(psi[i][y],2) for y,g in enumerate(G0)] for i in range(len(C))]
for f in product((-1,F(-1,3),0,F(2,3),1),repeat=3):
    w=[2*c*(1+x) for c,x in zip(C,f)]
    w0=mass-sum(w)
    assert min(w0,*w)>=0
    assert all(sum(p)==4 and min(p)>=0 for p in [G0,*G])
    for y in range(4):
        mixture=w0*G0[y]+sum(c*g[y] for c,g in zip(w,G))
        expected=mass+sum(c*x*g[y] for c,x,g in zip(C,f,psi))
        assert mixture==expected
print('positive mode-compensation rows:',5**3)
