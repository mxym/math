"""Outward rational intervals for all APPT prefix and ordered-eigenvalue bounds.

Usage:
  python3 -B two-level-extrema.py 4 7 4 --digits 15
  python3 -B two-level-extrema.py --self-test
See two-level-exact.md for the theorems. The AS flag only reports the explicit
sufficient tests implemented below. A false flag gives no separation example.
"""
import argparse
from fractions import Fraction as F
from math import isqrt


def graph_data(count, sign):
    # count = r(r+sign)/2 + s
    r = (isqrt(1 + 8*count) - sign) // 2
    return r, count - r*(r + sign)//2


def polynomial(x, r, s, sign):
    return (x - r - sign)*(x*(x - sign) - s) - s*s


def graph_interval(r, s, sign, steps):
    # The unique root in [r+sign,r+sign+1] if s>0.
    left = F(r + sign)
    if not s:
        return left, left
    right = left + 1
    for _ in range(steps):
        mid = (left + right) / 2
        value = polynomial(mid, r, s, sign)
        if value == 0:
            return mid, mid
        if value < 0:
            left = mid
        else:
            right = mid
    return left, right


def squared_radius_test(k, r, s):
    # Test L_-(r,s)^2 >= 4k/2.04 using the sign at sqrt(100k/51).
    t = F(100*k, 51)
    if t <= (r-1)**2:
        return True
    a = t + 1 - r - s
    b = (r-2)*t - (r-1)*s + s*s
    if a < 0:
        raise ArithmeticError("unexpected negative coefficient")
    return b >= 0 and t*a*a <= b*b


def trace_radius_test(k, r, s):
    # At the cutoff, epsilon = 1-L^2/(2k), Delta = 1-(L^2+L)/(2k).
    # Using a lower bound for L is conservative.
    low, _ = graph_interval(r, s, -1, 64)
    eps = 1-low**2/(2*k)
    delta = eps-low/(2*k)
    return ((eps <= F(".072") and delta <= F(".005"))
            or (eps <= F(".0325") and delta <= F(".0112")))


def calculate(m, n, k, digits):
    m, n = sorted((m, n))
    N = m*n
    if m < 2 or not 1 <= k < N or digits < 1:
        raise ValueError("require both dimensions >= 2, 1 <= k < m*n, digits >= 1")
    l = N-k
    R, J = m*(m-1)//2, m*(m+1)//2
    steps = (10**digits * N*N).bit_length() + 8
    if k < R:
        r, s = graph_data(k, -1)
        low, high = graph_interval(r, s, -1, steps)
        c = (low/(low+2), high/(high+2))
        # See en/rank.md, rank-five.md, ranks-seven-eight.md, rank-twelve.md.
        known = k != 4
        branch = f"upper, L-({r},{s})"
    elif l < J:
        r, s = graph_data(l, 1)
        low, high = graph_interval(r, s, 1, steps)
        c = (1-2/low, 1-2/high)
        # See equal-deficits.md and two-modes.md.
        known = l <= 2 or l >= 1891
        branch = f"lower, L+({r},{s})"
    else:
        c = (F(m-1,m+1),)*2
        known = True
        branch = "middle"
    a = tuple(1/(k+l*t) for t in reversed(c))
    b = tuple(t/(k+l*t) for t in c)
    return branch, known, {
        "min lower/upper ratio": c,
        f"max lambda[{k}]": a,
        f"min lambda[{k+1}]": b,
        f"max sum of first {k}": tuple(k*t for t in a),
    }


def show_interval(bounds, digits):
    a, b = bounds
    if a == b:
        return str(a)
    def decimal(t, up):
        n = t.numerator * 10**digits
        z = -(-n // t.denominator) if up else n // t.denominator
        return f"{z//10**digits}.{z%10**digits:0{digits}d}"
    return "[" + decimal(a, False) + ", " + decimal(b, True) + "]"


def verify(condition):
    if not condition:
        raise ArithmeticError("extrema self-test failed")


def self_test():
    for r in (2, 3, 5, 20, 45, 46, 50, 51, 70, 100, 150, 151, 1000000):
        for s in sorted({0, 1, r//2, r-1}):
            k = r*(r-1)//2 + s
            verify(graph_data(k, -1) == (r, s))
            lo, hi = graph_interval(r, s, -1, 100)
            verify(polynomial(lo, r, s, -1) <= 0 <= polynomial(hi, r, s, -1))
            if squared_radius_test(k, r, s):
                verify(51*hi*hi >= 100*k)
            else:
                verify(51*lo*lo < 100*k)
            if 46 <= r <= 1000000:
                verify(trace_radius_test(k, r, s))
            if r >= 151:
                verify(squared_radius_test(k, r, s))
    for m, n in ((2, 2), (3, 3), (5, 8), (6, 6), (11, 17)):
        N = m*n
        for k in range(1, N):
            _, _, values = calculate(m, n, k, 8)
            c, a, b, prefix = values.values()
            for lo, hi in values.values():
                verify(0 <= lo <= hi <= 1 and hi-lo < F(1, 10**8))
            verify(all(k*a[i] + (N-k)*b[1-i] == 1 for i in (0, 1)))
            verify(a[0] >= F(1, N) >= b[1])
            if k == 1:
                verify(a == (F(3,N+2),)*2)
            if k == N-1:
                verify(c == b == (F(0),)*2)
            if k == N-2:
                verify((3-c[0])**2 >= 8 >= (3-c[1])**2)
    for k in range(1, 45):
        # Every rank below K_10, including both neighbors of the exception.
        verify(calculate(10, 11, k, 10)[1] == (k != 4))
    for m in (2, 3, 4, 10, 61, 62, 63, 64, 84):
        n = m+1
        R, J = m*(m-1)//2, m*(m+1)//2
        for k in (R, m*n-J):
            branch, known, _ = calculate(n, m, k, 10)
            verify(branch == "middle" and known)
        for l in (1, 2, 3, 1890, 1891, 1952, 1953, 2015, 2016, J-1):
            if l < J:
                branch, known, _ = calculate(m, n, m*n-l, 10)
                verify(branch.startswith("lower") and known == (l <= 2 or l >= 1891))
    print("OK: cubic brackets, normalization, endpoints and AS flags at k=4 and l=1891")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("sizes", type=int, nargs="*", metavar="INTEGER")
    p.add_argument("--digits", type=int, default=16)
    p.add_argument("--self-test", action="store_true")
    args = p.parse_args()
    if args.self_test:
        self_test()
        return
    if len(args.sizes) != 3:
        p.error("pass m n k")
    try:
        branch, known, values = calculate(*args.sizes, args.digits)
    except ValueError as exc:
        p.error(str(exc))
    print("APPT, trace one,", branch)
    for label, bounds in values.items():
        print(label, "=", show_interval(bounds, args.digits))
    print("AS attainment by implemented sufficient tests:", "yes" if known else "undetermined")


if __name__ == "__main__":
    main()
