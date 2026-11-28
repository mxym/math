#!/usr/bin/env python3
"""Check a nontrivial coset bank and full correction as exact binary words."""
from itertools import product
from random import Random


def obs(locations):
    return len(locations), sum(locations)


# v_j=(1,j), S=T^5. Colours {0,3} and {1,2} have equal contributions;
# U(k,s)=(2k,3k+2s), and wide coefficients are 0,1,2.
r0, m, q, ell = 400, 5, 20, 240
g = ({0, 3}, {1, 2})
assert obs(g[0]) == obs(g[1])
R = r0+m*ell
assert r0 % q == 0


def bank(k, s):
    b1 = s % q
    b0 = (k-b1) % q
    slots = {q*j for j in range(b0)} | {1+q*j for j in range(b1)}
    assert all(j < r0 for j in slots)
    return slots


for k, s in product(range(q), repeat=2):
    a, b = obs(bank(k, s))
    assert (a % q, b % q) == (k, s)


def wide(k, s):
    # For each remaining cardinality, compare the leftmost/rightmost
    # capacities. Successively fixing a digit constructs an exact word.
    out = []
    for j in range(ell):
        for a in range(3):
            K, S = k-a, s-j*a
            if not 0 <= K <= 2*(ell-j-1):
                continue
            t, b = divmod(K, 2)
            ramp = t*(t-1)+t*b
            if (j+1)*K+ramp <= S <= (ell-1)*K-ramp:
                out.append(a)
                k, s = K, S
                break
        else:
            raise AssertionError((j, k, s))
    assert (k, s) == (0, 0)
    return out


def emit(a):
    return {r0+m*j+t for j, count in enumerate(a) for colour in g[:count] for t in colour}


theta = obs(emit([1]*ell))
assert theta == (2*ell, (2*r0+3)*ell+10*ell*(ell-1)//2)
rng = Random(77741)
nontriv = 0
for fixture in range(72):
    n = R+400+2*fixture
    # Half a unit at each of two even sites is integral in the observation.
    i = R + 2*rng.randrange(75)
    j = R + 2*rng.randrange(125, (n-R)//2)
    assert R <= i < j < n and (i+j) % 2 == 0
    k, s = 1, (i+j)//2
    other = {x for x in range(R+1, n, 21) if x not in {i, j}}
    a, b = obs(other)
    y = (theta[0]+a+k, theta[1]+b+s)
    # Round the two fractional sites to zero, leaving residual (k,s).
    pre = bank(k, s)
    p, t = obs(pre)
    v, w = k-p, s-t
    assert v % q == 0 and w % q == 0
    nontriv += (v, w) != (k, s)
    # Undo shift, U, and step. The divisibilities follow from q=20.
    assert v % 2 == 0
    dk = v//2
    assert (w-(2*r0+3)*dk) % 10 == 0
    ds = (w-(2*r0+3)*dk)//10
    reserv = emit(wide(ell+dk, ell*(ell-1)//2+ds))
    assert not pre & reserv and not reserv & other and not pre & other
    assert obs(pre | reserv | other) == y

print("exact finite coset bank: 400 residue pairs")
print(f"binary rounding-and-repair words: 72; nontrivial coset repairs: {nontriv}")
