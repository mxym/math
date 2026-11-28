"""Exact rational tests of the tensor-incidence rank and occupancy tilt."""
from fractions import Fraction as F
from itertools import product
from math import prod
from random import Random

def simple_basis(e,r):
    return (1,)+tuple(int(x==j) for x in e for j in range(1,r))

def rank(columns):
    pivots={}
    for v in columns:
        row=list(map(F,v))
        for i in range(len(row)):
            if not row[i]:
                continue
            if i in pivots:
                fac=row[i]
                row=[a-fac*b for a,b in zip(row,pivots[i])]
            else:
                pivots[i]=[x/row[i] for x in row]
                break
    return len(pivots)

def tensor_checks():
    rng=Random(18073)
    projection=patterns=levels=0
    for r,m in ((2,3),(3,3),(4,3),(2,4),(3,4),(2,5)):
        G=list(product(range(r),repeat=m))
        d=m*(r-1)+1; n=len(G)
        vectors=[simple_basis(e,r) for e in G]
        assert rank(vectors)==d
        P=[[1+sum(r*int(i==j)-1 for i,j in zip(e,f)) for f in G] for e in G]
        assert sum(P[i][i] for i in range(n))==n*d
        for i,j in product(range(n),repeat=2):
            assert P[i][j]==P[j][i]
            assert sum(P[i][l]*P[l][j] for l in range(n))==n*P[i][j]
            projection+=1
        if (r,m)==(2,3):
            examples=([j for j in range(n) if (h>>j)&1] for h in range(1<<n))
        else:
            examples=(rng.sample(range(n),rng.randrange(n+1)) for _ in range(90))
        for S in examples:
            q=rank(vectors[j] for j in S)
            assert (n-len(S))*d >= (d-q)*n
            assert n-len(S)>=r*(d-q)
            assert F(len(S),r)-q <= F(n,r)-d and len(S)-q<=n-d
            patterns+=1
        for _ in range(12):
            u=[rng.randrange(6) for e in G]
            u[-1]=max(u)
            basis=[]
            for i in sorted(range(n),key=lambda i:(-u[i],i!=n-1,i)):
                if rank(vectors[j] for j in basis+[i])>len(basis):
                    basis.append(i)
            assert basis[0]==n-1 and len(basis)==d
            for s in range(1,6):
                S=[j for j in range(n) if u[j]>=s]
                assert sum(u[j]>=s for j in basis)==rank(vectors[j] for j in S)
                levels+=1
    assert (projection,patterns,levels)==EXPECTED_TENSOR,(projection,patterns,levels)
    print("tensor projection entries / selected supports / nested rank levels:",projection,patterns,levels)

def occupancy_checks():
    checks=unequal=0
    for p,r,h in product((2,3,5,11),(2,3,4),(0,1,2,3)):
        for m in range(1,r+1):
            # Aggregate B=0 or B>0 has exactly these probabilities because
            # the geometric zero atom is 1-1/p, with no truncation.
            q0=(1-F(1,p))**m
            W=1+(r**h-1)*(1-q0)
            q_tilt=F(r**h)*(1-q0)/W
            assert W>0 and 0<q_tilt<1
            # The direct positive sum over binary occupancies gives the
            # same tilt and normalizer, including m<r cutoff shells.
            masses=[]
            for occupied in product((0,1),repeat=m):
                w=F(r**h if any(occupied) else 1)
                masses.append((any(occupied),w*prod(F(1,p) if x else 1-F(1,p) for x in occupied)))
            assert sum(w for _,w in masses)==W
            assert sum(w for found,w in masses if found)/W==q_tilt
            checks+=1
            unequal+=m<r
    assert (checks,unequal)==EXPECTED_OCCUPANCY,(checks,unequal)
    print("exact occupancy tilts / strict nested cutoffs:",checks,unequal)

EXPECTED_TENSOR=(12730,706,360)
EXPECTED_OCCUPANCY=(144,96)
if __name__=="__main__":
    tensor_checks()
    occupancy_checks()
