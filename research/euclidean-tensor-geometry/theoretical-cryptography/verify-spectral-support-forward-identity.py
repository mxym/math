"""Exact finite fixtures for the supplied-forward-law theorem; no external inputs."""
from itertools import product, combinations
from math import prod, gcd
from fractions import Fraction as F
from random import Random

MOD = {
    2: (1, 1), 3: (1, 1, 1), 4: (1, 0, 1),
    6: (1, -1, 1), 8: (1, 0, 0, 0, 1),
    9: (1, 0, 0, 1, 0, 0, 1), 12: (1, 0, -1, 0, 1),
    18: (1, 0, 0, -1, 0, 0, 1),
    24: (1, 0, 0, 0, -1, 0, 0, 0, 1),
}

def rem(a, q):
    m = MOD[q]
    n = len(m) - 1
    a = list(a) + [0] * n
    for i in range(len(a) - 1, n - 1, -1):
        c = a[i]
        if c:
            for t in range(n):
                a[i - n + t] -= c * m[t]
    return tuple(a[:n])

def mul(a, b, q):
    acc = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            acc[i + j] += x * y
    return rem(acc, q)

def scalar_hat(w, k, q):
    a = [0] * q
    for i, x in enumerate(w):
        a[i * k % q] += x
    return rem(a, q)

