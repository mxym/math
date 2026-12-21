#!/usr/bin/env python3
"""Check full survivors and compare six intermediate lists with direct scans."""
from argparse import ArgumentParser
from collections import Counter
from math import gcd, isqrt
from pathlib import Path

from finite import odd_primes, require
from check_four_mixed import certify


def pure_controls(X, primes, out):
    power_base = {}
    for r in primes:
        W = r*r
        while W <= X:
            power_base[W] = r
            W *= r
    for v in primes:
        K = v*v
        while K <= X:
            for u in primes:
                N = K+u
                if u == v or N > X:
                    continue
                q = max(u, v)
                if (N-v) % u == 0 and q*q < N:
                    out[0, N, u, v, 0, 0] += 1
                if K == v*v:
                    continue
                R = power_base.get(N-v, 0)
                if R > q:
                    out[1, N, u, v, R, 0] += 1
                # Enumerate u first and test the bracketing inequality directly.
                vb = 1
                while vb < K:
                    A, Ap = u, u+1
                    while A*vb <= K:
                        if (A != u or vb != 1) and Ap*vb > K:
                            out[2, N, u, v, N-A*vb, 0] += 1
                        A *= u
                        Ap *= u+1
                    vb *= v
            K *= v


def mixed_controls(X, primes, out):
    P = set(primes)
    B = isqrt(X)
    # Distinct prime divisors <= B of each possible difference W-c.
    div = [[] for _ in range(X+1)]
    for b in primes:
        for n in range(b, X+1, b):
            div[n].append(b)

    def close(c, W, known_a):
        # Try the outside prime first, then its powers. No integer root guess.
        for d in primes:
            if d <= c:
                continue
            if d*d >= W+c:
                break
            F = d*d
            while F < W+c:
                if F+c > W and F != W:
                    possible_b = ([F+known_a-W] if known_a else div[W//c-1])
                    for b in possible_b:
                        a = W+b-F
                        if (b in P and a in P and a < c and b < c and
                                a != b and W+b <= X):
                            out[5, W+b, a, b, c, d] += 1
                F *= d

    # Enumerate c before b. When h=1 we have g>=1 so c<X/3.
    for c in range(5, X//3+1, 2):
        if c <= B and c not in P:
            continue
        a_bound = (X-3)//c
        small = list()
        for a in primes:
            if a >= c or a > a_bound:
                break
            small.append(a)
        ch, h = c, 1
        while ch+3 <= X:
            if h >= 3:
                close(c, ch, 0)
            for a in small:
                ag = 1 if h >= 2 else a
                while ag*ch+3 <= X:
                    W = ag*ch
                    if h >= 2 and ag > 1:
                        close(c, W, a)
                    # If b divides U_c then b divides W-c.
                    for b in div[W-c]:
                        N = W+b
                        if (b == a or b >= c or c%a == 0 or c%b == 0 or N > X or 3*c >= N or
                                (h > 1 and (c-a) % b)):
                            continue
                        V = N-c
                        while V % b == 0:
                            V //= b
                        while V % a == 0:
                            V //= a
                        if V == 1:
                            out[3, N, a, b, c, 0] += 1
                    if h >= 2:
                        V = a*a
                        while V < W:
                            b = V+c-W
                            if b != a and b in P and W+b <= X and 3*c < W+b:
                                out[4, W+b, a, b, c, 0] += 1
                            V *= a
                    ag *= a
            h += 1
            ch *= c
            if ch > X:
                break


def trace(path):
    X = 10**6
    primes = list(odd_primes(isqrt(X)))
    expected, got = Counter(), Counter()
    pure_controls(X, primes, expected)
    mixed_controls(X, primes, expected)
    for line in path.read_text().splitlines():
        if line.startswith("prefix "):
            got[tuple(map(int, line.split()[1:]))] += 1
    for i in range(6):
        n = sum(v for key, v in expected.items() if key[0] == i)
        require(n > 0, ("missing control", i))
        print(f"branch {i} prefixes={n}")
    require(got == expected, ("unexpected / missing", (got-expected).most_common(3),
                              (expected-got).most_common(3)))
    print("all six intermediate multisets PASS")


def check_full(path):
    rows = set()
    stats = []
    X = 10**16
    for line in path.read_text().splitlines():
        tag, *items = line.split()
        if tag == "candidate":
            row = tuple(map(int, items))
            certify(row, X)
            rows.add(row)
        elif tag.startswith("X="):
            require(int(tag[2:]) == X, "center cutoff")
        else:
            stats.append(int(items[-1].split("=")[1]))
    require(stats == [0, 0, 0, 3, 0, 0] and len(rows) == 3, "branch counts")
    other = Path(__file__).with_name("four_mixed_27.txt").read_text().splitlines()
    reference = set()
    for line in other:
        if line.startswith("candidate "):
            candidate = tuple(int(x.split("=")[1]) for x in line.split()[1:])
            if candidate[0] <= X and candidate[3] > isqrt(X):
                reference.add(candidate)
    require(reference == rows, "overlap with the all-mixed computation")
    print("3 known formal candidates, 6 proper divisors PASS")


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--trace", type=Path)
    parser.add_argument("--full", type=Path, default=Path(__file__).with_name("four_all_16.txt"))
    args = parser.parse_args()
    check_full(args.full)
    if args.trace:
        trace(args.trace)
