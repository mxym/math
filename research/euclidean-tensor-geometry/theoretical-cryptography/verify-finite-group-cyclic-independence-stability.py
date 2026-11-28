"""Finite toy checks for dimension-free finite-group mixing stability.

Matching and finite law checks use integers or exact fractions. Printed entropy
and limiting-constant comparisons are diagnostics, not the proof.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import fsum, log, log1p, sqrt
from random import Random


def comp(total, n):
    if n == 1:
        yield (total,)
    else:
        for a in range(total + 1):
            for rest in comp(total-a, n-1):
                yield (a,) + rest


def graph_check():
    count = no_cover = 0
    for n in range(1, 5):
        edges = [(j,i) for j in range(n) for i in range(n) if j != i]
        perms = tuple(permutations(range(n)))
        for bits in range(1 << len(edges)):
            allowed = set(e for k,e in enumerate(edges) if bits >> k & 1)
            reach = [[(j,i) in allowed for i in range(n)] for j in range(n)]
            for k in range(n):
                for j in range(n):
                    for i in range(n):
                        reach[j][i] |= reach[j][k] and reach[k][i]
            cyclic = {i for i in range(n) if reach[i][i]}
            alt = [p for p in perms if all(i == p[i] or (i,p[i]) in allowed for i in range(n))]
            moved = [{i for i in range(n) if i != p[i]} for p in alt]
            assert set().union(*moved) == cyclic
            no_cover += bool(cyclic) and cyclic not in moved
            count += 1
    assert no_cover > 0
    return count, no_cover


def stabilizer(a):
    q = len(a)
    return {h for h in range(q) if all(a[x] == a[(x-h) % q] for x in range(q))}


def is_coset_uniform(a):
    return len({x for x in a if x}) == 1 and sum(x > 0 for x in a) == len(stabilizer(a))


def exact_pair_check():
    checks = hold = cyc = 0
    for q in (2, 3, 4, 5, 6):
        laws = tuple(comp(3, q))
        pts = tuple(product(range(q), repeat=2))
        for b,c in pts:
            im = [((x+b*y) % q,(c*x+y) % q) for x,y in pts]
            if len(set(im)) != q*q:
                continue
            is_cycle = len({b*x % q for x in range(q)}) == q and len({c*x % q for x in range(q)}) == q
            for a,z in product(laws, repeat=2):
                sa = {x for x in range(q) if a[x] > 0}
                sz = {y for y in range(q) if z[y] > 0}
                law = {p: a[x]*z[y] for (x,y),p in zip(pts, im)}
                mx = [sum(law[x,y] for y in range(q)) for x in range(q)]
                my = [sum(law[x,y] for x in range(q)) for y in range(q)]
                independent = all(9*law[x,y] == mx[x]*my[y] for x,y in pts)
                expect = ({b*(u-v) % q for u in sz for v in sz} <= stabilizer(a)
                          and {c*(u-v) % q for u in sa for v in sa} <= stabilizer(z))
                assert independent == expect
                if independent and is_cycle:
                    assert is_coset_uniform(a) and is_coset_uniform(z)
                    assert {b*x % q for x in stabilizer(z)} == stabilizer(a)
                    cyc += 1
                checks += 1
                hold += independent
    return checks, hold, cyc


def conv(a,b,q):
    out = [0]*q
    for i,j in product(range(q), repeat=2):
        out[(i+j) % q] += a[i]*b[j]
    return out


def leak_check():
    rng = Random(4314)
    checks = prefix = 0
    for _ in range(440):
        q = rng.choice((2,3,5,9))
        seq = []
        for _ in range(rng.randrange(29)):
            e = rng.randrange(5)  # common denominator 64, leak <= 1/16
            w = [64-e]+[0]*(q-1)
            for _ in range(e):
                w[rng.randrange(1,q)] += 1
            seq.append(w)
        s = F(sum(64-w[0] for w in seq),64)
        p = [1]+[0]*(q-1)
        for w in seq:
            p = conv(p,w,q)
        lhs = 1-F(max(p),sum(p))
        assert lhs >= F(3,4)*min(s,F(1,8))
        checks += 1
        prefix += s > F(1,4)
    return checks, prefix


def ent(counts):
    z = sum(counts)
    return fsum(-(n/z)*log(n/z) for n in counts if n)


def star_check():
    # Additive F_3^2.  The two hub-leaf swaps together cover all three
    # coordinates, but cannot occur in the same alternate transversal.
    rng = Random(772)
    pts = tuple(product(range(3), repeat=2))
    ids = {x:i for i,x in enumerate(pts)}
    def add(x,y):
        return tuple((a+b)%3 for a,b in zip(x,y))
    tup = tuple(product(pts, repeat=3))
    im = [(add(add(x,y),z),add(x,y),add(x,z)) for x,y,z in tup]
    assert len(set(im)) == len(tup)
    d = 3*10**7
    checks = 0
    for it in range(48):
        # Independent input laws near three translated copies of H={0}xF_3.
        laws = []
        cosets = []
        for _ in range(3):
            c = rng.randrange(3)
            main = [j for j,p in enumerate(pts) if p[0] == c]
            off = [j for j in range(9) if j not in main]
            p = [0]*9
            for j in main:
                p[j] = d//3
            for _ in range(rng.randrange(20)):
                p[rng.choice(main)] -= 1
                p[rng.choice(off)] += 1
            a,b = rng.sample(main,2)
            tilt = rng.randint(1000,12000)
            p[a] += tilt
            p[b] -= tilt
            assert sum(p) == d
            laws.append(p)
            cosets.append(set(main))
        coords = [[0]*9 for _ in range(3)]
        lhs = 0
        for x,y in zip(tup,im):
            f = tuple(ids[v] for v in x)
            w = laws[0][f[0]]*laws[1][f[1]]*laws[2][f[2]]
            for i in range(3):
                coords[i][ids[y[i]]] += w
            u = d**3//27 if all(f[i] in cosets[i] for i in range(3)) else 0
            lhs += abs(w-u)
        delta = fsum(ent(p)-ent(a) for p,a in zip(coords,laws))
        assert 0 < delta < .0001
        r = sqrt(12*delta)+24*delta
        assert lhs/(2*d**3) <= 4*delta+sqrt(delta/(2*(1-r)*(1-3*r)))
        ts = sum(sum(a[j] for j in range(9) if j not in h) for a,h in zip(laws,cosets))/d
        assert ts <= 4*delta
        for a in laws:
            found = {h for h in pts if sum(abs(a[ids[add(x,h)]]-a[ids[x]]) for x in pts) < d}
            assert found == {x for x in pts if x[0] == 0}
        checks += 1
    return checks


def limits():
    # F_4 with a multiplication table, a^2=a+1.
    a = [0,2,3,1]
    pts = tuple(product(range(4), repeat=2))
    im = [(x^y,x^a[y]) for x,y in pts]
    assert len(set(im)) == 16
    for j in range(4, 14):
        t = 2.0**-j
        de = (1+t)*log1p(t)/2+(1-t)*log1p(-t)/2
        assert abs((t/2)/sqrt(de)-2**-.5) <= t*t/10
        w1 = [2**j+1]*2+[2**j-1]*2
        for k in (0,1):
            marg = Counter()
            for (x,y),out in zip(pts,im):
                marg[out[k]] += w1[x]
            assert len(set(marg.values())) == 1
    for L in (3,8,16,37,50):
        q = 101
        a = [1,1]+[0]*(q-2)
        b = [1]*L+[0]*(q-L)
        z = conv(a,b,q)
        assert z[:L+1] == [1]+[2]*(L-1)+[1]
        assert abs(ent(z)-ent(b)-log(2)/L) < 2e-14
        assert F(q-L,q) > F(1,2)
    return 10, 5


if __name__ == "__main__":
    print("PASS graph / no-disjoint-cover counts:", *graph_check())
    print("PASS exact pair / independence / cyclic independence:", *exact_pair_check())
    print("PASS rational quotient concentration / prefix cases:", *leak_check())
    print("PASS star stability and sparse translation checks:", star_check())
    print("PASS sharpness / triangular diagnostics:", *limits())
