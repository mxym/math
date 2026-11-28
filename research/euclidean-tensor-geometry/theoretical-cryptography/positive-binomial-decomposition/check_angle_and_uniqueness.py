"""Independent uniqueness and exact root multiplicity controls."""
from collections import defaultdict
from itertools import combinations_with_replacement
from fractions import Fraction as F

def product1(factors):
    P={0:F(1)}
    for k,a in factors:
        u=defaultdict(F,P)
        for i,z in P.items():u[i+k]+=a*z
        P=dict(u)
    return tuple(sorted(P.items()))

def squarefree_cycle(k):
    # x^k+1 has primitive roots of order d exactly when d divides 2k but not k.
    return {d for d in range(1,2*k+1) if 2*k%d==0 and k%d}

def main():
    opts=[(k,a) for k in range(1,6) for a in (F(1),F(2),F(3,2))];products={};colliding_sums=0
    for m in range(5):
        for f in combinations_with_replacement(opts,m):
            v=product1(f)
            assert v not in products or products[v]==f
            products[v]=f
            colliding_sums+=len(v)<2**m
    tests=0
    for k in range(1,61):
        for m in range(1,61):
            assert (2*k in squarefree_cycle(m))==(m%k==0 and (m//k)%2==1)
            assert (m>=k or 2*k not in squarefree_cycle(m))
            tests+=1
    # Irrational individual odds whose sum and product are rational:
    # reciprocal roots of z^2+3z+1 are negative and distinct; irreducible over Q.
    for a,b in ((3,1),(5,2),(7,3),(8,1)):
        disc=a*a-4*b
        assert disc>0 and all(i*i!=disc for i in range(1,a+1))
    print("exact products / coefficient-collision cases / primitive-angle pairs:",
          len(products),colliding_sums,tests)
main()
