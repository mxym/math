#!/usr/bin/env python3
"""Exact toy matrix checks for spherical presentations of a simplex torus."""
from itertools import product
from math import gcd


def lap(n):
    return [[n*(i==j)-1 for j in range(n)] for i in range(n)]


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def trans(rows):
    return list(zip(*rows))


def gram(rows):
    return [[dot(a,b) for b in rows] for a in rows]


def star(n):
    return [[(j==i) if i<n-1 else -1 for j in range(n-1)]
            for i in range(n)]


def primitive(n):
    if n==1:
        return [[]]
    if n%2:
        B=primitive(n-1)
        B.append([0]*len(B[0]))
        S=star(n)
        return [b+s for b,s in zip(B,S)]
    k=n//2
    B=primitive(k)
    m=len(B[0])
    if m%2:
        B=[r+[0] for r in B]
        m+=1
    B=[[z for j in range(0,m,2) for z in (r[j]+r[j+1], r[j]-r[j+1])]
       for r in B]
    return [b+[0]*m+[1] for b in B]+[[0]*m+b+[-1] for b in B]


def syl(k):
    H=[[1]]
    while len(H)<k:
        H=[row+row for row in H]+[row+[-x for x in row] for row in H]
    assert len(H)==k
    return H


def hadamard_star(k):
    B=[row[1:] for row in syl(k)]+[[0]*(k-1)]
    return [a+b for a,b in zip(B,star(k+1))]


def paley(p):
    R={i*i%p for i in range(1,p)}
    chi=lambda x: 0 if x%p==0 else 1 if x%p in R else -1
    return [[chi(i-j) for j in range(p)] for i in range(p)]


def rank(a,p):
    a=[[x%p for x in r] for r in a]
    r=0
    for j in range(len(a[0])):
        i=next((i for i in range(r,len(a)) if a[i][j]),None)
        if i is None:
            continue
        a[i],a[r]=a[r],a[i]
        t=pow(a[r][j],-1,p)
        a[r]=[t*x%p for x in a[r]]
        for i in range(r+1,len(a)):
            c=a[i][j]
            if c:
                a[i]=[(x-c*y)%p for x,y in zip(a[i],a[r])]
        r+=1
        if r==len(a):
            return r
    return r


def bareiss(a):
    a=[list(r) for r in a]
    n=len(a)
    d=1
    sign=1
    for j in range(n-1):
        k=next((k for k in range(j,n) if a[k][j]),None)
        if k is None:
            return 0
        if k!=j:
            a[j],a[k]=a[k],a[j]
            sign=-sign
        p=a[j][j]
        for k in range(j+1,n):
            for l in range(j+1,n):
                z=p*a[k][l]-a[k][j]*a[j][l]
                assert z%d==0
                a[k][l]=z//d
            a[k][j]=0
        d=p
    return sign*a[-1][-1]


def main():
    coisometries=lifts=minors=rigid=ranks=0
    for p in (3,5,7,11,13,17,19,23,29,31):
        B=paley(p)
        assert not any(map(sum,trans(B)))
        assert gram(B)==lap(p)==gram(trans(B))
        assert rank(B,p)==(p+1)//2
        coisometries+=1
        for q in (2,3,4,6,7,8,9,10,12,15,16,25,27,p*p,p*p+1):
            for a in range(5):
                z=[((13*i*i+11*i*a+17*a*a)%q) for i in range(p-1)]
                z.append(-sum(z))
                if gcd(q,p)==1:
                    x=[dot(col,z)*pow(p,-1,q)%q for col in trans(B)]
                    assert [dot(row,x)%q for row in B]==[a%q for a in z]
                    lifts+=1
        for salt in range(3):
            Q=[[(1-2*((j+salt)%2))*r[(p-1-j+salt)%p]
                for j in range(p)] for r in B]
            assert gram(Q)==lap(p)
            k=[1-2*((j+salt)%2) for j in range(p)]
            assert all(dot(k,r)==0 for r in Q)
            assert gram(trans(Q))==[[p*(i==j)-k[i]*k[j] for j in range(p)]
                                    for i in range(p)]
            pairs=list(product(range(p),repeat=2)) if p<=11 else [(0,0),(p-1,salt),(salt,p-1)]
            for i,j in pairs:
                M=[r[:j]+r[j+1:] for k,r in enumerate(Q) if k!=i]
                assert abs(bareiss(M))==p**((p-3)//2)
                minors+=1
            rigid+=1

    for k in (2,4,8,16,32):
        p=k+1
        B=hadamard_star(k)
        assert gram(B)==lap(p)
        assert not any(map(sum,trans(B)))
        assert len(B[0])==2*p-3
        # Delete the last row and retain exactly the last k star columns.
        M=[r[-k:] for r in B[:-1]]
        assert bareiss(M)==1
        coisometries+=1
        for ell in (2,3,5,7):
            assert rank(B,ell)==p-1
            ranks+=1

    sizes=0
    for n in range(1,79):
        B=primitive(n)
        assert gram(B)==lap(n)
        assert not any(map(sum,trans(B)))
        m=len(B[0])
        assert m<=n*(n.bit_length()+3)
        if n%2 and n>1:
            assert [r[-n+1:] for r in B]==star(n)
            assert bareiss([r[-n+1:] for r in B[:-1]])==1
        sizes+=1
    print("PASS coisometries, label lifts, maximal minors, rigid kernels, ranks, recursive sizes:",
          coisometries,lifts,minors,rigid,ranks,sizes)


if __name__=="__main__":
    main()
