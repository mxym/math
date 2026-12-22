"""Rational comparisons for the fixed-weight support proof. No third-party imports."""
import argparse
from fractions import Fraction as F
from itertools import permutations
from math import isqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def check_ranks():
    triangular = {r * (r - 1) // 2 for r in range(2, 15)}
    cubic = {20, 22, 27, 29, 34, 35, 37, 38, 42, 43, 44, 46, 47, 48}
    nineteen = {14, 16, 19, 23, 24, 25, 26, 30, 31, 32, 33, 39, 40, 41, 49, 50}
    thirteen = {9, 11, 13, 17, 18}
    ranks = triangular | {2, 4, 5, 7, 8, 12} | cubic | nineteen | thirteen
    ranks.update(range(51, 91))
    assert ranks == set(range(1, 92))
    print("Rank cases through K_14 covered.")


def sqrt_down(x):
    n = 10**9
    return F(isqrt(x.numerator * n**2 // x.denominator), n)


def check_weights():
    for k, p, theta, t0, cap in [
            (4, "0.56", "0.80", "0.136", "0.52"),
            (5, "0.5727806", "0.85", "0.1433", "0.584"),
            (7, "0.5832237", "0.72", "0.139", "0.50"),
            (8, "0.5875004", "0.72", "0.143", "0.50")]:
        p, theta, t0, cap = map(F, (p, theta, t0, cap))
        assert theta**2 * k >= 1 and p * theta < cap * (1 - t0)
        tail = 1 - theta**2
        lower = sqrt_down(tail / (k - 1))
        assert lower >= 0 and lower**2 * (k - 1) <= tail
        upper = theta**2 / (2 + theta/p) + tail / (2 + lower/p)
        bound = F(1) if k == 5 else F("0.96")
        assert p**2 > bound * upper
        if k != 5:
            assert t0 <= F("0.143") and 10*p / 19 < cap
        print("k =", k, "large-weight lower bound >", bound, "column cap", cap)
    for name, count in [("rank-four-range", 90), ("ranks-seven-eight", 39)]:
        lines = (ROOT / (name + "-parameters.txt")).read_text(encoding="ascii").splitlines()
        rho_caps = [int(s.split()[5]) for s in lines if s.startswith("P ")]
        assert len(rho_caps) == count and 0 < min(rho_caps) <= max(rho_caps) <= 9 * 10**6
    assert F("0.444") < F("0.8") * (1-F("0.143"))**2
    for t in (F("0.05"), F("0.143")):
        assert 2*t - F(29, 4)*t*t > 1 - F("0.96")**2


def check_example():
    a, b, c, d2 = F(11, 10), F(1), F(4, 5), F(9, 28)
    assert a > b > c > 0 and c*c > d2 > 0
    s = a*a + b*b + c*c + d2
    assert s == F(111, 35) < F(625, 196) < 4
    assert 16 - 4*s - 4*a*b*c + c*c*d2 == 0
    u12 = (2*a + c*b) / (2*b + c*a)
    u23 = (4 - c*c) / (2*a + c*b)
    assert u12 == F(25, 24) and u12**2 < a/b
    assert u23 == F(28, 25) and u23**2 > b/c
    print("Four distinct deviations, s =", s, "boundary determinant 0, ratio tests passed.")


def check_determinant():
    # Homogeneous degree four in z,a,b,c,d,e. Keys are sorted monomials.
    # A zero e specializes to the four-edge formula.
    mat = ("zabd", "azce", "bcz0", "de0z")
    poly = {}
    for perm in permutations(range(4)):
        term = [mat[i][j] for i, j in enumerate(perm)]
        if "0" in term:
            continue
        inversions = sum(x > y for i, x in enumerate(perm) for y in perm[i+1:])
        key = "".join(sorted(term))
        poly[key] = poly.get(key, 0) + (-1)**(inversions + 4 - term.count("z"))
    expect = {"zzzz": 1, "abcz": -2, "adez": -2, "bbee": 1,
              "bcde": -2, "ccdd": 1}
    expect.update({t+t+"zz": -1 for t in "abcde"})
    assert poly == expect
    b, c, d, e = [F(i, 25) for i in (20, 19, 18, 17)]
    target = (4-b*b-d*d)*(4-c*c-e*e)
    lo, hi = F("0.901"), F("0.902")
    assert lo > b > c > d > e > 0 and b*e != c*d
    assert (2*lo+b*c+d*e)**2 < target < (2*hi+b*c+d*e)**2
    assert hi**2 + b*b + c*c + d*d + e*e < F("3.02")
    assert 40/F("3.02") - 9 > 0 and (40/F("3.02") - 9)**2 > 17
    print("Five-edge determinant verified symbolically, boundary and ratio tests passed.")


def classify(deviations):
    if not 1 <= len(deviations) <= 5 or min(deviations) < 0:
        raise ValueError("Pass one to five nonnegative upper deviations.")
    a, b, c, d, e = sorted(deviations, reverse=True) + [F(0)]*(5-len(deviations))
    s = sum(x*x for x in deviations)
    determinant = 16 - 4*s - 4*a*(b*c+d*e) + (b*e-c*d)**2
    if s > 4 or determinant < 0:
        return s, determinant, "no", "no"
    # At most three positive deviations use en/three.md without a cutoff.
    known = d == 0 or (e == 0 and s <= F(625, 196))
    known |= 40-9*s >= 0 and (40-9*s)**2 >= 17*s*s
    return s, determinant, "yes", "yes" if known else "undetermined"


def check_calculator():
    for raw, want in [
        ("0", ("yes", "yes")), ("2", ("yes", "yes")),
        ("1 1 1", ("yes", "yes")), ("1.00001 1 1", ("no", "no")),
        ("0.566 4/5 11/10 1", ("yes", "yes")),
        ("0.567 4/5 11/10 1", ("no", "no")),
        ("0.9 0.9 0.9 0.9", ("yes", "undetermined")),
        ("0.901 0.8 0.76 0.72 0.68", ("yes", "yes")),
        ("0.902 0.8 0.76 0.72 0.68", ("no", "no")),
        ("20 20 20 20", ("no", "no"))]:
        assert classify(list(map(F, raw.split())))[2:] == want
    print("Calculator passed the boundary, ordering and undetermined cases.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--deviations", nargs="+", metavar="VALUE",
                        help="Test I+X in local dimensions >=4. Use 1 to 5 nonnegative fractions or decimals.")
    args = parser.parse_args()
    if args.deviations:
        try:
            s, determinant, appt, as_status = classify(list(map(F, args.deviations)))
        except (ValueError, ZeroDivisionError) as exc:
            parser.error(str(exc))
        print("I+X for positive semidefinite X, both local dimensions at least four")
        print("Squared Frobenius norm of X =", s)
        print("Determinant at 2 =", determinant)
        print("APPT =", appt)
        print("AS =", as_status)
        return
    if not __debug__:
        raise SystemExit("Enable assertions to run the checks.")
    check_ranks()
    check_weights()
    check_example()
    check_determinant()
    check_calculator()


if __name__ == "__main__":
    main()
