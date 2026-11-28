#!/usr/bin/env python3
"""Exact small feasible-message table tests, not a general Clifford optimizer."""
from fractions import Fraction as F
from itertools import product
from random import Random
if not __debug__:
    raise RuntimeError("Run without -O")
R=Random(38013)

def proj(t,w):
    u=(1-t*t)/(1+t*t);v=2*t/(1+t*t)
    assert u*u+v*v==1
    return ((w*u*u,w*u*v),(w*u*v,w*v*v))

def f2(A,B):
    return sum((x-y)**2 for r,s in zip(A,B) for x,y in zip(r,s))
def key(A,tau):
    return tuple((x/tau).__floor__() for row in A for x in row)

def compress(A,B,bag,U):
    # Sparse isometry columns in (left,right,bag) coordinates.
    def ent(v,w):
        ans=F(0)
        for (i,j,k),a in v:
            for (x,y,z),b in w:
                if k==z:
                    ans+=a*b*A[i][x]*B[j][y]*bag[k]
        return ans
    return tuple(tuple(ent(a,b) for b in U) for a in U)

def iso():
    pts=list(product(range(2),repeat=3));R.shuffle(pts)
    a,b=F(3,5),F(4,5)
    return (((pts[0],a),(pts[1],b)),((pts[2],b),(pts[3],-a)))

def lipschitz(A,B,X,Y,C,bag,U):
    # Frobenius is also bounded by the bag's Frobenius norm times the other operand's
    # Frobenius norm; all positive feasible children have trace <= 1/2.
    z=f2(compress(A,B,bag,U),compress(X,Y,bag,U))
    a,b=f2(A,X),f2(B,Y)
    if z>C*C*(a+b):
        assert (z-C*C*(a+b))**2<=4*C**4*a*b

def value(A,B):
    return sum(x*y for r,s in zip(A,B) for x,y in zip(r,s))/2

checked=hits=losses=local=0
for _ in range(20):
    count=R.randint(2,5)
    tau=F(1,R.choice((24,48,96,116)))
    leaf=[[proj(F(R.randrange(-10,10),13),F(R.randint(2,4),10)) for _ in range(4)]
          for j in range(count)]
    B=proj(F(R.randrange(-10,10),13),F(3,2))
    def tree(l,r):
        global hits,local
        if r-l==1:
            arr=[(A,(k,)) for k,A in enumerate(leaf[l])]
            bag,U=None,None
            C=F(3,4);E=2*tau
        else:
            mid=(l+r)//2
            A0,A1,e0=tree(l,mid);B0,B1,e1=tree(mid,r)
            bag=(F(1),F(R.randint(4,6),4));U=iso()
            C=sum(bag)/2
            arr=[(compress(A,B,bag,U),a+b) for A,a in A0 for B,b in B0]
            retained=[(compress(A,B,bag,U),a+b) for A,a in A1 for B,b in B1]
            E=C*(e0+e1)+2*tau
            for j in range(4):
                A,B=R.choice(A0)[0],R.choice(B0)[0]
                X,Y=R.choice(A1)[0],R.choice(B1)[0]
                lipschitz(A,B,X,Y,C,bag,U)
                local+=1
        d={}
        for A,a in arr if r-l==1 else retained:
            assert A[0][0]+A[1][1]<=F(1,2)
            z=key(A,tau)
            if z in d:
                assert f2(A,d[z][0])<=4*tau*tau
                hits+=1
            d.setdefault(z,(A,a))
        keep=list(d.values())
        for A,a in arr:
            assert any(f2(A,X)<=E*E for X,_ in keep)
        return arr,keep,E
    first,retained,E=tree(0,count)
    y,a=max((value(x,B),a) for x,a in first)
    q,a0=max((value(x,B),a) for x,a in retained)
    assert any(a0==b and value(A,B)==q for A,b in first)
    assert 0<=y-q<=E
    losses+=y>q
    checked+=len(first)
assert hits and losses
# Exact dyadic complex test: trace(M B^T)=0 but trace(M B)=1.
a=F(1,2)
M=(((a,0),(0,-a)),((0,a),(a,0)))
def remul(x,y):return x[0]*y[0]-x[1]*y[1]
assert sum(remul(M[i][j],M[i][j]) for i,j in product(range(2),repeat=2))==0
assert sum(remul(M[i][j],M[j][i]) for i,j in product(range(2),repeat=2))==1
print("PASS",checked,"exact full candidates;",hits,"merged cells;",local,
      "bilinear bounds;",losses,"nontrivial optimization losses; transpose")
