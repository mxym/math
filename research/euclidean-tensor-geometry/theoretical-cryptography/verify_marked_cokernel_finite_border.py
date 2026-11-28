#!/usr/bin/env python3
"""Finite exact identities for marked finite-field cokernels; no asymptotic simulation."""
from collections import Counter
from itertools import product

def add(x, y, q):
    return x ^ y if q == 4 else (x+y) % q

def mul(x, y, q):
    if q != 4:
        return x*y % q
    r = 0
    while y:
        if y & 1:
            r ^= x
        y >>= 1
        x <<= 1
        if x & 4:
            x ^= 7              # a^2+a+1=0
    return r

def neg(x, q):
    return x if q % 2 == 0 else (-x) % q

def dot(x, y, q):
    r = 0
    for a,b in zip(x,y):
        r = add(r, mul(a,b,q), q)
    return r

def matmul(A, B, q):
    return tuple(tuple(dot(ar,bc,q) for bc in zip(*B)) for ar in A)

def matadd(A, B, q):
    return tuple(tuple(add(a,b,q) for a,b in zip(x,y)) for x,y in zip(A,B))

def mats(q, n, m):
    for a in product(range(q), repeat=n*m):
        yield tuple(a[i*m:(i+1)*m] for i in range(n))

def rank(A, q):
    if not A:
        return 0
    A = [list(r) for r in A]
    i = 0
    for j in range(len(A[0])):
        inds = [h for h in range(i,len(A)) if A[h][j]]
        if not inds:
            continue
        h = inds[0]
        A[i],A[h] = A[h],A[i]
        inv = next(b for b in range(1,q) if mul(b,A[i][j],q)==1)
        A[i] = [mul(x,inv,q) for x in A[i]]
        for h in range(i+1,len(A)):
            c=neg(A[h][j],q)
            if c:
                A[h]=[add(x,mul(c,y,q),q) for x,y in zip(A[h],A[i])]
        i += 1
    return i

def eye(n):
    return tuple(tuple(int(i==j) for j in range(n)) for i in range(n))

def right(A, B):
    return tuple(x+y for x,y in zip(A,B))

def sur(q, n, m):
    if m > n:
        return 0
    ans=1
    for j in range(m):
        ans *= q**n-q**j
    return ans

def qb(q,m,t):
    if not 0<=t<=m:
        return 0
    return sur(q,m,t)//sur(q,t,t)

def ker(A,m,q):
    return frozenset(x for x in product(range(q), repeat=m) if all(dot(row,x,q)==0 for row in A))

def test_marked(q):
    count=0
    for c,k,m in product(range(3),range(3),range(3)):
        maps=tuple(f for f in mats(q,k,c) if rank(f,q)==k)
        for S in mats(q,c,m):
            se=rank(S,q); Ks=ker(S,m,q)
            got=Counter(matmul(f,S,q) if c else tuple((0,)*m for _ in range(k)) for f in maps)
            for T in mats(q,k,m):
                te=rank(T,q); Kt=ker(T,m,q)
                rhs=q**(te*(c-se))*sur(q,c-se,k-te) if Ks<=Kt else 0
                assert got[T]==rhs, (q,c,k,m,S,T,got[T],rhs)
                count+=1
    return count

def test_inversion(q):
    count=0
    for j,d in product(range(16),repeat=2):
        s=sum((-1)**(t-d)*q**((t-d)*(t-d-1)//2)*qb(q,t,d)*qb(q,j,t) for t in range(d,j+1))
        assert s==int(j==d)
        count+=1
    return count

def check_profile(n,m,g,h,base,ext,U,V):
    Ds=tuple(mats(ext,g,h))
    Us=tuple(matmul(U,D,ext) for D in Ds)
    updates=tuple(matmul(W,V,ext) for W in Us)
    relations=tuple(tuple(tuple(neg(x,ext) for x in row) for row in W)+eye(h) for W in Us)
    got=Counter()
    for M in mats(base,n,m):
        C=M+V
        v=tuple(n-rank(matadd(M,B,ext),ext) for B in updates)
        assert v==tuple(n+h-rank(right(C,R),ext) for R in relations)
        got[v]+=1
    want=Counter()
    for I in mats(base,n-g,m-h):
        r=rank(I,base); i=n-g-r; j=m-h-r
        factor=base**(g*(m-h-j)+h*(n-g-i))
        for A,B,C in product(tuple(mats(base,g,h)),tuple(mats(base,g,j)),tuple(mats(base,i,h))):
            v=tuple(g+i-rank(right(matadd(A,D,ext),B)+right(C,tuple((0,)*j for _ in range(i))),ext) for D in Ds)
            want[v]+=factor
    assert got==want, (n,m,g,h,base,ext)
    return len(got),sum(got.values())

def frame(n,g,q,trans=False):
    if trans:
        return tuple(tuple(int(i==j or (j==n-1 and i==0)) for j in range(n)) for i in range(g))
    return tuple(tuple(int(i==j or (i==n-1 and j==0)) for j in range(g)) for i in range(n))

def main():
    print('PASS marked surjection counts and Möbius inversion:', [(q,test_marked(q),test_inversion(q)) for q in (2,3,4)])
    rows=[]
    for n,m,g,h,base,ext in ((3,3,1,1,2,2),(3,3,1,1,2,4),(3,2,2,1,2,4),(2,3,1,2,2,4),
                              (3,3,2,2,2,2),(2,2,1,1,3,3),(2,2,2,2,3,3),(3,1,1,1,2,2)):
        # Select frames containing both coordinate and noncoordinate marks when possible.
        U=frame(n,g,base) if n>g else eye(g)
        V=frame(m,h,base,True) if m>h else eye(h)
        rows.append((n,m,g,h,base,ext,*check_profile(n,m,g,h,base,ext,U,V)))
    print('PASS exact quotient and full finite-border profile histograms:', rows)
    # Deformation entries need not belong to the base subfield: for a rank-one
    # border both nonbase slopes in F4 are indistinguishable on every F2 core.
    for M in mats(2,3,3):
        ones=tuple((1,1,1) for _ in range(3))
        v=[rank(matadd(M,tuple(tuple(x*t for x in row) for row in ones),4),4) for t in (0,1,2,3)]
        assert v[2]==v[3] and sum(r != v[2] for r in v[:2])<=1
    print('PASS nonbase slopes: 512 matrices')

if __name__ == '__main__':
    main()
