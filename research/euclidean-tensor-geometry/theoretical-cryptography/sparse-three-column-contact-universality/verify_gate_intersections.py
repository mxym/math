"""Exhaust literal 3x3 gate equations over small, distinct residue rings."""
from itertools import product


class Table:
    def __init__(self, name, size, add, mul, neg):
        self.name, self.size = name, size
        self.add = [[add(i, j) for j in range(size)] for i in range(size)]
        self.mul = [[mul(i, j) for j in range(size)] for i in range(size)]
        self.neg = [neg(i) for i in range(size)]

    def det(self, a, b, c):
        s, m, t = self.add, self.mul, self.neg
        av, bv, cv = a
        x, y, z = b
        u, v, w = c
        return s[s[m[av][s[m[y][w]][t[m[z][v]]]]][
            m[bv][s[m[z][u]][t[m[x][w]]]]]][
            m[cv][s[m[x][v]][t[m[y][u]]]]]


def mod(m):
    return Table("Z/" + str(m), m, lambda a, b: (a+b) % m,
                 lambda a, b: a*b % m, lambda a: -a % m)


def quad(p, d, name):
    return Table(name, p*p,
                 lambda a, b: (a % p+b % p) % p+(a//p+b//p) % p*p,
                 lambda a, b: (a % p*(b % p)+d*(a//p)*(b//p)) % p+
                 (a % p*(b//p)+b % p*(a//p)) % p*p,
                 lambda a: (-(a % p)) % p+(-(a//p)) % p*p)


def check(r):
    rng = range(r.size)
    A, B, O, I = (1,0,0), (0,1,0), (0,0,1), (1,1,1)
    charts = [list((1,a,b) for a,b in product(rng, repeat=2)),
              list((a,1,b) for a,b in product(rng, repeat=2)),
              list((a,b,1) for a,b in product(rng, repeat=2))]
    intersections = candidate_points = collision_rows = 0

    def plane(first, second, expected, kind=2):
        nonlocal intersections, candidate_points
        seen, hits = set(), []
        for P in charts[kind]:
            k = r.det(P, *first), r.det(P, *second)
            if k == (0,0):
                hits.append(P)
            seen.add(k)
        assert hits == [expected] and len(seen) == r.size**2
        intersections += 1
        candidate_points += len(charts[kind])
        return hits[0]

    assert plane((A,B), (A,O), A, 0) == A
    assert plane((A,B), (B,O), B, 1) == B
    assert plane((O,A), (O,B), O) == O
    assert plane((I,A), (I,B), I) == I
    plane((O,A), (O,B), O)
    E = plane((O,A), (I,B), (1,0,1))
    F = plane((O,B), (I,A), (0,1,1))
    dm = plane((A,B), (E,F), (1,r.neg[1],0), 0)
    dp = plane((A,B), (O,I), (1,1,0), 0)
    if dm == dp:
        assert r.add[1][1] == 0
        collision_rows += 1
    for a, b in product(rng, repeat=2):
        P, S = (a,0,1), (b,0,1)
        QB = plane((O,B), (S,dm), (0,b,1))
        NB = plane((O,B), (S,dp), (0,r.neg[b],1))
        plane((NB,dm), (O,A), (r.neg[b],0,1))
        M = plane((P,B), (QB,A), (a,b,1))
        SA = plane((M,dm), (O,A), (r.add[a][b],0,1))
        MB = plane((E,B), (QB,A), (1,b,1))
        T = plane((P,B), (O,MB), (a,r.mul[a][b],1))
        QP = plane((T,A), (O,B), (0,r.mul[a][b],1))
        SM = plane((QP,dm), (O,A), (r.mul[a][b],0,1))
        CP = plane((O,A), (P,B), P)
        for label, value in ((SA,r.add[a][b]), (SM,r.mul[a][b]), (CP,a)):
            assert r.det(label, B, O) == value
    return intersections, candidate_points, collision_rows


def main():
    rings = [mod(2), mod(4), mod(8), mod(9), quad(2,0,"F2[e]/e^2"),
             quad(3,2,"F9")]
    checks = [check(r) for r in rings]
    print("Rings / affine intersections / candidate points / coincident directions:",
          len(rings), *(sum(c[j] for c in checks) for j in range(3)))
    for r, c in zip(rings, checks):
        print(r.name, *c)


if __name__ == "__main__":
    main()
