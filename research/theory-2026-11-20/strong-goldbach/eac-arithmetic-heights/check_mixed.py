#!/usr/bin/env python3
"""Exact controls for MovingHalf and Simultaneous. No use of abc."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb, factorial, gcd, prod

from finite import odd_primes, require


# Bozek, arXiv:1909.09900, Table 1. EAC vertex and directed edge counts.
TABLE = {128: (8, 15), 1718: (28, 64), 1862: (21, 48),
         1928: (14, 35), 2200: (2, 2), 6142: (10, 27)}


def factors(value):
    """Trial division, used only for values <= 6142."""
    result = {}
    d = 2
    while d*d <= value:
        if value % d == 0:
            result[d] = 0
            while value % d == 0:
                value //= d
                result[d] += 1
        d += 1
    if value > 1:
        result[value] = 1
    return result


def components(graph):
    """Iterative Kosaraju, including isolated vertices."""
    rev = {x: [] for x in graph}
    for x, edges in graph.items():
        for y in edges:
            rev[y].append(x)
    order, seen = [], set()
    for x in graph:
        if x in seen:
            continue
        seen.add(x)
        stack = [(x, iter(graph[x]))]
        while stack:
            u, children = stack[-1]
            v = next(children, None)
            if v is None:
                order.append(u)
                stack.pop()
            elif v not in seen:
                seen.add(v)
                stack.append((v, iter(graph[v])))
    seen.clear()
    for x in reversed(order):
        if x in seen:
            continue
        seen.add(x)
        todo, group = [x], {x}
        while todo:
            for v in rev[todo.pop()]:
                if v not in seen:
                    seen.add(v)
                    group.add(v)
                    todo.append(v)
        yield group


def det(matrix):
    """Fraction-free elimination on matrices with nonzero leading minors."""
    a = [row.copy() for row in matrix]
    old = 1
    for i in range(len(a)-1):
        pivot = a[i][i]
        require(pivot != 0, "zero minor")
        for r in range(i+1, len(a)):
            for c in range(i+1, len(a)):
                a[r][c], rest = divmod(pivot*a[r][c]-a[r][i]*a[i][c], old)
                require(rest == 0, "inexact Bareiss division")
        old = pivot
    return a[-1][-1]


def check_matrix(N, xs, rows):
    n = len(xs)
    ts = [(x-xs[0])//2 for x in xs]
    T = [[comb(t, j) for j in range(n)] for t in ts]
    delta = det(T)
    num = prod(v-u for u, v in combinations(ts, 2))
    den = prod(factorial(j) for j in range(n))
    require(delta > 0 and delta*den == num, (N, xs, "det"))
    power = comb(n, 2)
    require(delta*n**power <= (xs[-1]-xs[0])**power, "mean gap")
    levels = Counter()
    for x in xs:
        for q, a in rows[x].items():
            levels.update((q, j) for j in range(1, a+1))
    divisor = 1
    for (q, j), r in levels.items():
        m = q**j
        e = max(0, r-(n+m-1)//m)
        divisor *= q**comb(e+1, 2)
    require(delta % divisor == 0, (N, xs, "local excess"))
    return divisor > 1


def check_centers():
    tests = nontrivial = 0
    for N, counts in TABLE.items():
        primes = set(odd_primes(N-2))
        rows = {x: factors(N-x) for x in primes if gcd(x, N) == 1}
        for x, row in rows.items():
            require(x not in row and row.keys() <= rows.keys(), (N, x))
            require(prod(q**a for q, a in row.items()) == N-x, "row")
        eacs = [c for c in components(rows) if len(c) > 1 and all(
            rows[x].keys() <= c and sum(rows[x].values()) >= 2 for x in c)]
        require(len(eacs) == 1, (N, eacs))
        xs = sorted(eacs[0])
        require((len(xs), sum(len(rows[x]) for x in xs)) == counts, (N, xs))
        require(3*xs[-1] < N, (N, xs[-1]))
        pair = next((p, N-p) for p in sorted(primes) if N-p in primes)
        mixed = sum(len(rows[x]) >= 2 for x in xs)
        if N == 2200:
            require(xs == [3, 13] and {1097, 1103} <= primes, "closed pair")
        print(f"N={N}, k={len(xs)}, mixed={mixed}, prime pair={pair}")
        for s in range(1, len(xs)+1):
            P, outside = set(xs[:s]), set(xs[s:])
            smooth = [x for x in xs[:s] if rows[x].keys() <= P]
            require(len(smooth) >= 2*s-len(xs), "small rows")
            if outside:
                r = min(outside)
                for q in outside:
                    require(sum(q in rows[x] for x in P | {r}) <= 1, "collision")
            else:
                require(smooth == xs, "closure")
            for inputs in [xs[:s], smooth]:
                if len(inputs) >= 2:
                    nontrivial += check_matrix(N, inputs, rows)
                    tests += 1
    return tests, nontrivial


def check_exponents():
    """Theorem 4. Exponents in units of Q^(1/10), so N has exponent 200."""
    require(Fraction(4, 1001) < Fraction(1, 200), "height cutoff")
    # A spare unit of 0.1 absorbs all multiplicative constants here,
    # since Q > 10^100. The required lower bound has exponent -1.
    lower_r, near, B, N = 89, 140, 10, 200
    require(N-21 > 2*lower_r, "two rows in P and r")
    require(N-21 > 178, "two smooth rows")
    require(3*lower_r > N, "two outside factors at most")
    require(lower_r-2*B > 68 and N-68-lower_r == 43, "congruence")
    require(N-41 > 158 and 158+42 == N, "large z")
    require(lower_r-42 > B, "signed second comparison")
    require(2*(N-near)+B < near, "third target")
    # Each entry is an upper exponent for the radical and for the
    # relative difference. Cancel the common (c-1) in the adjusted pair.
    bounds = {
        "square completion": (2*B + N-lower_r, B-N),
        "congruence": (2*B+43, B-lower_r),
        "second smooth row adjusted": (3*B+22, near-N),
        "square at small source": (2*B+N//2, B-N),
        "adjusted M,K": (5*B, near-N),
        "short path": (4*B+2*(N-near), B-N),
        "intercept": (4*B+2*(N-near), B-N),
    }
    for name, (rad, difference) in bounds.items():
        require(rad+difference+1 < -1, name)
    require(3*(N-near) < N, "common divisor for three terminal rows")
    require(2 + 2*B + 3*B + B + 1 < N, "strict majority")
    return len(bounds)


def check_identities():
    # Exact rational substitutions. These are algebra tests, not prime models.
    cases = 0
    for N, p, y, r, d, v in product(
            (128, 1928, 6142), (3, 5, 7), (11, 13), (17, 19),
            (3, 5, 9), (3, 7, 11)):
        R = Fraction(N-p, v)
        require(v*(N-R)-(v-1)*(N-y) == p+(v-1)*y, "adjusted anchor")
        U = d*r*r+p-r
        require(4*d*U-(2*d*r-1)**2 == 4*d*p-1, "square")
        j = p+d*r
        m = v*j+y
        require(Fraction(m-p, r)-d*v == Fraction(v*p+y-p, r), "congruence")
        # Formula (9), also for empty and repeated lists.
        A = N-y
        for assigned in [(), (p,), (p, p), (p, 23)]:
            z = Fraction(N-r, d)
            targets = [Fraction(N-x, v) for x in assigned]
            w = (N-z)/prod(targets)
            M, K = A*v**len(assigned), w*A**len(assigned)
            E = prod(Fraction(N-x, A) for x in assigned)
            u = Fraction(r+(d-1)*y, (d-1)*A)
            require(M/K == A*E/(N-z), "first cancellation")
            require((d-1)*M/(d*K) == E/(1+u), "second cancellation")
            cases += 1
        X = (N-R)/d
        Y = (N-X)/v
        require(v*d*X == (v-1)*N+p, "path two")
        require(v*d*v*Y == (v*d-v+1)*N-p, "path three")
        Z = Fraction(N-y, d)
        require((d-1)*v*(N-R)-(v-1)*d*(N-Z) == (d-1)*p-(v-1)*y,
                "intercept")
    return cases


def check_small_grids():
    tests = nontrivial = 0
    for N in (32, 54, 104, 164):
        inputs = list(range(3, 25, 2))
        rows = {x: factors(N-x) for x in inputs}
        for n in range(2, 8):
            for xs in combinations(inputs, n):
                nontrivial += check_matrix(N, xs, rows)
                tests += 1
    return tests, nontrivial


def check_models():
    """Finite examples for CoprimeModels. Labels above the base may be composite."""
    P = [3, 5, 7, 11, 13, 19, 23, 47]
    divisors = [2203, 53, 599, 83, 5171, 163, 9767, 1061]
    trials = prod(odd_primes(37))
    # At k=16 we certify compositeness of every outside label.
    # The remaining examples check the raw equations and coprimality only.
    for m in [29, 2, 4, 4, 7]:
        F = prod(P)
        W = 25*F**(2*m)
        N = (W-1)//2
        V = [2*p+1 for p in P]
        R = [(W//v-1)//2 for v in V]
        require(N % 2 == 0 and min(R) > max(P), "ordered labels")
        require(all(gcd(x, y) == 1 for x, y in combinations(P+R, 2)), "gcd")
        require(all(gcd(x, N) == 1 and x % 2 and 3*x < N for x in P+R), "size")
        require(all(gcd(x, trials) == 1 for x in P[8:]+R), "small primes")
        for p, v, r in zip(P, V, R):
            rest = v
            for q in P:
                while rest % q == 0:
                    rest //= q
            require(rest == 1 and v > 1 and gcd(p, v) == 1, "cofactor")
            require(W % (v*F) == 0, "full alphabet in every outside row")
            require(N-p == v*r and N-r == p*(W//v), "formal rows")
        if len(P) == 8:
            require(F == 308393085 and N.bit_length() == 1640, "example")
            for d, r in zip(divisors, R):
                require(1 < d < r and r % d == 0, "composite outside integer")
        P.append((3*F*F-1)//2)
    print("coprime integer models PASS k=16,18,20,22,24")


if __name__ == "__main__":
    tests1, positive1 = check_centers()
    tests2, positive2 = check_small_grids()
    print(f"{tests1+tests2} matrices, {positive1+positive2} with excess divisor > 1")
    print(f"{check_identities()} cancellation cases, {check_exponents()} margins")
    check_models()
