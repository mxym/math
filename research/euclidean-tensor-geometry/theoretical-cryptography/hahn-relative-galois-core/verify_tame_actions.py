#!/usr/bin/env python3
"""Finite marked exponent and Frattini examples for the relative Galois core."""
from itertools import product, combinations
from math import lcm

PANELS = (
    (2, (3,)), (3, (2,2)), (3, (2,4)), (5, (2, 2, 2)),
    (2, (3,3)), (2, (3,5)), (3, (2,2,2)), (5, (3, 4)),
    (2, (9,)), (3, (4, 4)), (3, (5, 2)),
)

def core_panels():
    charts = lattice_points = character_pairs = weight_orbits = 0
    for p, moduli in PANELS:
        pool = list(product(*(range(m) for m in moduli)))
        zero = tuple(0 for m in moduli)
        M = lcm(*moduli)
        dimension = len(moduli)
        def plus(a,b):
            return tuple((x+y)%m for x,y,m in zip(a,b,moduli))
        orders = {}
        for a in pool:
            row = [zero]
            q = a
            while q != zero:
                row.append(q)
                q = plus(q,a)
            orders[a] = row
        first = frozenset([zero])
        groups = [first]
        done = {first}
        for H in groups:
            for a in pool:
                if a in H:
                    continue
                V = frozenset(plus(b,c) for b in H for c in orders[a])
                if V not in done:
                    groups.append(V)
                    done.add(V)
        for H in groups:
            hh = sorted(H)
            ix = {a:i for i,a in enumerate(hh)}
            unit = ix[zero]
            D = sorted({tuple(sum(x*y*(M//m) for x,y,m in zip(t,a,moduli))%M
                              for a in hh) for t in pool})
            assert len(H) == len(D) and all(d[unit] == 0 for d in D)
            assert len({tuple(d[ix[a]] for d in D) for a in hh}) == len(H)
            seen_frob = set()
            h_orbits = []
            for a in hh:
                if a in seen_frob:
                    continue
                orb, z = set(), a
                while z not in orb:
                    orb.add(z)
                    z = tuple(p*x % m for x,m in zip(z,moduli))
                seen_frob.update(orb)
                h_orbits.append(orb)
            for mask in range(1 << dimension):
                charts += 1
                free = tuple(i for i in range(dimension) if mask >> i & 1)
                fixed = set(range(dimension)) - set(free)
                h0 = {a for a in H if all(not a[i] for i in fixed)}
                d0 = [d for d in D if all(d[ix[a]] == 0 for a in h0)]
                assert len(d0)*len(h0) == len(D)
                aa = {a for a in H if all(d[ix[a]] == 0 for d in d0)}
                assert aa == h0
                character_pairs += len(D)*len(hh)
                # Enumerate exponent representatives with this fixed denominator.
                # An unmarked nonzero coordinate cannot pass division by p^j
                # for every j. Choose j beyond all sampled valuations.
                height = max(moduli)*3
                cutoff = p**(height.bit_length()+1)
                allowed, scaled = set(), 0
                for a in hh:
                    for shifts in product((-2,-1,0,1), repeat=dimension):
                        num = tuple(x+m*n for x,m,n in zip(a,moduli,shifts))
                        if not (num < zero and any(x%p for x in num)):
                            continue
                        if not all(num[i] % cutoff == 0 for i in fixed):
                            continue
                        allowed.add(a)
                        # Independently check supplies of repeated primitive
                        # exponents at the same tame weight.
                        for j in range(1,5):
                            scale = 1+p*M*j
                            nxt = tuple(scale*x for x in num)
                            assert nxt < num and any(x%p for x in nxt)
                            assert tuple(x % m for x,m in zip(nxt,moduli)) == a
                            scaled += 1
                assert allowed == (h0 if free else set())
                lattice_points += scaled//4
                # Check the orbit/lambda characterization, not using the
                # brute-force representatives to compute the annihilator.
                for orb in h_orbits:
                    assert orb <= h0 or not (orb & h0)
                    assert bool(orb & allowed) == (bool(free) and orb <= aa)
                    weight_orbits += 1
    return charts, lattice_points, character_pairs, weight_orbits

def group_mul_check(elements, mul, one, aut, prime):
    xs = list(elements)
    inv={x: next(y for y in xs if mul(x,y)==one and mul(y,x)==one)
         for x in xs}
    def pp(x, k):
        r = one
        for _ in range(k):
            r = mul(r,x)
        return r
    gens = {pp(x,prime) for x in xs}
    for x,y in product(xs, repeat=2):
        gens.add(mul(mul(x,y),inv[mul(y,x)]))
        assert aut(mul(x,y)) == mul(aut(x),aut(y))
    N = {one}
    queue = [one]
    for x in queue:
        for y in gens:
            u = mul(x,y)
            if u not in N:
                N.add(u)
                queue.append(u)
    assert {aut(x) for x in N} == N
    cosets = {frozenset(mul(x,n) for n in N) for x in xs}
    induced = {Q: frozenset(aut(x) for x in Q) for Q in cosets}
    assert any(induced[Q] != Q for Q in cosets)
    # Count all lifts of a fixed generating pair and independently
    # verify that each such pair generates the full finite p-group.
    tested = 0
    for A,B in combinations(cosets-{frozenset(N)},2):
        a,b = next(iter(A)),next(iter(B))
        line={frozenset(mul(pp(a,j),n) for n in N) for j in range(prime)}
        if B in line:
            continue
        assert len(cosets) == prime**2
        for a,b in product(A,B):
            gen = {one}
            todo = [one]
            for v in todo:
                for u in (a,b):
                    y=mul(v,u)
                    if y not in gen:
                        gen.add(y)
                        todo.append(y)
            assert len(gen) == len(xs)
            tested += 1
    return len(N), len(cosets), tested

def group_cases():
    def quaternion(x,y):
        s,i = x
        t,j = y
        if i == 0 or j == 0:
            return (s*t, i+j)
        if i == j:
            return (-s*t, 0)
        return (s*t if (i,j) in [(1,2),(2,3),(3,1)] else -s*t, 6-i-j)
    def cycle(x):
        s,i = x
        return (s, i%3+1 if i else 0)
    Q8 = list(product((-1,1),range(4)))
    a = group_mul_check(Q8, quaternion, (1,0), cycle, 2)
    assert a == (2,4,12)
    assert all(cycle(cycle(cycle(q))) == q for q in Q8)
    def heisenberg(x,y):
        a,b,c=x
        u,v,w=y
        return (a+u)%3,(b+v)%3,(c+w+a*v)%3
    def negate_xy(q):
        a,b,c=q
        return (-a)%3,(-b)%3,c
    UT = list(product(range(3),repeat=3))
    b = group_mul_check(UT, heisenberg, (0,0,0), negate_xy, 3)
    assert b == (3,9,216)
    assert all(negate_xy(negate_xy(q)) == q for q in UT)
    return a+b

def main():
    print("Tame charts, primitive representatives, character pairings, Frobenius weight orbits:",
          *core_panels())
    print("Q8 and UT3(F3): Frattini orders, quotient orders, generating-pair lifts:",
          *group_cases())

if __name__ == "__main__":
    main()
