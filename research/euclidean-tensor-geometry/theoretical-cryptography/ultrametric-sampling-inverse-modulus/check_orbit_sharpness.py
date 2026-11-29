"""Independent collision witnesses from direct multiplicity-polynomial counts."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import permutations, product
from math import factorial, prod


def vectors(n,d):
    if n==1:
        yield (d,)
    else:
        for x in range(d+1):
            for y in vectors(n-1,d-x):
                yield (x,)+y


# Pattern keys: row bundles of zero-distance sites, then canonical
# hierarchy bottom-up on the threshold equivalence classes.
def pattern(M, occupancy):
    def walk(S):
        if len(S)==1:
            return (0, occupancy[S[0]])
        r = max(M[i][j] for i in S for j in S)
        children = []
        while S:
            root = S[0]
            kids = tuple(i for i in S if M[root][i] < r)
            S = tuple(i for i in S if i not in kids)
            children.append(walk(kids))
        return r, tuple(sorted(children))
    return walk(tuple(i for i,t in enumerate(occupancy) if t))


def hist(M,w,d):
    out=defaultdict(F)
    for v in vectors(len(w),d):
        out[pattern(M,v)] += factorial(d)*prod(w_i**k/factorial(k) for w_i,k in zip(w,v))
    return dict(out)


def equilateral(n):
    return tuple(tuple(int(i!=j) for j in range(n)) for i in range(n))


def cherries(c, extra):
    n=2*c+extra
    def at(i,j):
        if i==j:
            return 0
        if i//2==j//2 and i<2*c and j<2*c:
            return 1
        return 2 if i<2*c and j<2*c else 3
    return tuple(tuple(at(i,j) for j in range(n)) for i in range(n))


def profile(a,extra):
    return sum(((-i,i) for i in a),())+(0,)*extra


def find_mindeg(M, x, d):
    # Independent binomial expansion, with integer uniform baseline 1.
    # Values are coefficient vectors, not numerical evaluations of h.
    out = defaultdict(lambda:[0]*(d+1))
    w=len(x)
    for v in vectors(w,d):
        a = [1]
        for k,v_i in zip(v,x):
            for unused in range(k):
                b=a+[0]
                for j,z in enumerate(a):
                    b[j+1]+=v_i*z
                a=b
        count=factorial(d)//prod(factorial(k) for k in v)
        dest=out[pattern(M,v)]
        for j,z in enumerate(a):
            dest[j]+=count*z
    return dict(out)


moment_rows=0
for a,b in [((1,),(1,)),((3,3),(1,1,4)),((3,4,7),(1,1,6,6)),
            ((4,8,16,17),(1,2,10,14,18))]:
    n=len(a)
    if n==1:
        b=(1,1)
    w=tuple(F(v,sum(a)) for v in a)
    z=tuple(F(v,sum(b)) for v in b)
    for d in range(1,n+1):
        A,B=hist(equilateral(n),w,d),hist(equilateral(len(b)),z,d)
        assert A==B
        moment_rows+=len(A)
    assert hist(equilateral(n),w,n+1)!=hist(equilateral(len(b)),z,n+1)

polypanels=0
poly_rows=0
perturbations=0
for a,b in [((1,8),(4,7)),((1,11,12),(4,9,13))]:
    c=len(a)
    assert all(sum(t**(2*j) for t in a)==sum(t**(2*j) for t in b)
               for j in range(c))
    assert sum(t**(2*c) for t in a) != sum(t**(2*c) for t in b)
    for extra in (0,1):
        n=2*c+extra
        M=cherries(c,extra)
        x,y=profile(a,extra),profile(b,extra)
        automorphisms=[]
        for order in permutations(range(c)):
            for flips in product(range(2),repeat=c):
                p=tuple(2*order[j//2]+((j+flips[j//2])%2) for j in range(2*c))
                automorphisms.append(p+tuple(range(2*c,n)))
        margin=min(max(abs(x[i]-y[p[i]]) for i in range(n)) for p in automorphisms)
        assert margin>0
        assert all(all(M[i][j]==M[p[i]][p[j]] for i in range(n) for j in range(n))
                   for p in automorphisms)
        for d in range(1,n+1):
            A,B=find_mindeg(M,x,d),find_mindeg(M,y,d)
            assert set(A)==set(B)
            assert all(A[k][:2*c]==B[k][:2*c] for k in A)
            if d<2*c:
                assert A==B
            else:
                assert any(A[k][2*c]!=B[k][2*c] for k in A)
            poly_rows+=len(A)
            polypanels+=1
        for bignum in (499,997,1999):
            w=[(F(1)+F(z,bignum))/n for z in x]
            z=[(F(1)+F(v,bignum))/n for v in y]
            assert sum(w)==sum(z)==1
            assert min(max(abs(w[i]-z[p[i]]) for i in range(n)) for p in automorphisms)==F(margin,bignum*n)
            assert hist(M,w,2*c-1)==hist(M,z,2*c-1)
            assert hist(M,w,2*c)!=hist(M,z,2*c)
            perturbations+=1
print('Uncapped exact moment tables / common unlabelled rows:',4,moment_rows)
print('Polynomial sharpness panels / coefficient vectors / positive rational comparisons:',
      polypanels,poly_rows,perturbations)
