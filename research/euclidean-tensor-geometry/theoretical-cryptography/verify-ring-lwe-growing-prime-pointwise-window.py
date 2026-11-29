#!/usr/bin/env python3
"""Generated arithmetic checks for the split factors, theta-sector weights, and stable shapes."""
from fractions import Fraction as F
from itertools import product
from math import prod
from random import Random
from collections import defaultdict
from sympy import Matrix, Poly, factor_list, primerange, symbols
from sympy.matrices.normalforms import hermite_normal_form
from sympy.utilities.exceptions import SymPyDeprecationWarning
import warnings
warnings.filterwarnings("ignore",category=SymPyDeprecationWarning)

x=symbols("x")
rng=Random(2024116)


def valuation2(v):
    return (v&-v).bit_length()-1


def order(q,n):
    f=1
    while pow(q,f,2*n)!=1:
        f*=2
    return f


def factors(q,n):
    return tuple(tuple(int(P.nth(i))%q for i in range(P.degree()+1))
                 for P,r in factor_list(Poly(x**n+1,x,modulus=q))[1]
                 for _ in range(r))


def sub(A,h):
    return tuple(A[i//h] if i%h==0 else 0 for i in range((len(A)-1)*h+1))


def divrem(a,b,q):
    a=list(a)
    f=len(b)-1
    for s in range(len(a)-1,f-1,-1):
        c=a[s]
        if c:
            for j in range(f+1):
                a[s-f+j]=(a[s-f+j]-c*b[j])%q
    return a[:f]


def mul(a,b,q,n):
    c=[0]*n
    for i,u in enumerate(a):
        for j,v in enumerate(b):
            k=i+j
            c[k%n] += u*v*(1 if k<n else -1)
    return tuple(w%q for w in c)


cases=0
for q0 in primerange(3,1000):
    q=int(q0)
    for n in (1,2,4,8,16,64,1024,4096):
        n0=min(n,2**(valuation2(q*q-1)-1))
        f=order(q,n)
        assert n0<=q+1 and f==order(q,n0)*(n//n0)
        assert n//f<=q+1 and pow(q,f,2*n)==1
        cases+=1
factorcases=0
for q in (3,5,7,11,17,31,97):
    for n in (4,8,16,32):
        n0=min(n,2**(valuation2(q*q-1)-1))
        assert set(factors(q,n))=={sub(A,n//n0) for A in factors(q,n0)}
        factorcases+=len(factors(q,n))
print('PASS order doubling and factor substitution:',cases,factorcases)


def mask(v,P,q):
    return sum(1<<r for r,A in enumerate(P) if not any(divrem(v,A,q)))


def exact_sectors(q,n):
    P=factors(q,n)
    f=len(P[0])-1
    g=len(P)
    Q=q**f
    shapes=defaultdict(int)
    words=list(product(range(q),repeat=n))
    w=[q*q-min(j,q-j)**2 for j in range(q)]
    z=w[0]**n
    for v in words:
        shapes[mask(v,P,q)]+=prod(w[k] for k in v)
    checked=0
    for ell in (2,3):
        direct=F(0)
        for choices in product(shapes,repeat=ell):
            C=(1<<g)-1
            for x0 in choices:
                C &= x0
            direct += F(prod(shapes[M] for M in choices),Q**(g-C.bit_count()))
            checked+=1
        direct=direct/z**ell-1
        expanded=F(0)
        for A in range(1<<g):
            W=sum(v for M,v in shapes.items() if M&A==A)
            expanded += F((Q-1)**A.bit_count(),q**n)*(F(W,z)**ell-1)
            checked+=1
        assert direct==expanded
        # Compute expected kernel size directly by summing over input values.
        count=defaultdict(int)
        for v in words:
            count[mask(v,P,q).bit_count()]+=1
        e=sum(F(c,Q**((g-r)*ell)) for r,c in count.items())
        assert e==(1+F(Q-1,Q**ell))**g
    # Explicit uniform-row fibers independently test the slot expansion.
    if q**n<=100:
        M={(a,v):mul(a,v,q,n) for a in words for v in words}
        zero=(0,)*n
        for k in range(12):
            v,w=rng.choices(words,k=2)
            pairs=sum(all((x0+y0)%q==0 for x0,y0 in zip(M[a,v],M[b,w]))
                      for a,b in product(words,repeat=2))
            assert F(pairs,len(words)**2)==F(1,Q**(g-(mask(v,P,q)&mask(w,P,q)).bit_count()))
            checked+=1
    return checked

print('PASS exact CRT theta-sector and random-kernel identities:',
      sum(exact_sectors(q,n) for q,n in ((3,2),(5,2),(3,4),(5,4),(7,4),(17,4))))


def stable_fixtures(q,n):
    P=factors(q,n)
    f=len(P[0])-1
    Q=q**f
    J=Matrix(n,n,lambda i,j: int(i==j+1)-int(i==0 and j==n-1))
    I=q*Matrix.eye(n)
    count=0
    for T in range(1<<len(P)):
        A=Poly(1,x,modulus=q)
        for k,p in enumerate(P):
            if T>>k&1:
                A*=Poly(sum(t*x**i for i,t in enumerate(p)),x,modulus=q)
        a=Matrix([int(A.nth(i)-A.nth(i+n)) for i in range(n)])
        H=hermite_normal_form(I.row_join(Matrix.hstack(*(J**j*a for j in range(n)))))
        det=Q**T.bit_count()
        assert H.det()==det
        assert all(w.q==1 for w in H.inv()*J*H)
        Hd=H.inv().T
        assert all(w.q==1 for w in Hd.inv()*J*Hd)
        for basis, de in ((H,F(det)),(Hd,F(1,det))):
            for r in range(1,n):
                for k in range(12):
                    D=Matrix(n,r,lambda a,b:rng.randrange(-2,3))
                    U=basis*D
                    G=(U.T*U).det()
                    if G:
                        assert F(G)**n>=de**(2*r)
                        count+=1
    return count

print('PASS ideal determinant, primal/dual rotation, sampled sublattice volumes:',
      sum(stable_fixtures(q,n) for q,n in ((3,2),(5,2),(3,4),(5,4),(17,4))))
