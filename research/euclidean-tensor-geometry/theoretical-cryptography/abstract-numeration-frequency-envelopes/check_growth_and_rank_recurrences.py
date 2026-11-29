#!/usr/bin/env python3
"""Exact growth, periodic Perron extraction and genealogy-rank recurrence checks."""
from fractions import Fraction as F
from itertools import product
from math import factorial

def eye(n): return [[F(int(i==j)) for j in range(n)] for i in range(n)]
def mul(A,B): return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def powm(A,n):
    B=eye(len(A))
    while n:
        if n&1:B=mul(B,A)
        A=mul(A,A);n//=2
    return B
def mv(A,x):return [sum(y*z for y,z in zip(row,x)) for row in A]
def add(A,B):return [[x+y for x,y in zip(row,col)] for row,col in zip(A,B)]
def scale(A,x):return [[x*y for y in row] for row in A]
def solve(A,b):
    lay=[list(F(x) for x in row)+[F(y)] for row,y in zip(A,b)]
    n=len(lay[0])-1; w=0; inds=[]
    for j in range(n):
        z=next((i for i in range(w,len(lay)) if lay[i][j]),None)
        if z is None:continue
        lay[z],lay[w]=lay[w],lay[z];k=lay[w][j]
        lay[w]=[x/k for x in lay[w]]
        for i in range(len(lay)):
            if i==w:continue
            k=lay[i][j]
            if k:lay[i]=[x-k*y for x,y in zip(lay[i],lay[w])]
        inds.append(j);w+=1
    assert all(not row[-1] for row in lay[w:])
    sol=[F(0)]*n
    for i,j in enumerate(inds):sol[j]=lay[i][-1]
    return sol
def extraction(M,f,beta,d,P,r):
    n=len(M); N=scale(M,F(1,beta)); K=add(powm(N,P),scale(eye(n),F(-1)))
    T=powm(K,n)
    z=solve([v+[0]*n for v in T]+[e+t for e,t in zip(eye(n),T)],[0]*n+list(f))[:n]
    v=mv(powm(N,r),mv(powm(K,d),z))
    return tuple(y/F(P**d*factorial(d)) for y in v)
def cumulative(M,f):
    D=len(M)
    return [list(x)+[v] for x,v in zip(M,f)]+[[0]*D+[1]],[*f,1]

panels=[
    ([[2]],[1],2,0,1,[F(2)],lambda n:2**(n+1)-1),
    ([[0,2],[2,0]],[1,0],2,0,2,[F(4,3),F(2,3)],lambda n:(4**(n//2+1)-1)//3),
    ([[2,1],[0,2]],[0,1],2,1,1,[F(1)],lambda n:(n-1)*2**n+1),
    ([[1,1],[0,1]],[1,1],1,2,1,[F(1,2)],lambda n:(n+1)*(n+2)//2),
]
steps=phases=0
for M,f,B,d,P,cs,form in panels:
    N,h=cumulative(M,f)
    for k in range(75): assert mv(powm(N,k),h)[0]==form(k);steps+=1
    for r in range(P):
        assert extraction(N,h,B,d,P,r)[0]==cs[r]
        phases+=1
# An initial bad branch in a nondeterministic model can be spectrally large
# but invisible; accepting coaccessibility rather than a norm on the full
# padded transition is the relevant spectral test.
pure=[[2,1,0],[0,7,0],[0,0,2]]
active=[[pure[i][j] for j in (0,2)] for i in (0,2)]
f=[1,0,1]
for k in range(60):
    assert [mv(powm(pure,k),f)[i] for i in (0,2)]==mv(powm(active,k),[1,1])
assert extraction(active,[1,1],2,0,1,0)==(1,1)

def base(c):
    D=[tuple((0,r+1 if r+1<c else -1)) for r in range(c)]
    # Canonical binary words are nonempty with first bit 1, or the empty code for zero.
    D.append((-1,1))
    return D
def counts(D,k):
    T=[(1,)*len(D)]
    for i in range(k):
        T.append(tuple(sum(T[-1][p] for p in row if p>=0) for row in D))
    return T
def radix_rank(D,w,T):
    total=sum(T[i][-1] for i in range(len(w)))
    q=len(D)-1
    for r,v in zip(range(len(w)-1,-1,-1),w):
        total+=sum(T[r][p] for p in D[q][:v] if p>=0)
        q=D[q][v]
        assert q>=0
    return total
def weights(c,n):
    T=[2**k for k in range(c)]
    while len(T)<n:T.append(sum(T[-c:]))
    return T
def cm(D):
    return [[sum(1 for q2 in row if q2==p) for p in range(len(D))] for row in D]
def detpoly(A):
    # Faddeev-LeVerrier over exact rationals, ascending coefficients.
    d=len(A); T=eye(d); out=[F(1)]
    for j in range(1,d+1):
        T=mul(A,T)
        c=-sum(T[i][i] for i in range(d))/j
        T=add(T,scale(eye(d),c))
        out.append(c)
    return list(reversed(out))
def product_poly(A,B):
    C=[F(0)]*(len(A)+len(B)-1)
    for i,a in enumerate(A):
        for j,b in enumerate(B): C[i+j]+=a*b
    return C

rows=rec=enumerated=0
for c,pre,cycle,suf in [(2,(1,0),(0,1),(0,0)),(3,(1,0),(1,1,0),(0,1))]:
    D=base(c); C=counts(D,300); U=weights(c,300)
    # Confirm count and rank by genuinely enumerating all small canonical codes.
    R=[()]+[w for n in range(1,10) for w in product(range(2),repeat=n)
          if w[0] and (1,)*c not in [w[i:i+c] for i in range(n-c+1)]]
    for idx,w in enumerate(R):
        assert idx==radix_rank(D,w,C)==sum(U[i]*b for i,b in enumerate(reversed(w)))
        enumerated+=1
    vals=[]
    for m in range(80):
        w=pre+cycle*m+suf
        x=radix_rank(D,w,C)
        assert x==sum(U[i]*b for i,b in enumerate(reversed(w)))
        vals.append(x);rows+=1
    pol=product_poly(detpoly(powm(cm(D),len(cycle))),[-1,1])
    for j in range(len(vals)-len(pol)+1):
        assert sum(a*v for a,v in zip(pol,vals[j:]))==0
        rec+=1
print("growth exact counts / leading phase extractions / invisible branching tests:",steps,phases,60)
print("explicit genealogy ranks / periodic endpoint ranks / integer recurrence checks:",enumerated,rows,rec)
