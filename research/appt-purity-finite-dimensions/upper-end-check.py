"""Reproduce the coefficient comparisons in multirow-coupling.md and upper-end.md.

Python 3.10+ standard library. These checks concern polynomial identities only.
All indices in coefficient lists are in increasing order of degree.
"""
from fractions import Fraction as Q
from math import comb


def coefficients(values):
    """Interpolate from the values at 0, ..., d, using forward differences."""
    row = list(map(Q, values))
    result = [Q(0)] * len(row)
    basis = [Q(1)]
    for i in range(len(row)):
        for j, coeff in enumerate(basis):
            result[j] += row[0] * coeff
        row = [b-a for a, b in zip(row, row[1:])]
        # binomial(x,i+1) = (x-i) binomial(x,i) / (i+1)
        basis = [(a-i*b)/(i+1) for a, b in zip([Q(0)] + basis, basis + [Q(0)])]
    return result


def coupling():
    # G_0 from (7) in multirow-coupling.md, bidegree at most (11,3).
    def g0(x, r):
        l, v = Q(7, 4), Q(1, 3)
        b, c = x*x/l, 3*(1-x)/l
        a = 1 + 1/l - x*c*(1-v)**2
        L = l-1+x
        Z = l-2/a
        R = L/(L+4*Z)
        J = 64*x**3+432*x*x-364*x+351
        assert R*J == (4*x+3)*(16*x*x-16*x+33)
        H = (a*b+c*a*(1-r)+c*b*(1-v)**2*r
             -(b*r+a*(1-r)+c*v*v*r*(1-r))*(1/L+a*R**2*r))
        return 441*(4*x+3)*J**2*H

    rows = [coefficients(g0(i, j) for j in range(4)) for i in range(12)]
    e = [coefficients(col) for col in zip(*rows)]  # e[n][m]

    def entry(i, j):
        return sum(e[n][m]*comb(11-m, i-m)*comb(9-n, j-n)
                   for m in range(i+1) for n in range(min(3, j)+1))

    minima = [min(entry(i, j) for j in range(10)) for i in range(12)]
    assert minima == [0, 0, 81496368, 658491120, 2219085504, 4580472000,
                      6621636000, 7036815648, 5621794752, 2120101452, 277147332, 0]
    assert min(minima) >= 0
    print("Coupling (7) rows", [int(k) for k in minima])


def concentration():
    # (8) in multirow-coupling.md after affine substitution, before
    # x -> x/(1+x) and clearing denominators in each of the three variables.
    def poly(x, y, r):
        q = Q(3, 20)*x
        l = Q(6, 5) + Q(11, 20)*y
        h = 1-q
        rho, gamma = Q(13, 20), Q(13, 12)
        m1, l1 = l+rho*h, l-gamma*q
        m2, l2 = l-q*rho/(1-rho), l-h/gamma
        d, v = Q(27, 50), Q(1, 4)
        A = Q(16, 5)+(l-Q(6, 5))/5
        a, b = l+1-d*(1-v)**2-q*A, 1-d
        R1, R2 = Q(61, 200)+q, Q(9, 25)
        return (a*(m1-l1*(1-R1)**2)-2*l*h,
                A*(m2-l2*(1-R2)**2)-2*l,
                A*d*l2-(q*A+v*v*d)*(l+l2*A*R2**2),
                l1*(a*b+d*a*(1-r)+d*b*(1-v)**2*r)
                -(b*r+a*(1-r)+d*v*v*r*(1-r))*(h*l+l1*a*R1**2*r))

    def transform(values, n):
        c = coefficients(values)
        return [sum(c[i]*comb(n-i, j-i) for i in range(min(len(c), j+1)))
                for j in range(n+1)]

    def minima(idx, xdeg, ydeg, zdeg):
        zgrid = [[transform((poly(x, y, r)[idx] for r in range(min(3, zdeg)+1)),
                            zdeg) for y in range(ydeg+1)] for x in range(xdeg+1)]
        yzgrid = [[transform(row, ydeg) for row in zip(*block)] for block in zgrid]
        xyzgrid = [transform(col, xdeg) for block in zip(*yzgrid)
                   for col in zip(*block)]
        return [min(group)*10**7 // 1 for group in zip(*xyzgrid)]

    expected = [[89391, 2243758, 3930748, 1849347, 55416],
                [10770313, 41185], [4341470, 4744917, 127817],
                [0, 331843, 1243375, 1739062, 1075375, 53901]]
    for i, degrees in enumerate([(4, 2, 0), (1, 2, 0), (2, 3, 0), (5, 3, 7)]):
        lower = minima(i, *degrees)
        assert lower == expected[i] and min(lower) >= 0
        print("Concentration (8)", degrees, lower)


def support():
    # (9) in upper-end.md. The first two polynomials are C2 and
    # 4*C0*C2-C1^2, with degrees at most 2 and 6.
    def check(s, L, start, expected2, expected6):
        assert 4*L*L <= 1+s*s
        assert start > 0 and 8*start*start > 1
        endpoint = Q(41, 100)
        assert endpoint*(1+s*s) < L
        assert endpoint**2+((L-endpoint)/s)**2 > Q(1, 4)

        def values(x):
            m = start+(endpoint-start)*x
            w = (L-m)/s
            c0 = (8*m*m-1)*(4*m*m+4*w*w-1)/16
            c1 = m*(28*m*m+4*m*w+12*w*w-4*w-5)/4
            c2 = (18*m*m+6*m*w+2*w*w-2*w-1)/2
            return c2, 4*c0*c2-c1*c1

        for idx, k, expected in [(0, 2, expected2), (1, 6, expected6)]:
            e = coefficients(values(i)[idx] for i in range(k+1))
            coeff = [sum(e[i]*comb(j, i)/comb(k, i) for i in range(j+1))
                     for j in range(k+1)]
            scaled = [z*10**(8+idx) // 1 for z in coeff]
            assert scaled == expected and min(scaled) > 0
            print("Support (9)", s, k, scaled)

    check(Q(8, 15), Q(17, 30), Q(17, 46), [90595463, 103072010, 116675156],
          [67151, 1112213, 1896180, 2378088, 2525430, 2316115, 1740457])
    check(Q(63, 100), Q(59095, 100000), Q(393, 1000), [104500956, 110225716, 116145771],
          [160697, 287763, 370891, 408431, 399000, 341504, 235163])
    check(Q(16, 25), Q(59363, 100000), Q(395, 1000), [105796442, 110883049, 116121619],
          [116286, 212220, 274369, 301681, 293267, 248414, 166591])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so all assertions are enabled")
    coupling()
    concentration()
    support()
