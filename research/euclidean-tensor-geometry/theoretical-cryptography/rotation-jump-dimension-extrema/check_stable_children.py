#!/usr/bin/env python3
"""Check the actual short-child geometry, in both nested cut orders."""

from fractions import Fraction as F


def convergents(digits):
    a, b, c, d = 0, 1, 1, 0
    out = []
    for u in digits:
        a, b, c, d = u*a+c, u*b+d, a, b
        out.append((a, b))
    return out


def index_list(n, centered):
    return range(-((n-1)//2), n//2+1) if centered else range(n)


def arcs(p, T, n, centered):
    cuts = sorted(((i*p)%T, i) for i in index_list(n, centered))
    assert len(cuts) == n and cuts[0] == (0, 0)
    return [(x, y, i, j) for (x, i), (y, j) in zip(cuts, cuts[1:]+[(T, 0)])]


def count():
    checked_parents = checked_children = 0
    for prefix in ([1]*7, [1]*8, [1]*10, [2, 1, 4, 1, 2, 1, 1]):
        p, q = convergents(prefix)[-1]
        conv = convergents(prefix + [q+3] + [1, 2, 1, 1, 1, 2])
        Q = conv[len(prefix)][1]
        P, T = conv[-1]
        error = q*P-p*T
        length = abs(error)
        assert F(1, q+Q) < F(length, T) < F(1, Q)
        for centered in (False, True):
            parent = arcs(P, T, q, centered)
            M0 = F(max(y-x for x,y,_,_ in parent), T)
            # B = ceil(M0*Q^(2/3)), an exact integer-power comparison.
            B = 1
            while (F(B)/M0)**3 < Q**2:
                B += 1
            nstar = 2*(B+1)*q
            assert q < nstar < Q and 2*q*B*length < T
            start = {(x,y) for x,y,_,_ in arcs(P,T,nstar,centered)}
            end = {(x,y) for x,y,_,_ in arcs(P,T,Q,centered)}
            all_children = set()
            for a,b,i,j in parent:
                assert 2*q*(b-a)>T
                if error>0:
                    t, edge = i, a
                else:
                    t, edge = j, b
                for u in range(B):
                    step, next_step = t+u*q, t+(u+1)*q
                    assert step in index_list(nstar, centered)
                    assert next_step in index_list(nstar, centered)
                    if error>0:
                        x,y = edge+u*length, edge+(u+1)*length
                    else:
                        x,y = edge-(u+1)*length, edge-u*length
                    assert a <= x < y <= b
                    assert x%T in ((step*P)%T, (next_step*P)%T)
                    assert y%T in ((step*P)%T, (next_step*P)%T)
                    assert (x,y) in start and (x,y) in end
                    assert (x,y) not in all_children
                    all_children.add((x,y))
                    checked_children += 1
                checked_parents += 1
            assert len(all_children) == q*B
    print("cut orders / parents / persistent short children:", 8, checked_parents, checked_children)


if __name__ == "__main__":
    count()
