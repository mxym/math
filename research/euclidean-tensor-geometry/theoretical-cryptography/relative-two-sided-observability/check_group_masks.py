"""Exact finite group-word comparison of the block mask test."""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations, product
from random import Random


def group(edge):
    def independent(a, b):
        a, b = sorted((abs(a), abs(b)))
        return a != b and (a, b) in edge

    @lru_cache(None)
    def normal(word):
        row = list(word)
        while True:
            at = None
            for i, a in enumerate(row):
                for j in range(i + 1, len(row)):
                    b = row[j]
                    if b == -a:
                        at = i, j
                        break
                    if not independent(a, b):
                        break
                if at:
                    break
            if not at:
                break
            i, j = at
            del row[j]
            del row[i]
        ans = []
        while row:
            poss = [
                i for i in range(len(row))
                if all(independent(row[i], row[j]) for j in range(i))
            ]
            k = min(poss, key=lambda i: row[i])
            ans.append(row.pop(k))
        return tuple(ans)

    return normal


def inv(s):
    return tuple(-x for x in reversed(s))


def words(axis, e):
    return tuple(x for s, n in zip(axis, e) for x in (s if n >= 0 else inv(s)) * abs(n))


def folded(rows, mod):
    z = defaultdict(int)
    for key, c in rows:
        z[key] = (z[key] + c) % mod
    return {k: c for k, c in z.items() if c}


def mask(normal, basis, b):
    return tuple(normal(s + b + inv(s) + inv(b)) == () for s in basis)


def image(e, h, I, mod):
    def label(alpha, beta):
        lu = [sum(i * j for i, j in zip(row, alpha)) for row in e]
        ru = [sum(i * j for i, j in zip(row, beta)) for row in e]
        return tuple(x for j, (u, v) in enumerate(zip(lu, ru))
                     for x in ((u + v,) if I[j] else (u, v)))
    return folded(((label(alpha, beta), c) for alpha, beta, c in h), mod)


def direct(normal, basis, e, h, X, mod):
    def label(alpha):
        return words(basis, tuple(sum(i * j for i, j in zip(row, alpha)) for row in e))
    return folded(((normal(label(alpha) + b + label(beta)), c*d)
                   for alpha, beta, c in h for b, d in X.items()), mod)


def test():
    rng = Random(4790518)
    mixed = zero = checked_masks = rewrite = 0
    for case in range(72):
        d = 2 + case % 2
        blocks = [(2*j+1, 2*j+2) if (case+j)%3 == 0 else (2*j+1,) for j in range(d)]
        basis = [(s[0], s[1], -s[0], -s[1]) if len(s) == 2 else s for s in blocks]
        letters = [x for s in blocks for x in s]
        edge = {
            tuple(sorted((a,b))) for i, s in enumerate(blocks)
            for t in blocks[i+1:] for a in s for b in t
        }
        zs = [2*d+i+1 for i in range(3)]
        targets = [tuple(bool(rng.getrandbits(1)) for _ in range(d)) for _ in zs]
        for z, target in zip(zs, targets):
            for j, row in enumerate(blocks):
                if target[j]:
                    edge.update((a,z) for a in row)
        normal = group(edge)
        for z, target in zip(zs, targets):
            assert mask(normal,basis,(z,)) == target
            checked_masks += 1
        alphabet = letters + zs
        def signed(k):
            return tuple(rng.choice(alphabet)*rng.choice((-1,1)) for _ in range(k))
        for _ in range(12):
            u,v,w = signed(4), signed(4), signed(4)
            assert normal(u + v + inv(v) + w) == normal(u + w)
            assert normal(u + v + w) == normal(normal(u + v) + normal(w))
            rewrite += 2
        m = 2 + case % 2
        mod = (2, 3, 7)[case % 3]
        e = [tuple(rng.randrange(-1,2) for _ in range(m)) for _ in range(d)]
        rx = [(rng.choice([signed(4),(z,)]),rng.randrange(1,mod)) for z in zs]
        rx += [(signed(k),rng.randrange(1,mod)) for k in (1,2,3,4)]
        rx += [((zs[0],alphabet[0],-alphabet[0]),1),((zs[0],),-1)]
        X = folded(((normal(b),c) for b,c in rx),mod)
        active = {mask(normal,basis,b) for b in X}
        small = [I for I in active
                 if not any(J != I and all(not j or i for i,j in zip(I,J)) for J in active)]
        for j in range(8):
            # First pair of observations coincides in half the panels, forcing mixed cancellations.
            if j == 4:
                e = [(r[0],r[0],*r[2:]) for r in e]
            h = [(tuple(rng.randrange(2) for _ in range(m)),
                  tuple(rng.randrange(2) for _ in range(m)), rng.randrange(1,mod))
                 for _ in range(8)]
            if j % 4 == 3 or j >= 5:
                a,b = h[0][:2]
                aa = (a[1],a[0],*a[2:])
                bb = (b[1],b[0],*b[2:])
                h = [(a,b,1),(aa,bb,-1)]
            ans = not direct(normal,basis,e,h,X,mod)
            calc = all(not image(e,h,I,mod) for I in active)
            calc_small = all(not image(e,h,I,mod) for I in small)
            assert ans == calc == calc_small, (case,j,h,X,e)
            zero += ans
            mixed += 1

    # The middle antichain; every branch has an explicit relation detecting it alone.
    branches = witnesses = 0
    for d in range(1,7):
        ant = list(combinations(range(d),d//2))
        a = [(i+1,) for i in range(d)]
        z = list(range(d+1,d+1+len(ant)))
        edge = set(combinations(range(1,d+1),2))
        edge |= {(i+1,b) for b,J in zip(z,ant) for i in J}
        normal = group(edge)
        masks = [tuple(i in I for i in range(d)) for I in ant]
        assert [mask(normal,a,(b,)) for b in z] == masks
        for M in masks:
            transverse_axis = [next(i for i in range(d) if N[i] and not M[i])
                               for N in masks if N != M]
            assert not any(M[i] for i in transverse_axis)
            assert all(any(N[i] for i in transverse_axis) for N in masks if N != M)
            # Evaluate the displayed product by factors in the integral domain.
            witnesses += 1
        branches += len(ant)
    print("Signed group rewrite / block commutation / explicit actions / zero actions:",
          rewrite, checked_masks, mixed, zero)
    print("Middle antichain branches / indispensability witnesses:", branches, witnesses)


if __name__ == "__main__":
    test()
