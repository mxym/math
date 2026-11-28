#!/usr/bin/env python3
"""Check circle gaps, bounded-type meshes, and two-depth covers exactly."""
from bisect import bisect_right
from fractions import Fraction
from math import isqrt


def convergents(digits):
    x, y, u, v = 0, 1, 1, 0
    for t in digits:
        x, u = t*x+u, x
        y, v = t*y+v, y
        yield x, y


def orbital_cuts(slope, n):
    P, T = slope
    cuts = sorted(j*P % T for j in range(n))
    assert cuts[0] == 0 and len(set(cuts)) == n
    return cuts + [T]


def bounded_mesh():
    panels = lengths = 0
    for digits in ([1]*14, [2]*9, [1, 2, 3]*4,
                   [4, 2, 1, 4, 3, 2, 3, 1]):
        conv = list(convergents([*digits, 2, 3]))
        P, T = conv[-1]
        for (p, q), (_, Q) in zip(conv[:len(digits)], conv[1:len(digits)]):
            if q < 2 or Q >= T or Q > 4000:
                continue
            for n in sorted({q, (q+Q)//2, Q-1}):
                v = orbital_cuts((P, T), n)
                for l, r in zip(v, v[1:]):
                    assert (r-l)*(q+Q) > T
                    assert (r-l)*q <= 3*T
                    lengths += 1
                panels += 1
    print(f"bounded-mesh panels={panels}; gap bounds={lengths}")


def mixed_depth():
    samples = selected_coarse = selected_fine = checks = 0
    for prefix in ([2], [3, 1], [1, 2, 2], [2, 1, 1, 3],
                   [1, 3, 2, 1, 2]):
        for a_next in (17, 25, 40, 80, 127):
            conv = list(convergents([*prefix, a_next, 2, 3, 1]))
            p, q = conv[len(prefix)-1]
            _, Q = conv[len(prefix)]
            P, T = conv[-1]
            assert 0 < Fraction(abs(P*q-p*T), q*T) < Fraction(1, q*Q)
            assert min(min(j*P % T, -j*P % T) for j in range(1, Q)) \
                == min(q*P % T, -q*P % T)
            N = isqrt(q*Q)
            assert q <= N and 4*N < Q
            coarse, fine = orbital_cuts((P, T), N), orbital_cuts((P, T), Q)
            assert set(coarse).issubset(fine)
            group_of = {j*P % T: j*p % q for j in range(N)}
            group_of[T] = group_of[0]
            mixed = []
            total_hulls = long = short = 0
            fine_slot = 0
            for l, r in zip(coarse, coarse[1:]):
                # A coarse interval between groups needs no refinement.
                long_gap = group_of[l] != group_of[r]
                if long_gap:
                    mixed.append((l, r, N))
                    long += 1
                else:
                    total_hulls += r-l
                assert fine[fine_slot] == l
                while fine[fine_slot] < r:
                    a, b = fine[fine_slot:fine_slot+2]
                    assert (b-a)*(q+Q) > T
                    if not long_gap:
                        mixed.append((a, b, Q))
                        short += 1
                    fine_slot += 1
                assert fine[fine_slot] == r
            assert long == q and short <= 4*N
            assert total_hulls*Q <= 2*N*T
            assert mixed[0][0] == 0 and mixed[-1][1] == T
            assert all(r == l2 for (_, r, _), (l2, _, _) in zip(mixed, mixed[1:]))
            # Sum exact truncated weights at ratio 2/3 in the open cells,
            # verifying in particular the convention at separator endpoints.
            starts = [l for l, _, _ in mixed]
            M = Q+32
            weights = [0] * len(mixed)
            num = 3**(M-1)  # gap j=1 equals num / 3**M
            for j in range(1, M+1):
                cut = j*P % T
                i = bisect_right(starts, cut)-1
                l, r, depth = mixed[i]
                if l < cut < r:
                    assert j >= depth
                    weights[i] += num
                    checks += 1
                if j < M:
                    num = (num//3)*2
            for z, (_, _, depth) in zip(weights, mixed):
                assert z <= 2**(depth-1)*3**(M-depth+1)
            samples += 1
            selected_coarse += long
            selected_fine += short
    print(f"mixed panels={samples}; coarse cells={selected_coarse}; fine cells={selected_fine}; tail terms={checks}")


if __name__ == "__main__":
    bounded_mesh()
    mixed_depth()
