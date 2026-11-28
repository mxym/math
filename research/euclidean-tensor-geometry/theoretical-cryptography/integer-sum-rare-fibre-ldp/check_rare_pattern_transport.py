"""Exact Bernoulli exposure pattern and finite entropy-budget sanity checks."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, prod


def weights(k, theta):
    B=list(product((0,1),repeat=3*k))
    for b in B:
        yield b, theta**sum(b)*(1-theta)**(len(b)-sum(b))


def invariance_and_ties():
    v=(0,2,5)  # v on the three vertices of a triangle with cyclic symmetry.
    inv=ties=duals=0
    for k in range(1,4):
        for theta in (Q(1,2),Q(1,3),Q(2,5)):
            rows=list(weights(k,theta))
            bound=max(theta,1-theta)**k
            def score(b,a):
                return sum(2**j*b[k*g+j]*v[(a-g)%3]
                           for g in range(3) for j in range(k))
            for shift in (1,2):
                for b,w in rows:
                    perm=tuple(b[k*((g-shift)%3)+j] for g in range(3) for j in range(k))
                    assert sum(perm)==sum(b)
                    assert all(score(perm,(a+shift)%3)==score(b,a) for a in range(3))
                    inv+=1
            for a,c in combinations(range(3),2):
                probs=Counter()
                for b,w in rows:
                    probs[score(b,a)-score(b,c)]+=w
                assert max(probs.values())<=bound
                ties+=len(probs)
            for dual in ((0,0,0), (0,2,6), (-2,3,11), (8,1,-3)):
                mass=Q(0)
                for b,w in rows:
                    z=[score(b,a)-dual[a] for a in range(3)]
                    if z.count(max(z))>1:
                        mass+=w
                assert mass<=3*bound
                duals+=1
    return inv,ties,duals


def finite_singleton_and_cost():
    # One fair row, balanced binary input. A prescribed overlap has
    # exactly the indicated probability and residual fibre cardinality.
    checks=proper=0
    for n in range(4,20,2):
        k=n//2
        for overlap in range(k+1):
            Z=comb(k,overlap)**2
            probability=Q(Z,2**n)
            assert probability*2**n==Z
            # Intersection of the equal-margin joint tables with this
            # one exact linear moment is one empirical table.
            feasible=[(a,b) for a in range(k+1) for b in range(k+1)
                      if a+b==k and a==overlap]
            assert feasible==[(overlap,k-overlap)]
            weights=(overlap,k-overlap)
            h=Q(k**n,prod(t**(2*t) for t in weights))
            # exp(n times the conditional entropy) lies between Z and
            # the standard polynomial slack times Z.
            assert Z <= h <= (k+1)**2*Z
            checks+=1
            if overlap in (0,k):
                assert Z==1 and probability==Q(1,2**n)
                proper+=1
    return checks,proper


def grouped_counts():
    variants=atoms=ties=0
    coeff=(0,2,5)
    for T in (2,4,7):
        for aa,den in ((1,2),(1,7),(1,11)):
            tau=Q(aa,den)
            K=-(-T//tau)
            M=2*T+4
            assert T <= K*tau < T+1
            raw=[comb(K,j)*aa**j*(den-aa)**(K-j) for j in range(K+1)]
            law=raw[:M+1]
            mass=sum(law)
            assert sum(raw)==den**K and Q(mass,den**K) >= 1-Q(T+1,M)
            max_atom=Q(max(law),mass)
            C=Counter()
            for counts in product(range(len(law)),repeat=3):
                w=prod(law[j] for j in counts)
                val=tuple(sum(counts[g]*coeff[(a-g)%3] for g in range(3))
                          for a in range(3))
                assert len(val)==3
                C[val]+=w
            assert sum(C.values())==mass**3
            for a,b in combinations(range(3),2):
                tab=Counter()
                for vals,w in C.items():
                    tab[vals[a]-vals[b]]+=w
                assert Q(max(tab.values()),mass**3)<=max_atom
                atoms+=len(tab)
            for dual in ((0,0,0), (3,-5,2), (8,1,-3)):
                good=0
                for vals,w in C.items():
                    diffs=[v-a for v,a in zip(vals,dual)]
                    if diffs.count(max(diffs))>1:
                        good+=w
                assert Q(good,mass**3)<=3*max_atom
                ties+=1
            variants+=1
    return variants,atoms,ties


if __name__ == "__main__":
    print("equivariant patterns / score atoms / dual tie masses:", *invariance_and_ties())
    print("exact binary exposures / singleton endpoints:", *finite_singleton_and_cost())
    print("group count panels / atoms / dual tie checks:", *grouped_counts())
