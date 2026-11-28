"""Exhaust finite 2x2 scalar-quotient modules and count tuple orbits."""
from collections import Counter, deque
from functools import lru_cache
from fractions import Fraction as F
from itertools import product


def bits(mask):
    while mask:
        t = mask & -mask
        yield t.bit_length()-1
        mask -= t


def check(r, e, q, dual=False):
    add = [[a^b if dual else (a+b)%r for b in range(r)] for a in range(r)]
    mul = [[((a&1)*(b&1) ^ ((a>>1)*(b&1) ^ (a&1)*(b>>1))<<1)
            if dual else a*b%r for b in range(r)] for a in range(r)]
    # a + p b for F_2[t]/t^2 is encoded by two bits, not a Z/4 ring.
    assert all(0 <= c < r for row in mul for c in row)
    triples = list(product(range(r), repeat=3))
    ident = {x:i for i, x in enumerate(triples)}
    full = (1 << len(triples))-1
    cc, units, multiples = [], [], []
    nonunits = ({0, 2} if dual else {v for v in range(r) if v % q == 0})
    gaps = {t for t in range(r) if (t % q**(e//2) == 0)}
    centerband = 0
    for i, x in enumerate(triples):
        b, c, u = x
        m = 0
        for j, y in enumerate(triples):
            d, f, v = y
            if mul[b][f] == mul[c][d] and mul[b][v] == mul[u][d] and mul[c][v] == mul[u][f]:
                m |= 1 << j
        cc.append(m)
        units.append(sum(((mul[s][add[s][u]] ^ mul[b][c]) if dual else
                          (mul[s][add[s][u]]-mul[b][c]) % r) not in nonunits
                         for s in range(r)))
        multiples.append(set(tuple(mul[a][z] for z in x) for a in range(r)))
        if all(v in gaps for v in x):
            centerband |= 1 << i

    start = 1
    queue = deque([start])
    centralizer = {start: full}
    while queue:
        A = queue.popleft()
        CA = centralizer[A]
        columns = [triples[i] for i in bits(A)]
        remaining = CA & ~A
        while remaining:
            t = (remaining & -remaining).bit_length()-1
            B = 0
            for x in multiples[t]:
                for y in columns:
                    B |= 1 << ident[tuple(add[a][b] for a,b in zip(x,y))]
            assert A & B == A
            if B not in centralizer:
                centralizer[B] = CA & cc[t]
                queue.append(B)
            remaining &= ~(1 << t)

    maxdim = (e//2)*5 + (e%2)*2
    top = [A for A in centralizer if A.bit_count()*r == q**maxdim]
    assert len(top) == (q*q+q+1 if e%2 else 1)
    G = sum(units)
    assert G == q**(4*(e-1))*(q*q-1)*(q*q-q)
    maxc = F(sum(sum(units[i] for i in bits(A)) for A in top), G)
    assert maxc == F(len(top)*(q-1)*q**(maxdim-1),G)

    group_hist = Counter()
    for A, n in zip(cc, units):
        group_hist[A] += n
    @lru_cache(None)
    def rec(A, k):
        if not k:
            return 1
        hist = Counter(A & cc[i] for i in bits(A))
        return sum(mult*rec(B,k-1) for B,mult in hist.items())
    orbit_values = [F(r**k * sum(n*rec(A,k) for A,n in group_hist.items()),G)
                    for k in range(maxdim+4)]
    assert all(v.denominator == 1 for v in orbit_values)
    # Recover the exact exponential-polynomial coefficients from values
    # by Lagrange dual polynomials, not via the predicted layer counting.
    nodes = [q**i for i in range(maxdim+1)]
    beta = []
    for i,y in enumerate(nodes):
        a = [F(1)]
        d = 1
        for z in nodes:
            if z == y:
                continue
            b = [F(0)]*(len(a)+1)
            for j,v in enumerate(a):
                b[j] -= z*v
                b[j+1] += v
            a = b
            d *= y-z
        beta.append(sum(v*x for v,x in zip(a,orbit_values))/d)
    assert all(sum(c*x**k for c,x in zip(beta,nodes)) == v for k,v in enumerate(orbit_values))
    assert beta[-1] == maxc
    if e % 2 == 0:
        outside = [A for A in centralizer if A & ~centerband and
                   A.bit_count()*r == q**(maxdim-1)]
        assert all(not (A & ~centerband) or A.bit_count()*r <= q**(maxdim-1)
                   for A in centralizer)
        assert len(outside) == q**2*(q*q+q+1)
        assert beta[-2] == F(sum(sum(units[i] for i in bits(A)) for A in outside),G)
        assert beta[-2] == (F(q,q-1) if e == 2 else F(len(outside)*(q-1)*q**(maxdim-2),G))
    else:
        outside = []
    return (len(centralizer), len(top), len(outside), str(beta[-1]), str(beta[-2]),
            tuple(int(v) for v in orbit_values[:4]))


if __name__ == "__main__":
    for name, r,q,e,dual in (("Z4",4,2,2,False), ("F2dual",4,2,2,True),
                             ("Z8",8,2,3,False), ("Z9",9,3,2,False), ("Z16",16,2,4,False)):
        print(name,check(r,e,q,dual))
