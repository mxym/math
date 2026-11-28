#!/usr/bin/env python3
"""Rational regular blocks, orbit enumeration, and finite dimension audit."""
from fractions import Fraction
from itertools import combinations_with_replacement, product
from collections import deque

def eye(n):
    return tuple(tuple(int(i==j) for j in range(n)) for i in range(n))

def sc(c, A):
    return tuple(tuple(c*x for x in row) for row in A)

def add(A, B):
    return tuple(tuple(x+y for x,y in zip(a,b)) for a,b in zip(A,B))

def times(A, B):
    T = tuple(zip(*B))
    return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in T) for row in A)

def tensor(A, B):
    return tuple(tuple(x*y for x in a for y in b) for a in A for b in B)

def block(A, B, C, D):
    return tuple(a+b for a,b in zip(A,B))+tuple(c+d for c,d in zip(C,D))

def normalize(A):
    u=next(x for row in A for x in row if x)
    return sc(1/Fraction(u), A)

def rational_det(A):
    m=[list(map(Fraction,row)) for row in A]
    ans=1
    for i in range(len(m)):
        j=next((j for j in range(i,len(m)) if m[j][i]),None)
        if j is None:
            return 0
        if j!=i:
            m[i],m[j]=m[j],m[i]
            ans=-ans
        p=m[i][i]
        ans*=p
        for j in range(i+1,len(m)):
            a=m[j][i]/p
            for k in range(i+1,len(m)):
                m[j][k]-=a*m[i][k]
    return ans

def valuation_of_integer(n,p):
    n = abs(n)
    ans = 0
    while n%p==0:
        n//=p
        ans+=1
    return ans, n

def closure(G, primes):
    d=len(G[0])
    Q=deque([eye(d)])
    keys={normalize(eye(d))}
    D=set()
    while Q:
        A=Q.popleft()
        z=rational_det(A)
        assert z!=0 and z.denominator==1
        m=int(abs(z))
        dv=[]
        for p in primes:
            e,m=valuation_of_integer(m,p)
            dv.append(e%d)
        assert m==1
        D.add(tuple(dv))
        for B in G:
            C=times(A,B)
            key=normalize(C)
            if key not in keys:
                keys.add(key)
                Q.append(C)
    return len(keys),D

def v2(n):
    return (n & -n).bit_length()-1

def partitions_by_type(rmax, emax):
    for r in range(rmax+1):
        yield from combinations_with_replacement(range(1,emax+1),r)

def audit_dimensions():
    types=0
    checks=0
    for exps in partitions_by_type(7,6):
        r=len(exps); L=sum(exps)
        # Enumerate the elementary quotient and commutator degree choices
        # independently of the closed expression.
        costs=[k+L-t for k in range(r+2) for t in range(r+1) if t<=2*k]
        minimum = min(costs)
        assert minimum==L-r//2
        for odd, a in product((1,3,5,9,15,27,45),range(17)):
            d=odd*(1<<a)
            group_odd=9
            bound=(group_odd*(1<<minimum))
            assert (d%bound==0)==(odd%group_odd==0 and any(a>=x for x in costs))
            if d%bound==0:
                m=group_odd*(1<<L)
                assert (d*(1<<v2(d)))%m==0
                if m==d*(1<<a):
                    assert odd==group_odd and r==2*a and set(exps)<={1}
            checks+=1
        types+=1
    return types, checks

def main():
    # The two independent rational multiplication operators are constructed
    # by tensoring companion matrices, not by quadratic field arithmetic.
    J=tensor(((0,-1),(1,0)),eye(2))
    T=tensor(eye(2),((0,56),(1,0)))
    I=eye(4); Z=sc(0,I)
    b=add(I,J)
    u=add(sc(3,I),sc(-1,J))
    v=add(I,sc(Fraction(-1,4),times(add(I,sc(-1,J)),T)))
    X=block(Z,b,I,Z)
    Y=block(u,sc(-1,times(b,v)),v,sc(-1,u))
    assert times(X,Y)==sc(-1,times(Y,X))
    n,d2=closure((X,Y),(2,7))
    assert n==32 and d2=={(j,k) for j,k in product(range(0,8,2),repeat=2)}
    # Explicit split rational pair, tensored with the cubic companion.
    X0=((0,2),(1,0)); Y0=((3,-2),(1,-3)); C=((0,0,5),(1,0,0),(0,1,0))
    G=(tensor(X0,eye(3)),tensor(Y0,eye(3)),tensor(eye(2),C))
    m,d3=closure(G,(2,7,5))
    assert m==12 and d3==set(product((0,3),(0,3),(0,2,4)))
    types,cases=audit_dimensions()
    print(f"rational closures: {n}/{len(d2)} and {m}/{len(d3)} projective/determinant orders")
    print(f"dimension spectrum: {types} primary profiles, {cases} exact divisibility checks")

if __name__ == "__main__":
    main()
