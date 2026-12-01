"""Exact occupation polynomial after the first two real CCZ banks."""
from fractions import Fraction
from itertools import combinations, product
from random import Random

if not __debug__:
    raise RuntimeError("Checks require ordinary Python mode")


def frozen_matchings(n):
    rng = Random(2026113000+n)
    for _ in range(200000):
        seen, bank = set(), []
        for _ in range(3):
            q = list(range(n))
            rng.shuffle(q)
            T = [tuple(q[i:i+3]) for i in range(0,n,3)]
            ed = {tuple(sorted(e)) for t in T for e in combinations(t,2)}
            if ed & seen:
                break
            seen |= ed
            bank.append(T)
        if len(bank) == 3:
            return bank
    raise ValueError("generator exhausted")


def occupation_polynomial(n, source, reflected):
    """Return exact probabilities of each source block excitation count."""
    m = n//3
    assert n == 3*m
    for bank in [source, reflected]:
        assert all(len(e)==3 for e in bank)
        assert sorted(i for e in bank for i in e) == list(range(n))
    A = [sum(1<<i for i in T) for T in source]
    B = [sum(1<<i for i in T) for T in reflected]
    unions = [0]
    for W in B:
        unions += [old | W for old in unions]
    KN = (16,4,2,1)
    U = [[KN[(J & S).bit_count()] for S in A] for J in unions]
    a = [(-2)**J.bit_count() for J in range(1<<m)]
    out = [0]*(m+1)
    for J,L in product(range(1<<m),repeat=2):
        pol = [a[J]*a[L]]
        for i,j,k in zip(U[J],U[L],U[J|L]):
            # Formal local factor is <J|P|L> + z<J|(I-P)|L>, times 256.
            q,c = i*j, 16*k-i*j
            new = [0]*(len(pol)+1)
            for qdeg,x in enumerate(pol):
                new[qdeg] += q*x
                new[qdeg+1] += c*x
            pol = new
        for k,v in enumerate(pol):
            out[k] += v
    assert min(out) >= 0 and sum(out) == 256**m
    return [Fraction(x,256**m) for x in out]


def independent_dense(n, source, reflected):
    """Only for small controls. Apply exact orthogonal reset blocks directly."""
    assert n <= 12
    A = [sum(1<<i for i in T) for T in source]
    B = [sum(1<<i for i in T) for T in reflected]
    v = []
    for z in range(1<<n):
        a = 1
        for T in A:
            k = (z & T).bit_count()
            a *= (3,1,-1,1)[k]
        for T in B:
            if z & T == T:
                a = -a
        v.append(a)
    for T in A:
        bases = [x for x in range(1<<n) if x & T == 0]
        local = [x for x in range(1<<n) if x & T == x]
        signs = [(-1)**x.bit_count() for x in local]
        for x in bases:
            s = sum(v[x|y]*h for y,h in zip(local,signs))
            for y,h in zip(local,signs):
                v[x|y] = 4*v[x|y]-h*s
    H = [0]*(n//3+1)
    for z,val in enumerate(v):
        H[sum(bool(z&T) for T in A)] += val*val
    return [Fraction(x,256**(n//3)) for x in H]


def verify():
    rng = Random(2026120102)
    checks = 0
    for n in [3,6,9,12]:
        for _ in range(12):
            M = []
            for _ in range(2):
                p = list(range(n))
                rng.shuffle(p)
                M.append([tuple(p[j:j+3]) for j in range(0,n,3)])
            assert occupation_polynomial(n,*M) == independent_dense(n,*M)
            checks += 1
    print("independent complete small exact occupancy checks:",checks)
    qmax = Fraction(1,1600)
    for n,d in [(15,16),(18,10)]:
        a,b,_ = frozen_matchings(n)
        p = occupation_polynomial(n,a,b)
        m = n//3
        D = 7**m
        q = p[-1]
        assert D > 2**(n-2)
        assert q > qmax
        assert q == {15:Fraction(12083175,1073741824),18:Fraction(333821457,68719476736)}[n]
        print(n,d,"exact spectrum:",list(map(str,p)))
        print("all excited sector size / full",D,2**n,"mass",q, "vs generic .05 loss budget",qmax)
    print("No complete frozen state, readout, or contracted suffix evaluated.")


if __name__ == "__main__":
    verify()
