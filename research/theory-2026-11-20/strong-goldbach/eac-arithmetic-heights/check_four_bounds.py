#!/usr/bin/env python3
"""Exact checks for selected steps in Theorems 12 to 14. No abc or limit oracle."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, prod
from pathlib import Path

from finite import require


def exponent_table():
    rows = []
    for e, alpha in product(range(3, 7), repeat=2):
        for beta in range(e):
            if 2*beta >= e or gcd(alpha, e-beta) > 1:
                continue
            w, E = F(e-beta, e*alpha), F(1, e)
            rho = 1-w-E
            if 2*rho > 1:
                continue
            D = 1-2*rho
            rows.append((e, alpha, beta, w, E, rho, D))
            require(3*rho > 1 and 2*rho+w > 1 and alpha*w > 1-rho, rows[-1])
            require(0 < D < min(w, E), rows[-1])
            require(w < E or 2*D < w or (e, alpha, beta, 2*D) == (4, 3, 0, w),
                    rows[-1])
            coincident = [(A, B) for A in range(alpha*2+1) for B in range(e+1)
                          if A*(e-beta)+alpha*B == alpha*e]
            require(coincident == [(0, e), (alpha, beta)], coincident)
    src = Path(__file__).with_name("FourTwoOutside.md").read_text()
    recorded = [tuple(F(x.strip().strip("$")) for x in line.split("|")[1:-1])
                for line in src.splitlines() if line.startswith(("| 3 ", "| 4 ", "| 5 "))]
    require(rows == recorded and len(rows) == 5, (rows, recorded))
    # For alpha=2 the strict margins are affine in E, so test both endpoints.
    for E in (F(0), F(1, 5)):
        w, rho = F(1, 2)-E, F(1, 2)
        require(3*rho > 1 and 2*rho+w > 1 and 2*w > 1-rho, E)
        require(E-rho <= -F(3, 10) and w >= F(3, 10), E)
    print("five exponent triples and both square-boundary endpoints PASS")


def identities():
    # These are polynomial tests after clearing denominators. The indicated
    # grids have more points than the degree in each independent variable.
    for r, v, D in product(range(2, 7), repeat=3):
        s = v+D*r
        Ur = v+r*s-r
        Z = s-D
        require(v+r*s-s == r*Z, "Theorem 12, (5)")
        # Substitute v^(2B-beta)=Z^2/Ur into (6).
        left = F(D*Ur, Z*Z)
        right = (1-F(v, s))*(1-F(r-v, r*s))/(1-F(D, s))**2
        require(left == right, "Theorem 12, (6)")
        require(D*D-D+v == s-D-D*(r-D), "Theorem 12, (7)")
    # Independently parameterize the four row values by N, a, b, P, Q.
    for N, a, b, P, Q in product(range(3, 6), repeat=5):
        c, d = F(N-b, Q), F(N-a, P)
        Uc, Ud = N-c, N-d
        require((Q-1)*P*Ud-(P-1)*Q*Uc == (Q-1)*a-(P-1)*b,
                "Theorem 13, (8)")
        require(P*Ud-(P-1)*Uc == (P-1)*c+a, "Theorem 13, (13)")
    for b, c, P, H, D in product(range(2, 5), repeat=5):
        a = c*H-(P-1)*b
        d = b+c*D
        N = P*d+a
        require(N-b == c*(H+P*D) and N-d == c*(H+(P-1)*D), "Theorem 13, (9)")
    # (4) as a formal monomial identity on the three independent bases.
    count = 0
    for h, m, g, i, j, k, ell in product(range(1, 4), range(4), *[range(4)]*5):
        B = (g, 0, h)
        C = (i, j, 0)
        D = (k, ell, m)
        r = tuple(h*(d-c)+m*(c-b) for b, c, d in zip(B, C, D))
        require(r == (h*(k-i)+m*(i-g), h*(ell-j)+m*j, 0), r)
        count += 1
    for a, b, P, i, j in product(range(3, 8), repeat=5):
        left = F((P-1)*a**(i+1), a-1)+F((a-1)*a-(P-1)*b, (a-1)*b**j)
        right = ((P-1)*sum(a**r for r in range(i+1))+F(P-1, a-1)
                 + F(a*(a-1)-(P-1)*b, (a-1)*b**j))
        require(left == right, "Theorem 13, Section 4.3")
    print(f"eliminations and {count} exponent-vector comparisons PASS")


def exceptional_case():
    # W = 3^i 13^j. The two generating units have orders dividing 4.
    require(pow(3, 4, 16) == pow(13, 4, 16) == 1, "period")
    classes = [(i, j) for i, j in product(range(4), repeat=2)
               if 3**i * 13**j % 16 == 1]
    require(classes == [(0, 0), (2, 2)], classes)
    for a, b, P, Q in ((3, 13, 169, 729), (13, 3, 729, 169)):
        require(a+P*b == b+Q*a == 2200, "two-prime center")
        require(a*(Q-1) == b*(P-1) and P == 56*a+1 and Q == 56*b+1, "multiplier")
    print("coincident intercept and square classes PASS")


def balance_margins():
    # Write (beta,A,L,M) as a nonnegative combination of the four rays below.
    # Bounding each linear form by beta+2L+M on those rays is sufficient
    # throughout the ordered cone, independently of the number of vertices.
    rays = [(1, 1, 1, 1), (0, 1, 1, 1), (0, 0, 1, 1), (0, 0, 0, 1)]
    for beta, A, L, M in rays:
        ceiling = beta+2*L+M
        tests = [A+L+beta, A+beta, 2*(A+beta), 3*L+beta,
                 3*A, A+2*beta, A+M+L+beta, M+2*L+beta]
        require(max(tests) <= ceiling, (beta, A, L, M, tests))
    print(f"{len(tests)} linear bounds on all four extremal rays PASS")


def balance_identities():
    count = 0
    for N, p, q, u, v in product((1000, 1234, 9998), (3, 5, 11), (7, 13),
                                 (3, 5, 9), (3, 7, 11)):
        x = F(N-p, u)
        y = F(N-x, v)
        z = F(N-q, v)
        D = u*v-u+1
        require(u*(N-x) == (u-1)*N+p, "one step")
        require(u*v*(N-y) == D*N-p, "two steps")
        require((v-1)*u*(N-x)-(u-1)*v*(N-z) == (v-1)*p-(u-1)*q, "intercept")
        for r, a, m in product((17, 19, 23), (1, 2), range(3)):
            d, w = F(N-p, r**a), F(N-z, r**m)
            ratio = ((N-z)/(N-r))**a * F(N-r, N-p)**m
            stripped = w**a * F(N-r)**(m-a) / d**m
            require(ratio == stripped and 0 < ratio < 1, "cancel r")
            require(ratio*F(v, v-1)**a ==
                    (1+F(r+F(q, v-1), N-r))**a * F(N-r, N-p)**m, "recenter")
            if a == 2:
                require(4*d*(N-r)-(2*d*r-1)**2 == 4*d*p-1, "square")
            count += 1
    print(f"{count} path and recentering checks PASS")


def formal_controls():
    # These satisfy the paired equations. Their outside labels can be composite.
    P = [3, 5, 7, 11, 13, 19, 23, 47]
    total = 0
    for n in (58, 4, 8, 8, 14):
        F0 = prod(P)
        W = 25*F0**n
        N = (W-1)//2
        V = [2*p+1 for p in P]
        R = [(W//v-1)//2 for v in V]
        require(max(P)*F0**3 < N, "size condition")
        require(min(R)**2 > N, "outside size")
        for p, v, r in zip(P, V, R):
            require(N-p == v*r and N-r == p*(W//v), "paired rows")
            require((N-r) % F0 == 0, "full small support")
        for I in combinations(range(len(P)), 4):
            divisor = 1
            for i in I:
                divisor *= V[i]//gcd(divisor, V[i])
            require(W % divisor == 0 and 1 < W//divisor, "proper lcm")
            require(all((N-R[i]) % (W//divisor) == 0 for i in I), "common divisor")
            total += 1
        P.append((3*F0*F0-1)//2)
    print(f"five formal models, {total} common-divisor tests PASS")


if __name__ == "__main__":
    exponent_table()
    identities()
    exceptional_case()
    balance_margins()
    balance_identities()
    formal_controls()
