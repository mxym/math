"""Exact classification of 343-word codes in C7^5 with at least two periods.
Python 3.10+, standard library. --representatives emits the 125 nonlinear types.
No external table or file is needed. All arithmetic is integral."""
from argparse import ArgumentParser
from collections import Counter
from itertools import combinations_with_replacement, permutations, product
from math import factorial

F = range(7)
Q = list(product(F, repeat=3))
index = {x: j for j, x in enumerate(Q)}
I = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
N = len(Q)
B5 = factorial(5) * 2**5


def check(test, message):
    if not test:
        raise ValueError(message)


def sign(x):
    return min(tuple(x), tuple(-a % 7 for a in x))


def dot(x, y):
    return sum(a*b for a, b in zip(x, y)) % 7


add = [[index[tuple((a+b) % 7 for a, b in zip(x, y))]
        for y in Q] for x in Q]
neg = [index[tuple(-a % 7 for a in x)] for x in Q]


def inverse_columns(rows):
    """Columns of inverse of 3x3 row matrix; None if singular."""
    X = [list(r) + list(e) for r, e in zip(rows, I)]
    for j in range(3):
        h = next((k for k in range(j, 3) if X[k][j]), None)
        if h is None:
            return None
        X[h], X[j] = X[j], X[h]
        u = pow(X[j][j], -1, 7)
        X[j] = [u*a % 7 for a in X[j]]
        for i in range(3):
            if i != j:
                u = X[i][j]
                X[i] = [(a-u*b) % 7 for a, b in zip(X[i], X[j])]
    return list(zip(*(r[3:] for r in X)))


def kernel_orbit(z):
    R = I + list(z); out = set()
    for basis in permutations(range(5), 3):
        inv = inverse_columns([R[j] for j in basis])
        if inv is None:
            continue
        T = [tuple(dot(a, b) for b in inv) for j, a in enumerate(R) if j not in basis]
        for s in product((1, -1), repeat=3):
            out.add(tuple(sorted(sign(tuple(a*b % 7 for a, b in zip(t, s))) for t in T)))
    return out


def sums(R, ternary):
    W = {0}
    for x in R:
        k = index[x]
        D = (0, k, neg[k]) if ternary else (0, k)
        W = {add[w][u] for w in W for u in D}
    return W


def bits(mask):
    while mask:
        b = mask & -mask
        yield b.bit_length()-1
        mask -= b


def rooted_sets(ok, size, stop=False):
    """Cliques of specified size containing 0 in the compatibility Cayley graph."""
    vertices = sorted(ok); m = len(vertices)
    G = [sum(1 << j for j, v in enumerate(vertices) if add[neg[u]][v] in ok)
         for u in vertices]
    found = set(); nodes = 0

    def visit(mask, prefix):
        nonlocal nodes
        nodes += 1; needed = size-1-len(prefix)
        if mask.bit_count() < needed:
            return
        if needed == 1:
            for j in bits(mask):
                w = tuple(sorted((0, *(vertices[u] for u in prefix), vertices[j])))
                check(w not in found, 'generator repeat')
                found.add(w)
                if stop:
                    return
            return
        # A greedy proper coloring: within each color all pairs are incompatible.
        order = []; colors = []; remaining = mask; color = 0
        while remaining:
            color += 1; layer = remaining
            while layer:
                b = layer & -layer; j = b.bit_length()-1
                order.append(j); colors.append(color); remaining -= b
                layer = (layer-b) & ~G[j]
        for j, color in zip(reversed(order), reversed(colors)):
            if color < needed:
                break
            visit(mask & G[j], (*prefix, j))
            if stop and found:
                return
            mask &= ~(1 << j)

    visit((1 << m)-1, ())
    return found, nodes


def symmetries(z):
    """All linear maps of Q preserving the five signed vector pairs."""
    R = I + list(z); bag = Counter(map(sign, R)); out = set()
    for ix in permutations(range(5), 3):
        for s in product((1, -1), repeat=3):
            M = [tuple(t*a % 7 for a in R[j]) for t, j in zip(s, ix)]
            if inverse_columns(M) is None:
                continue
            cs = list(zip(*M))
            def apply(x):
                return tuple(dot(x, c) for c in cs)
            if Counter(sign(apply(x)) for x in R) == bag:
                out.add(tuple(index[apply(x)] for x in Q))
    return out


def rooted_orbit(w, maps):
    return {tuple(sorted(M[add[neg[c]][a]] for a in w)) for c in w for M in maps}


