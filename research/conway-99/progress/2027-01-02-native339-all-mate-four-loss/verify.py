"""Exact projection of seven published prices after the all-mate inequality.

Python 3.10+, standard library. No saved search, solver or 99-vertex graph.
Use --audit with the upstream progress directory to also reread price inputs.
"""
from pathlib import Path
from fractions import Fraction
from hashlib import sha256
from math import lcm
import argparse
import json


def ceil(x, d):
    assert d > 0
    return -((-x) // d)


# The multimark planes are in (1,N,F,U,Delta,d,Q,I,K,M) order; each <=0.
P3 = (-2169691280668, -2530671196, -18756187759, 12061071232,
      942271190, 0, 1156719116, 214447926, 0, 0)
P0 = (-1620078, -3948, -18704, 13874, 1526, 0, 7371, 4200, -1645, 0)
P63 = (-519855238, -414040, -3586002, 2435006, 148932, 0, -330799,
       -326046, 153685, 0)


def audit(home):
    mm = home / "2027-01-02-native339-multimark-windows"
    for name, expected, row in [
        ("p3.json", "2067b9501647f42e1e9d7ae9db9a4ee86d86009a929410ea0cdc3aa596867e27", P3),
        ("p0.json", "81cd7dee0de8403c6dbed31093fb1556250682d9673ba1cf0617b2685689e2f1", P0),
        ("pN709-F1-U324-Delta63-d37-Q3-I47-K228-M11.json",
         "5643d8c7095934e0e881f2baf1748155c7f448564a06215798d5f8855a8f545f", P63),
    ]:
        raw = (mm / name).read_bytes()
        assert sha256(raw).hexdigest() == expected
        p = json.loads(raw)
        w = {key[3:]: Fraction(t) for a, key, t in p["weights"]
             if a == "e" and key.startswith("fix")}
        terms = [1 - sum(t * p["fixed"][k] for k, t in w.items())]
        terms += [w.get(k, 0) for k in ("N", "F", "U", "Delta", "d", "Q", "I", "K", "M")]
        den = lcm(*(t.denominator for t in terms))
        assert tuple(t * den for t in terms) == row
    for name, key in [
        ("gram-interval/census.py", "b69a69157d750bcc555c07be554d45e9b30eb843da66971b0eb46aa10ab381db"),
        ("702-stock-exclusion/planes.py", "bc6dce3a3094ddaf01911eef050199dda50e4ef0a54aa00ada974332eb8a434e"),
        ("two-pivot-stock/affine.py", "b199577e84a632f0afacb4b3dcd3cc11fc883dd2646894491e70509b7401ff4b"),
    ]:
        assert sha256((home / ("2027-01-02-native339-" + name)).read_bytes()).hexdigest() == key


def joint(f, n):
    # Only U, S=I+Q and Delta matter before splitting Q or bounding K.
    y = 2 - 2*f
    a = 696056 + 1356*(691-n) + 698*y
    b = 3383938 + 49035*y - 24662*(n-702)
    T = -P3[0] - P3[1]*n - P3[2]*f
    A, B, C, E = P3[3], P3[4], P3[7], P3[6]-P3[7]
    assert min(A,B,C,E) > 0
    for S in range((T - A*ceil(a,2156))//(3*B + C) + 1):
        u = ceil(a + 1029*S, 2156)
        if 70462*S < b + 31458*(u-323) + 9408*(3*S-42):
            continue
        for D in range(3*S, (T - A*u - C*S)//B + 1):
            for U in range(ceil(a + 343*D,2156), (T-C*S-B*D)//A + 1):
                if 70462*S < b + 31458*(U-323) + 9408*(D-42):
                    continue
                for Q in range(min(S,(T-A*U-C*S-B*D)//E)+1):
                    yield U, D, S-Q, Q


def bounds(f,n,U,D,I,Q):
    def c(row):
        return sum(t*r for t,r in zip((1,n,f,U,D,0,Q,I), row))
    low = ceil(c(P0), -P0[8])
    high = (-c(P63))//P63[8]
    # Last two N-prices in two-pivot-stock/affine.py, solved for K.
    a4 = 233 + ceil(6898521 + 93562*(f-1) - 105154*(U-323)
                    + 4424*(D-42) - 56154*(I-46) - 37191*(Q-2) - 9792*n, 14539)
    a5 = 235 + (2119*n - 1490051 + 16191*(f-1) - 9597*(U-323)
                - 768*(D-42) + 4403*(I-46) + 4487*(Q-2))//852
    return max(0, low, a4), min(high, a5)


def check():
    # In the six-cycle, ordered good-good adjacencies give two payments
    # per edge. Only in the alternating three case do we use the extra lemma.
    minima = [100]*7
    for mask in range(64):
        m = mask.bit_count()
        e = sum((mask >> i & 1)*(mask >> ((i+1)%6) & 1) for i in range(6))
        bill = 6-m + 2*e + 3*(m == 3 and not e)
        minima[m] = min(minima[m], bill)
    assert minima == [6,5,4,5,6,9,12]
    # It suffices to test n just below each bound: in the FULL inequalities
    # a larger n can only relax the U, S, P3, K and two N tests.
    for f, n in enumerate((736,733,731,729,726,723,720,718,715)):
        for a in (n-1, n):
            slots = list(joint(f,a))
            left = []
            for x in slots:
                lo, hi = bounds(f,a,*x)
                if lo <= hi:
                    left.append((*x,lo,hi))
            print("F,N,first stage,retained:",f,a,len(slots),len(left))
            if a == n-1:
                assert not left
            else:
                assert left  # scalar feasibility only
                if f == 1:
                    assert left == [(322,156,52,0,238,238)]
    print("PASS: costs",minima,"; L+226 at 733 forces F,U,Delta,I,Q,K = 1,322,156,52,0,238")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--audit", type=Path, help="upstream progress directory")
    args = parser.parse_args()
    if args.audit is not None:
        audit(args.audit)
    check()
