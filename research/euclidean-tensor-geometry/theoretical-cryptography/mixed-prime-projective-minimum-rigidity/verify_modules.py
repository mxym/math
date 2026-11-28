#!/usr/bin/env python3
"""Exact mixed-prime rational projective group fixtures."""
from fractions import Fraction
from collections import deque
from itertools import product

def eye(n):
    return tuple(tuple(int(i==j) for j in range(n))for i in range(n))

def scale(a,M):
    return tuple(tuple(a*x for x in row)for row in M)

def add(A,B):
    return tuple(tuple(x+y for x,y in zip(a,b))for a,b in zip(A,B))

def mul(A,B):
    BT=list(zip(*B))
    return tuple(tuple(sum(x*y for x,y in zip(a,b))for b in BT)for a in A)

def tensor(A,B):
    return tuple(tuple(x*y for x in a for y in b)for a in A for b in B)

def direct(A,B):
    return tuple(a+(0,)*len(B)for a in A)+tuple((0,)*len(A)+b for b in B)

def powers(A,k):
    out=eye(len(A))
    for _ in range(k):out=mul(out,A)
    return out

def pkey(A):
    r=next(x for row in A for x in row if x)
    return scale(Fraction(1,r),A)

def bareiss(A):
    m=[list(a) for a in A];n=len(A);last=1;sgn=1
    for k in range(n-1):
        j=next((j for j in range(k,n)if m[j][k]),None)
        if j is None:return 0
        if j!=k:m[k],m[j]=m[j],m[k];sgn=-sgn
        z=m[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                a=m[i][j]*z-m[i][k]*m[k][j]
                q,r=divmod(a,last)
                assert r==0
                m[i][j]=q
            m[i][k]=0
        last=z
    return sgn*m[-1][-1]

def projective(G,P):
    n=len(G[0]);I=eye(n);seen={pkey(I)};todo=deque([I]);D=set()
    while todo:
        A=todo.popleft()
        det=abs(bareiss(A));assert det
        ex=[]
        for p in P:
            j=0
            while det%p==0:
                det//=p;j+=1
            ex.append(j%n)
        assert det==1
        D.add(tuple(ex))
        for B in G:
            AB=mul(A,B);z=pkey(AB)
            if z not in seen:
                seen.add(z);todo.append(AB)
    return len(seen),D

def companion(n,q):
    return tuple(tuple(int(i==j+1)+q*int(i==0 and j==n-1)
                       for j in range(n))for i in range(n))


def cyclotomic_prime(p):
    n=p-1
    return tuple(tuple(int(i==j+1)-int(j==n-1)
                       for j in range(n))for i in range(n))

def norm_pair(p,x,a):
    E=eye(p-1);Z=cyclotomic_prime(p)
    T=tensor(companion(p,a),E)
    S=E
    for j in range(1,p):S=direct(S,powers(Z,j))
    n=len(T);b=x**p-a
    Y=mul(add(scale(x,eye(n)),scale(-1,T)),S)
    C=tensor(eye(p),Z)
    assert mul(Y,T)==mul(C,mul(T,Y))
    assert powers(T,p)==scale(a,eye(n)) and powers(Y,p)==scale(b,eye(n))
    assert powers(C,p)==eye(n)
    return T,Y,C

def gauss(p,d):
    Z=cyclotomic_prime(p)
    squares={k*k%p for k in range(1,p)}
    g=scale(0,eye(p-1))
    for k in range(1,p):
        g=add(g,scale(1 if k in squares else -1,powers(Z,k)))
    assert powers(g,2)==scale((-1)**((p-1)//2)*p,eye(p-1))
    return tensor(eye(d//(p-1)),g)

def centre(G):
    n=len(G[0]);I=eye(n);seen={pkey(I)};todo=deque([I]);central=0
    while todo:
        A=todo.popleft()
        commute=True
        for B in G:
            AB=mul(A,B);z=pkey(AB)
            if z!=pkey(mul(B,A)):commute=False
            if z not in seen:
                seen.add(z);todo.append(AB)
        central+=commute
    return len(seen),central

def main():
    fixtures=[]
    for p,Q in ((3,(2,3)),(5,(2,3,5))):
        T,Y,_=norm_pair(p,2,2)
        d=len(T);C=gauss(p,d)
        c1,D1=projective((T,Y),Q)
        assert c1==p**3 and len(D1)==p*p and centre((T,Y))==(p**3,p)
        c2,D2=projective((T,Y,C),Q)
        assert c2==2*p**3 and len(D2)==2*p*p and centre((T,Y,C))==(2*p**3,2*p)
        fixtures.append((p,d,c1,c2,len(D1),len(D2)))
    print(f"mixed minimum matrix fixtures (p,d,|G|,|G+|,|D|,|D+|): {fixtures}")

if __name__=="__main__":
    main()