def is_line(w):
    return any(c and tuple(sorted(add[c][a] for a in w)) == w for c in w)


def in_plane(w):
    return any(all(dot(y, Q[a]) == 0 for a in w) for y in Q[1:])


def admissible_lines(ok):
    L = []
    for x in Q[1:]:
        if next(t for t in x if t) == 1:
            line = tuple(index[tuple(i*t % 7 for t in x)] for i in F)
            if set(line[1:]) <= ok:
                L.append(line)
    return L


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--representatives', action='store_true')
    args = parser.parse_args()
    A = [v for v in Q if v == sign(v)]
    left = {z for z in combinations_with_replacement(A, 2) if len(sums(I+list(z), False)) == 32}
    check(len(left) == 10521, 'admissible presentations')
    reps = []
    while left:
        z = min(left); orbit = kernel_orbit(z)
        check(z in orbit and orbit <= left, 'kernel orbit')
        left -= orbit; reps.append(z)
    check(len(reps) == 83, 'kernel orbit count')

    t = [((0,1,2),(0,1,4)), ((0,1,2),(0,3,2)), ((0,1,2),(1,1,4))]
    expected = [(88,106028160), (9,9878400), (28,32928000)]
    counts = Counter(); labeled = Counter(); proximity = Counter()
    attain = roots = marked = flags = reject_nodes = 0
    for z in reps:
        ok = set(range(N))-sums(I+list(z), True)
        large, n = rooted_sets(ok, 8, stop=True); reject_nodes += n
        check(not large, 'eight cosets')
        W, _ = rooted_sets(ok, 7)
        if not W:
            continue
        attain += 1; roots += len(W)
        L = admissible_lines(ok); maps = symmetries(z)
        check(B5 % len(maps) == 0, 'stabilizer order')
        kernel_count = B5//len(maps)
        while W:
            w = min(W); orbit = rooted_orbit(w, maps)
            check(w in orbit and orbit <= W, 'rooted orbit')
            W -= orbit
            if is_line(w):
                marked += 1; flags += kernel_count * len(orbit)
                continue
            check(in_plane(w), 'nonlinear extremal must be planar in quotient')
            counts[z] += 1; labeled[z] += kernel_count * 49 * len(orbit)
            W0 = set(w)
            best = max(sum(add[c][a] in W0 for a in l) for c in w for l in L)
            proximity[best] += 1
            if args.representatives:
                print('nonlinear', z, [Q[a] for a in w], 'overlap', best*49)
    check((attain,roots,marked,reject_nodes) == (41,5939,57,20566), 'clique census')
    check(set(counts) == set(t) and [(counts[z],labeled[z]) for z in t] == expected,
          'nonlinear classes or labelled counts')
    check(proximity == Counter({3:48,4:53,5:22,6:2}), 'nearest linear coset sizes')

    # The explicit graph code B, now parametrized by *source* F7^3.
    Bforms = I + [(1,1,3),(2,4,1)]
    B = [tuple(dot(q,r) for r in Bforms) for q in Q]
    check(len(set(B)) == 343 and all(any(a not in (0,1,6) for a in b) for b in B[1:]),
          'Baumert-class witness')
    stab = len(symmetries(tuple(Bforms[3:])))
    linear = B5//stab
    check(stab == 2 and flags == 57*linear == 109440, 'unmarked linear classes')
    check(sum(labeled.values()) + 49*linear == 148928640, 'total labelled')
    # Sharp full-dimensional example lifted from the first period plane.
    z = t[0]
    S = [(0,0,0),(1,4,3),(3,2,2),(4,5,4),(5,1,5),(6,4,6)]
    ok = set(range(N))-sums(I+list(z), True); w = [index[x] for x in S]
    check(not in_plane(w) and all(add[neg[a]][b] in ok for a in w for b in w if a != b),
          'full span witness')
    print('PASS: 10521 presentations; 83 plane orbits; 20566 exclusion nodes;')
    print('41 planes attain seven cosets; 5939 rooted sets; 125 nonlinear classes + one affine class.')
    print('Nonlinear families (classes, labelled):', expected)
    print('Closest affine extremal, in blocks of 49:', sorted(proximity.items()))
    print('148928640 labelled extremals; unrestricted affine-span maximum with two periods: 343;')
    print('with full affine span AND two periods: 294 (attained).')


if __name__ == '__main__':
    main()
