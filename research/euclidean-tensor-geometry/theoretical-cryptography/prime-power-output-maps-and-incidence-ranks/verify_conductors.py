#!/usr/bin/env python3
"""Verify conductor projective submatrices directly by raw Fourier columns."""
from itertools import product
from math import comb
from random import Random


def rank(A,l):
    piv={}
    for a in A:
        z=list(a)
        for j in range(len(z)):
            if not z[j]:
                continue
            if j not in piv:
                u=pow(z[j],-1,l)
                piv[j]=[x*u%l for x in z[j:]]
                break
            u=z[j]
            z[j:]=[(a-u*b)%l for a,b in zip(z[j:],piv[j])]
    return len(piv)


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def root(q,p,l):
    z=next(a for a in range(2,l) if pow(a,q,l)==1 and pow(a,q//p,l)!=1)
    return [pow(z,i,l) for i in range(q)]


def test_single():
    rng=Random(1928084)
    cols=0
    profiles=0
    exact=0
    for p,k,l in ((2,2,17),(2,3,17),(3,2,19)):
        q=p**k
        Z=root(q,p,l)
        for n in (1,2):
            X=list(product(range(q),repeat=n))
            inv=pow(len(X),-1,l)
            for f in ([rng.randrange(l) for x in range(q)],
                      [int(x==0) for x in range(q)]):
                ft=[sum(a*Z[-e*x%q] for x,a in enumerate(f))*pow(q,-1,l)%l
                    for e in range(q)]
                for s in range(1,k+1):
                    b=p**s
                    scale=q//b
                    B=[x for x in product(range(b),repeat=n) if any(t%p for t in x)]
                    units=[u for u in range(1,b) if u%p]
                    U=[[ft[scale*(v*pow(u,-1,b)%b)] for v in units] for u in units]
                    R=rank(U,l)
                    actual=[]
                    for x in B:
                        row=[f[dot(x,y)%q] for y in X]
                        j=next(j for j,xj in enumerate(x) if xj%p)
                        u=pow(x[j],-1,b)
                        out=[]
                        for w in B:
                            v=w[j]*u%b
                            # independent primary definition of Fourier change of basis
                            found=sum(a*Z[-scale*dot(w,y)%q] for a,y in zip(row,X))*inv%l
                            expected=ft[scale*v] if all((v*a-c)%b==0 for a,c in zip(x,w)) else 0
                            assert found==expected
                            out.append(found)
                            cols+=1
                        actual.append(out)
                    assert rank(actual,l)==R*(len(B)//len(units))
                    profiles+=1
            for s in range(k+1):
                A=[[Z[(q//p**s)*dot(x,y)%q] for y in X] for x in X]
                assert rank(A,l)==p**(s*n)
                exact+=1
    return cols,profiles,exact


def test_mixed():
    # Source rings Z/361 and Z/9, target F19. The first coordinates
    # are Boolean restricted; two distinct conductors combine with
    # Newton degrees 1 and 2, plus a genuine constant output.
    l=19
    Z=root(9,3,l)
    c=0
    for n,m in ((2,1),(3,1),(4,1),(2,2)):
        X=list(product(product(range(2),repeat=n),product(range(9),repeat=m)))
        def out(x,y):
            a=dot(x[0],y[0])%361
            b=dot(x[1],y[1])%9
            return (1+comb(a,1)*Z[3*b%9]+comb(a,2)*Z[b])%l
        A=[[out(x,y) for y in X] for x in X]
        assert rank(A,l)==1+n*3**m+comb(n,2)*9**m
        c+=1
    return c


if __name__=="__main__":
    c,p,e=test_single()
    print(f"raw additive Fourier coefficients {c}; primitive-profile rank checks {p}; pure conductor ranks {e}")
    print(f"mixed Newton/conductor block tests {test_mixed()}")
