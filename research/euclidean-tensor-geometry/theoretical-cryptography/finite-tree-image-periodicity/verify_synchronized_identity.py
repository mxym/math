"""Exact synchronized-lift and compact scalar identity pressure tests."""
from fractions import Fraction as Q
from itertools import product
import random

def mm(A,B):
    return tuple(tuple(sum(a*b for a,b in zip(r,c) if a and b) for c in zip(*B)) for r in A)
def eye(d):
    return tuple(tuple(int(i==j) for j in range(d)) for i in range(d))
def powmat(A,m):
    P=eye(len(A))
    for _ in range(m):
        P=mm(P,A)
    return P
def lift_entry(A,I,J):
    c=1
    for i,j in zip(I,J):
        if i==0 or j==0:
            c*=int(i==j)
        else:
            c*=A[i-1][j-1]
    return c

rng=random.Random(930012)
pair_checks=0; contracted=0; context_panels=0
for _ in range(120):
    # Past sides in different actual positions share each context across all copies.
    E=[tuple(tuple(Q(rng.randrange(-3,4),rng.randrange(1,4)) for j in range(2)) for i in range(2))
       for k in range(rng.randrange(1,5))]
    A=eye(2)
    for M in E: A=mm(M,A)
    for m in (2,3):
        inds=list(product(range(3),repeat=m))
        ids={I:i for i,I in enumerate(inds)}
        # Compose the lifted elementary operators, not independently sampled copies.
        H=eye(len(inds))
        for M in E:
            # sparse lifting of 1+M
            B=tuple(tuple(lift_entry(M,I,J) for J in inds) for I in inds)
            H=mm(B,H)
        for I,J in product(inds,repeat=2):
            assert H[ids[I]][ids[J]]==lift_entry(A,I,J)
            pair_checks+=1
        for j in range(1,m+1):
            P=powmat(A,j)
            for u,v in product((1,2),repeat=2):
                x=0
                for inds0 in product((1,2),repeat=j-1):
                    a=(u,*inds0)+(0,)*(m-j)
                    b=(*inds0,v)+(0,)*(m-j)
                    x+=H[ids[a]][ids[b]]
                assert x==P[u-1][v-1]
                contracted+=1
        context_panels+=1

def basis(xs):
    B={}
    ret=[]
    for z0 in xs:
        z=list(map(Q,z0))
        for i,v0 in enumerate(z):
            if not z[i]: continue
            if i not in B:
                B[i]=tuple(v/z[i] for v in z)
                ret.append(tuple(z0))
                break
            a=z[i]
            z=[u-a*v for u,v in zip(z,B[i])]
    return ret
def moment(x):
    return tuple(x**i for i in range(4))
def pointmul(a,b):
    return tuple(x*y for x,y in zip(a,b))
def scalar_test(a,b,S):
    # Four coordinate quotient of the tensor cube on real scalar sides,
    # with ranks tracked by basis subsets of genuine moment tuples.
    if not any(S):
        return True
    B=basis(map(moment,S))
    while True:
        new=basis(B+[pointmul(moment(a),x) for x in B]+
            [pointmul(moment(b),pointmul(x,y)) for x,y in product(B,repeat=2)])
        if len(new)==len(B): break
        B=new
    elementary=[moment(a)]+[pointmul(moment(b),x) for x in B]
    C=[moment(1)]
    while True:
        X=basis(C+[pointmul(x,y) for x,y in product(elementary,C)])
        if len(X)==len(C): break
        C=X
    return all(x[3]==x[1] for x in C)
values=list(map(Q,(-2,-1,0,1,2)))+[Q(1,2),Q(-1,2),Q(2,3)]
scalar=0; yes=0
for a,b in product(values,repeat=2):
    for S in ((0,0),(0,1),(-1,1),(2,-2),(1,2),(Q(-1,2),Q(1,2)),(Q(3,2),Q(3,2))):
        predicted=not any(S) or (a in (-1,0,1) and all(b*x in (-1,0,1) for x in S))
        actual=scalar_test(a,b,S)
        assert actual==predicted
        scalar+=1
        yes+=actual
print("synchronized lift panels:",context_panels,"; tensor entries:",pair_checks,"; exact contractions:",contracted)
print("scalar identity span closures:",scalar,"; finite-image cases:",yes)
