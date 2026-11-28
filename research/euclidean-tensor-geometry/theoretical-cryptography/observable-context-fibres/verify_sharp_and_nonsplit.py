#!/usr/bin/env python3
"""Exact sharp quotient and live complex-product fixtures (no root isolation)."""
from itertools import product
from fractions import Fraction as Q

def unit_matrix(n):return tuple(tuple(int(i==j) for j in range(n)) for i in range(n))
def matmul(A,B):
    n=len(A)
    return tuple(tuple(sum(A[i][t]*B[t][j] for t in range(n))
                       for j in range(n)) for i in range(n))
def sharp(a,r):
    results=set(); signatures=set()
    for xs in product(range(1,r+1),repeat=a):
        X=tuple(tuple(xs[i] if i==j else 0 for j in range(a)) for i in range(a))
        obs=[]
        for k in range(a):
            L=tuple(tuple(int(i==0 and j==k) for j in range(a)) for i in range(a))
            R=tuple(zip(*L))
            out=matmul(matmul(L,X),R)
            assert out[0][0]==xs[k] and sum(map(sum,out))==xs[k]
            results.add(out); obs.append(out)
        signatures.add(tuple(obs))
    assert len(results)==r and len(signatures)==r**a
    return len(signatures)
classes=sum(sharp(a,r) for a in range(1,5) for r in range(2,6))

# Exact Q(sqrt(-1),sqrt(2),sqrt(3),sqrt(5),sqrt(7),sqrt(11)).
# Each radical product is keyed by the six-bit squarefree support.
primes=(-1,2,3,5,7,11)
def cross(mask):
    c=1
    for i,p in enumerate(primes):
        if mask>>i&1:c*=p
    return c
class A:
    def __init__(self,x):
        self.c=x if isinstance(x,dict) else ({0:Q(x)} if x else {})
    def __add__(x,y):
        if not isinstance(y,A):y=A(y)
        a=dict(x.c)
        for i,j in y.c.items():a[i]=a.get(i,0)+j
        return A({i:j for i,j in a.items() if j})
    __radd__=__add__
    def __neg__(x):return A({i:-j for i,j in x.c.items()})
    def __mul__(x,y):
        if not isinstance(y,A):y=A(y)
        a={}
        for i,j in x.c.items():
            for k,l in y.c.items():
                m=i^k
                a[m]=a.get(m,0)+j*l*cross(i&k)
        return A({i:j for i,j in a.items() if j})
    __rmul__=__mul__
    def __eq__(x,y):return x.c==(y.c if isinstance(y,A) else A(y).c)
    def gal(x,sign):
        return A({i:c*(-1)**((i&sign).bit_count()) for i,c in x.c.items()})
def mid(x):return ((1,x),(0,1))
def flip(x):return ((1,0),(x,1))
def key(X):
    return tuple(tuple(sorted((v.c if isinstance(v,A) else A(v).c).items())) for row in X for v in row)
def conj(X,g):
    return tuple(tuple((v if isinstance(v,A) else A(v)).gal(g) for v in row) for row in X)
I=unit_matrix(2); one=A({1:Q(1)}); checked=0
for signs in product((-1,1),repeat=6):
    X=I
    for j,d in enumerate(primes[1:],start=1):
        t=A({1<<j:Q(signs[j])})
        Y=matmul(matmul(mid(t),flip(1)),matmul(flip(-1),mid(-t)))
        assert Y==I
        assert matmul(matmul(mid(t),flip(1)),mid(-t))!=flip(1)
        assert len({key(conj(mid(t),g)) for g in range(64)})==2
        X=matmul(X,Y); checked+=1
    Q0=mid(2); P=flip(-3)
    val=flip(signs[0]*one)
    obs=matmul(matmul(mid(4),X),matmul(matmul(P,val),Q0))
    expected=matmul(matmul(mid(4),P),matmul(val,Q0))
    assert obs==expected
    assert len({key(conj(obs,g)) for g in range(64)})==2
    # Substitution x->P x Q in a single completion is injective.
    pinv=flip(3);qinv=mid(-2)
    assert matmul(matmul(pinv,matmul(matmul(P,val),Q0)),qinv)==val

# Dead state has many distinct partial products, and is not part of the
# live-support promise. Force selector b=0 in the outside/root bag.
for n in range(1,12):
    dead={0};good={0}
    for j in range(n):dead|={x+2**j for x in dead}
    assert len(dead)==2**n and len(good)==1
print(f"PASS: {classes} sharp context classes, {checked} exact nonsplit cancellation blocks, 11 dead-state panels")
