"""Independent direct expansion versus the cycle and top-digit assertions."""
from itertools import product
from math import comb, factorial, prod
from random import Random

rng = Random(2119)
panels = terms = targets = tight = chopped = 0

def witness_table(a, q, p):
    l = len(a)
    coeff = [[(-1)**j * comb(x,j) % p for j in range(x+1)] for x in a]
    seen = {}
    ways = 0
    for r in product(*(range(x+1) for x in a)):
        ways += 1
        x = tuple(a[j] + r[j-1] - r[j] for j in range(l))
        if not all(0 <= xj < q and 0 <= a[j-1]+a[j]-xj < q
                   for j,xj in enumerate(x)):
            continue
        w = 1
        for j in range(l):
            w = w*coeff[j][r[j]] % p
        old, oldr = seen.get(x, (0, r))
        seen[x] = (old+w, oldr)
    return seen, ways

for p, power in ((2,1),(2,2),(2,3),(3,1),(3,2),(5,1),(7,1)):
    q = p**power
    Q, U = q-1, q//p
    for l in range(3,8):
        if q**l <= 125:
            choices = list(product(range(q), repeat=l))
        else:
            choices = [tuple(rng.randrange(q) for _ in range(l)) for _ in range(15)]
        choices += [tuple([Q]*(l-1)+[0]),tuple([Q]*l)]
        for _ in range(5):
            s = [0]*l
            for j in range(Q):
                s[rng.randrange(l)] += 1
            choices.append(tuple(Q-x for x in s))
        for a in set(choices):
            seen, n = witness_table(a, q, p)
            panels += 1
            terms += n
            targets += len(seen)
            s = [Q-v for v in a]
            S = sum(s)
            if S <= Q:
                predicted = (factorial(Q)//prod(factorial(x) for x in s)
                             if S == Q else 0) % p
                tight += (S == Q)
            first = (seen if q == p else witness_table(tuple(v//U for v in a), p, p)[0])
            first_survives = any(v % p for v,_ in first.values())
            for val, r0 in seen.values():
                poly_sum = 0
                for u in range(q):
                    w = 1
                    for d, shift in zip(s, r0):
                        w = w * comb(d+(u+shift)%q, d) % p
                    poly_sum = (poly_sum + w) % p
                assert val % p == poly_sum, (p,q,a,r0,val,poly_sum)
                if S <= Q:
                    assert (val-predicted) % p == 0
                if val % p:
                    assert S >= Q and sum(d//U for d in s) >= p-1
                    assert first_survives
                    chopped += 1

print(f"raw directed cycle expansions: {panels} exponent panels; {terms} expanded term tuples; {targets} target coefficients")
print(f"integer-valued sum and Frobenius first digit: {tight} degree-boundary panels; {chopped} surviving targets checked")
