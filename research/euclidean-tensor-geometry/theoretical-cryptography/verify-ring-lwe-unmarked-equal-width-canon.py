#!/usr/bin/env python3
"""Generated arithmetic checks for the supplied equal-width model comparison.
Requires Python 3 and SymPy. No observation or external instance input.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import gcd, prod
from random import Random
from sympy import Matrix, Poly, eye, symbols


def cyc(a):
    n=len(a)
    return Matrix([[(1 if i>=j else -1)*a[(i-j)%n] for j in range(n)]
                   for i in range(n)])


def mod(A,q):
    return A.applyfunc(lambda x:int(x)%q)


def lift(A,q):
    return A.applyfunc(lambda x:(int(x)+q//2)%q-q//2)


def prj(A,q):
    G=A.T*A
    if gcd(int(G.det()),q)!=1:
        return None
    return lift(A*G.adjugate()*A.T*pow(int(G.det()),-1,q),q)


def pdiag(L,n):
    v=[[ ] for _ in range(L.rows)]
    X=eye(L.rows)
    for _ in range(n):
        X=X*L
        for j in range(L.rows):
            v[j].append(X[j,j])
    return [tuple(r) for r in v]


def no_unit_fixture():
    q=17
    n=4
    a=(10,11,14,6)
    b=(12,13,15,6)
    A=cyc(a)
    B=cyc(b)
    assert A.det()%q==0==B.det()%q
    L=prj(A.col_join(B),q)
    d=pdiag(L,3)
    assert d[:n]==[(-8,264,-4598)]*n
    assert d[n:]==[(-8,264,-6026)]*n
    x=symbols('x')
    f=Poly(x**4+32*x**3-16*x*x-4352*x+13294,x)
    assert Poly(L.charpoly(x).as_expr(),x)==f*f
    assert Poly(f,modulus=5).gcd(Poly(f.diff(),modulus=5)).degree()==0
    for j in range(2*n):
        v=eye(2*n)[:,j]
        kr=[v]
        for _ in range(4):
            kr.append(L*kr[-1])
        assert Matrix.hstack(*kr[:4]).rank()==4
        assert sum((f.nth(k)*kr[k] for k in range(5)),eye(2*n)[:,j]*0)==kr[0]*0
    return 8


def lattice_equiv():
    rng=Random(493470)
    n=4
    counts=Counter()
    for q in (3,5,9,15,17):
        for it in range(12):
            ab=[[rng.randrange(q) for _ in range(n)] for j in range(2)]
            A=cyc(ab[0]).col_join(cyc(ab[1]))
            L=prj(A,q)
            if L is None:
                continue
            assert mod(L*L,q)==mod(L,q)
            assert mod(L*A,q)==mod(A,q)
            D0=cyc([0,1,0,0])
            D=Matrix.diag(D0,D0)
            assert L*D==D*L
            perm=list(range(2*n))
            rng.shuffle(perm)
            U=Matrix([[(1 if i%2 else -1)*int(perm[i]==j)
                       for j in range(2*n)] for i in range(2*n)])
            assert prj(U*A,q)==U*L*U.T
            x,y=pdiag(L,5),pdiag(prj(U*A,q),5)
            assert y==[x[j] for j in perm]
            # Signed powers and a common Galois map give the stated transformed
            # image, independent of any ring prior beyond a uniform label.
            g=rng.choice([1,3,5,7])
            G=Matrix([[(1 if (g*j)%(2*n)<n else -1)*int((g*j)%n==i)
                       for j in range(n)] for i in range(n)])
            shifts=[rng.randrange(2*n) for _ in range(2)]
            R=[D0**s*G for s in shifts]
            A0=Matrix.diag(*R)*A
            B=cyc(list(R[0]*Matrix(ab[0]))).col_join(
              cyc(list(R[1]*Matrix(ab[1]))))
            assert mod(A0*G.T,q)==mod(B,q)
            counts[q]+=1
    assert all(counts[q] for q in (3,5,9,15,17))
    return sum(counts.values())


def distinct():
    vals=0
    for q in (3,5,7,11):
        for k in range(1,min(5,q)+1):
            c=sum(sum(a)%q==1 for a in permutations(range(q),k))
            predicted=F(prod(q-j for j in range(k)),q) if k<q else 0
            assert c==predicted
            vals+=1
    return vals


def local():
    checks=pairs=norms=0
    for p,l in [(3,2),(3,3),(5,2),(7,2)]:
        us=list(product(range(p),repeat=l))
        tot=bad=0
        cnt=Counter()
        for u,v in product(us,repeat=2):
            w=[x*y%p for x,y in zip(u,v)]
            S=sum(w)%p
            bad+=not S
            tot+=1
            if all(u) and S:
                cnt[tuple(pow(S,-1,p)*x%p for x in w)]+=1
        assert F(tot-bad,tot)==(1-F(1,p**l))*(1-F(1,p))
        assert len(cnt)==p**(l-1) and len(set(cnt.values()))==1
        pairs+=tot

        # Direct norm values from F_p[t]/(t^2-b), not a synthetic norm table.
        b=next(i for i in range(2,p) if pow(i,(p-1)//2,p)==p-1)
        nv=[(x*x-b*y*y)%p for x,y in product(range(p),repeat=2)]
        counts=Counter(nv)
        assert counts[0]==1 and all(counts[c]==p+1 for c in range(1,p))
        z=0
        for v in product(nv,repeat=l):
            z+=sum(v)%p==0
        assert F(z,p**(2*l))==F(1,p)*(1+(p-1)*F(-1,p)**l)
        norms+=p**(2*l)
        checks+=2
    return checks,pairs,norms


if __name__=="__main__":
    print("PASS no-unit spectral fixture, signed covariance, hyperplane counts, local laws:",
          no_unit_fixture(), lattice_equiv(), distinct(), local())