def val(ms, h, x, q):
    return sum(w * y * (q // m) for m, w, y in zip(ms, h, x)) % q

def image(ms, h, t):
    return tuple(x * t % m for m, x in zip(ms, h))

def add(ms, h, g):
    return tuple((x + y) % m for x, y, m in zip(h, g, ms))

def group(ms):
    return product(*(range(m) for m in ms))

def zero(ms):
    return (0,) * len(ms)

def test_group(ms, U, q):
    U = set(U)
    W = {tuple((a - b) % m for a, b, m in zip(x, y, ms))
         for x in U for y in U if x != y}
    S = {zero(ms)}
    while W:
        h = []
        for j in range(len(ms)):
            def score(z):
                k = h + [z]
                out = F(0)
                for w in W:
                    a = val(ms, w, k, q)
                    div = gcd(q, *(w[i] * (q // ms[i])
                                   for i in range(j + 1, len(ms))))
                    if a % div == 0:
                        out += F(div, q)
                return out
            h.append(min(range(ms[j]), key=score))
        h = tuple(h)
        new = {w for w in W if val(ms, w, h, q) == 0}
        assert 2 * len(new) <= len(W)
        W = new
        S = {add(ms, x, image(ms, h, j))
              for x in S for j in range(q)}
    assert len({tuple(val(ms, u, z, q) for z in sorted(S))
                for u in U}) == len(U)
    return S

def primes(n):
    return [p for p in range(2, n + 1)
            if all(p % d for d in range(2, int(p**0.5) + 1))]

def probes(ms, U, q):
    S = test_group(ms, U, q)
    bound = 2 * (len(MOD[q]) - 1)**2
    for p in primes(bound):
        s, pp = 0, p
        while pp <= bound:
            s += 1
            pp *= p
        v = 1
        while q % (v*p) == 0:
            v *= p
        L = v*s
        pl = tuple(gcd(m, v) for m in ms)
        cp = tuple(m // z for m, z in zip(ms, pl))
        Up = {tuple(z % h for z, h in zip(u, cp)) for u in U}
        small = test_group(cp, Up, q // v)
        for j in range(min(L - 1, len(ms)) + 1):
            for J in combinations(range(len(ms)), j):
                for z in product(*(range(1, pl[k]) for k in J)):
                    a = dict(zip(J, z))
                    for y in small:
                        S.add(tuple((cc*a.get(k, 0) + b*yy) % m
                                    for k, (cc, b, yy, m)
                                    in enumerate(zip(cp, pl, y, ms))))
    return S

def U_for(ms, q, ls):
    return {zero(ms)} | {image(ms, h, t)
                         for h, _ in ls for t in range(q)}

def law(ms, ls):
    out = {zero(ms): 1}
    d = 1
    for h, w in ls:
        new = {}
        for x, b in out.items():
            for j, a in enumerate(w):
                y = add(ms, x, image(ms, h, j))
                new[y] = new.get(y, 0) + a*b
        out = new
        d *= sum(w)
    return out, d

def fp(ms, ls, x, q):
    a = rem([1], q)
    d = 1
    for h, w in ls:
        a = mul(a, scalar_hat(w, val(ms, h, x, q), q), q)
        d *= sum(w)
    return a, d

def phase_sampling():
    rng = Random(117)
    n = 16
    ms = (2,)*n
    U = {
        tuple(int(i == j) for i in range(n)) for j in range(n)}
    U.add(zero(ms))
    small = test_group(ms, U, 2)
    assert len(small) < 2**n
    w = next(w for w in group(ms) if w != zero(ms)
             and all(val(ms, w, x, 2) == 0 for x in small))
    # Identity on the first sample holds for a product of one-coordinate
    # signs, yet differs on a single-coordinate phase probe.
    assert any(val(ms, w, x, 2) for x in probes(ms, U, 2))
    checked = 0
    for q, ms in ((2, (2,)*5), (4, (4, 4, 2)), (6, (2, 3, 6)),
                  (8, (2, 4, 8)), (9, (3, 3, 9)), (12, (2, 3, 12))):
        for _ in range(26):
            h0 = tuple(rng.randrange(m) for m in ms)
            hs = [h0, h0] + [tuple(rng.randrange(m) for m in ms)
                             for _ in range(2)]
            weights = [tuple(rng.randrange(1, 7) for _ in range(q)) for h in hs]
            if not all(all(any(scalar_hat(w, k, q)) for k in range(q))
                       for w in weights):
                continue
            lhs = list(zip(hs, weights))
            merge = [sum(weights[0][i]*weights[1][(j-i) % q] for i in range(q))
                     for j in range(q)]
            rhs = [(h0, merge)] + lhs[2:]
            if checked % 2:
                rhs[-1] = rhs[-1][0], rhs[-1][1][1:] + rhs[-1][1][:1]
            a, b = law(ms, lhs), law(ms, rhs)
            actual = all(a[0].get(z, 0)*b[1] == b[0].get(z, 0)*a[1]
                         for z in group(ms))
            S = probes(ms, U_for(ms, q, lhs + rhs), q)
            def equal(z):
                (x, d), (y, e) = fp(ms, lhs, z, q), fp(ms, rhs, z, q)
                return all(i*e == j*d for i, j in zip(x, y))
            assert actual == all(equal(z) for z in S)
            checked += 1
    return len(small), checked

def hole_prime_power():
    count = 0
    for p, e in ((2, 2), (2, 3), (3, 2), (2, 4), (3, 3), (5, 2)):
        q = p**e
        def A(x):
            return x % q == 0 or x % p != 0
        if q in MOD:
            weights = [2]*q
            weights[0] += 1
            weights[p**(e-1)] -= 1
            assert all(bool(any(scalar_hat(weights, t, q))) == A(t)
                       for t in range(q))
        def boolean(t, x):
            return (A(p**(e-1)*x+t)
                    and all(A(x-j*t) for j in range(p))
                    and all(A(x-j*t+p*t) for j in range(2, p)))
        for t in range(q):
            if A(t):
                for x in range(q):
                    assert boolean(t, x) == (x in (0, t))
                    count += 1
        for z in range(q):
            assert (A(z) and A(p**(e-1)*z)) == (z == 0)
            count += 1
        for t in range(1, q):
            if A(t):
                for bits in product(range(2), repeat=3):
                    x = (sum(bits)-1)*t
                    assert (A(x) and A(p**(e-1)*x)) == (sum(bits) == 1)
                    count += 1
    return count

def hole_mixed():
    count = 0
    for p, r, q in ((3, 2, 6), (3, 2, 12), (3, 2, 18), (3, 2, 24)):
        weights = [2]*q
        for j, c in ((0, 1), (r, -1), (p, -1), (p+r, 1)):
            weights[j] += c
        for x, y in product(range(p), range(r)):
            h = (q//p)*x + (q//r)*y
            assert bool(any(scalar_hat(weights, h, q))) == (bool(x)==bool(y))
            count += 1
        for edges in (((0, 1), (1, 2), (2, 3)),
                      tuple(combinations(range(4), 2))):
            for t, colors in product(range(r), product(range(p), repeat=3)):
                c = (0,)+colors
                good = all(any(scalar_hat(weights, (q//p)*(c[i]-c[j])
                                          +(q//r)*t, q))
                           for i, j in edges)
                actual = ((not t and not any(colors))
                          or (bool(t) and all(c[i]!=c[j] for i,j in edges)))
                assert good == actual
                count += 1
    return count

def phase_degree():
    rows = 0
    for p, v, s in ((2, 1, 2), (2, 2, 1), (2, 2, 3),
                    (3, 1, 2), (3, 2, 2), (5, 1, 2)):
        n = p**v
        for j in range(n):
            a = [int(k == j) for k in range(n)]
            for _ in range(n*s):
                a = [(a[(k+1)%n]-a[k]) % p**s for k in range(n)]
            assert not any(a)
            rows += 1
    return rows

def rigid_cancellation():
    for c in (F(1, 10), F(2, 125)):
        rho = [1+F(a+b, 5)+c*a*b for a,b in product((-1,1),(-1,-1,2))]
        assert min(rho)>0 and sum(rho)==6 and c!=F(1,25)
    assert F(1,10)*F(2,125) == F(1,25)**2
    for n in (10, 20, 40, 100):
        e = F(1,n)
        p = {(0,0):1-e,(1,1):e}
        v = sum(abs(p.get((j,k),0)-(e if j else 1-e)*(e if k else 1-e))
                for j,k in product((0,1),repeat=2))/2
        assert v==2*e*(1-e)
    return 6


def fourary_end_to_end():
    q = 4
    ms = (4,)*5
    w = (3, 2, 1, 2)
    ret = 0
    for clauses in [((1, 2, 3),), tuple(combinations(range(1, 5), 3))]:
        hs = [(1, 0, 0, 0, 0)]
        for i in range(1, 5):
            for a, b in ((1, 2), (0, 1), (-1, 1)):
                h = [0]*5
                h[0], h[i] = a, b
                hs.append(tuple(h))
        for C in clauses:
            h = tuple(-1 if j == 0 else int(j in C) for j in range(5))
            hs += [h, tuple(2*x for x in h)]
        actual, N = law(ms, [(h, w) for h in hs])
        L = {u: 0 for u in range(4)}
        R = {v: 0 for v in group(ms[1:])}
        for a, z in actual.items():
            L[a[0]] += z
            R[a[1:]] += z
        assert set(L.values())=={N//4} and set(R.values())=={N//4**4}
        ans = all(v*4**5==N for v in actual.values()) and len(actual)==4**5
        assert ans == (len(clauses)>1)
        ret += len(actual)
    return ret

def subgroup_lift_law():
    q = 4
    ms = (4, 4)
    w = (3, 1, 3, 1)  # Haar on the size-two kernel after quotient sampling
    V = ((1, 1), w)
    R = ((0, 1), (7, 2, 1, 1))
    f = [(0,0),(0,2),(2,0),(2,2)]
    rows = 0
    for lhs, W in (([V,R], [(0,0),(2,2)]),
                   ([V,R,((0,1),w)], f)):
        a, N = law(ms, lhs)
        for t in group(ms):
            for b in W:
                assert a.get(t,0)==a.get(add(ms,t,b),0)
                rows += 1
            p = any(fp(ms,lhs,t,q)[0])
            assert p == all(val(ms,t,b,q)==0 for b in W)
    return rows

print("PASS phase subgroup/forward laws, prime-power and CRT masks, phase degrees, cancellation:",
      phase_sampling(), hole_prime_power(), hole_mixed(), phase_degree(),
      rigid_cancellation(), fourary_end_to_end(), subgroup_lift_law())
