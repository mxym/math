"""Exact bounded-quotient, extremal grade and signed-context checks."""
from fractions import Fraction as Q
from itertools import product
from math import comb
import random

def matmul(A,B):
    return tuple(tuple(sum(x*y for x,y in zip(r,c)) for c in zip(*B)) for r in A)
def columns(A):
    return tuple(zip(*A))
def basis(d,j):
    return tuple(int(i==j) for i in range(d))
def dot(A,x):
    return tuple(sum(a*b for a,b in zip(r,x)) for r in A)
def diag(A):
    return tuple(A[i][i] for i in range(len(A)))

def shift(x):
    return (x[0],) + tuple(x[j]+x[j-1] for j in range(1,len(x)))
def sharp(X):
    d=len(X[0]); a=len(X)
    p0=1
    for x in X:
        p0*=x[0]
    values=[p0]
    for i in range(1,d):
        y=0
        for j in range(a):
            z=X[j][i]
            for k in range(a):
                if k!=j:
                    z*=X[k][0]
            y+=z
        if i>=2:
            v=1
            for x in X:
                v*=x[i-1]
            y+=v
        values.append(y)
    return tuple(values)

sharp_panels=0
for d in range(1,7):
    for m in range(11):
        u=basis(d,0)
        for _ in range(m):
            u=shift(u)
        assert u==tuple(comb(m,i) for i in range(d))
        for a in range(2,6):
            x=u; n=m+1
            for i in range(2,d):
                x=sharp((x,)*a); n=a*n+1
                assert x[i]>=m**(a**(i-1))
                assert n<=a**(i-1)*(m+2)
            for s in range(a):
                cols=[]
                for j in range(d):
                    X=[x]*a
                    X[s]=basis(d,j)
                    cols.append(sharp(X))
                A=columns(cols)
                assert diag(A)==(1,)*d
                assert all(A[i][j]==0 for i in range(d) for j in range(i+1,d))
                sharp_panels+=1

def local(which,X):
    c,b,m=X[0]
    if which==0:
        return c,b,m+c
    if which in (1,2):
        return c,(b+(which-1)*c)/2,m
    d,e,n=X[1]
    return c*d,(b*d+c*e)/2,m*d+c*n-b*e

def value(t):
    if not t:
        return (Q(1),Q(0),Q(0))
    return local(t[0],tuple(value(u) for u in t[1:]))
def size(t):
    return 1+sum(map(size,t[1:]))
def actual_matrices(t):
    if t:
        xs=[value(u) for u in t[1:]]
        for j,u in enumerate(t[1:]):
            A=columns([local(t[0],xs[:j]+[basis(3,k)]+xs[j+1:]) for k in range(3)])
            yield A
            for M in actual_matrices(u):
                yield matmul(A,M)

rng=random.Random(2863026)
def tree(depth):
    if not depth or rng.randrange(4)==0:
        return ()
    x=rng.randrange(4)
    return (x,tree(depth-1),tree(depth-1)) if x==3 else (x,tree(depth-1))
tree_count=0; path_count=0
for _ in range(500):
    t=tree(7)
    c,b,m=value(t)
    assert c==1 and 0<=b<=1 and abs(m)<=size(t)
    for A in actual_matrices(t):
        a,y,z=diag(A)
        assert a==z==1 and 0<=y<=1
        assert all(A[i][j]==0 for i in range(3) for j in range(i+1,3))
        assert dot(A,(0,0,1))==(0,0,1)
        path_count+=1
    tree_count+=1

# Count LCA tuples by direct vertex-address computation, independently of products.
def indexed_children(t,path=(),D=None):
    if D is None: D={}
    D[path]=tuple(indexed_children(u,path+(j,),D) for j,u in enumerate(t[1:]))
    return tuple(q for q in D if q[:len(path)]==path)
def lca(xs):
    p=[]
    for level in zip(*xs):
        if len(set(level))>1: break
        p.append(level[0])
    return tuple(p)
lca_checks=0
for _ in range(90):
    t=tree(5); D={}; indexed_children(t,D=D)
    for e in (1,2):
        observed=set(); weighted=0
        for p,children in D.items():
            if len(children)<2:
                continue
            left,right=children
            weighted+=len(left)**e*len(right)**e
            for ab in product(product(left,repeat=e),product(right,repeat=e)):
                tup=ab[0]+ab[1]
                assert lca(tup)==p and tup not in observed
                observed.add(tup)
        assert weighted==len(observed)<=len(D)**(2*e)
        lca_checks+=weighted
# Explicit signed periodic masks and normalization, including both sides of rate one.
alternating=0
for rho in (Q(1,3),Q(3),Q(1)):
    U=((0,-rho),(rho,0))
    x=(1,0)
    for m in range(41):
        assert x[0]==(0 if m%2 else (-1)**(m//2)*rho**m)
        assert max(map(abs,x))==rho**m
        x=dot(U,x); alternating+=1

# A strictly subcritical normalization of the signed map (x,y)->rho(2xy,-2xy)
# leaves the centrally symmetric square invariant by its exact vertex tuples.
p=Q(1,4)
V=list(product((-1,1),repeat=2)); poly_checks=0
for u,v in product(V,repeat=2):
    x=(2*p*u[0]*v[1],-2*p*u[1]*v[0])
    assert all(-1<=z<=1 for z in x)
    poly_checks+=1
print("sharp graded/path matrix fixtures:",sharp_panels)
print("proper bounded quotient trees:",tree_count,"; genuine composed path matrices:",path_count)
print("LCA monomial tuples:",lca_checks,"; signed periodic steps:",alternating,"; rational polytope vertex tuples:",poly_checks)
