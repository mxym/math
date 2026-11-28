#!/usr/bin/env python3
"""Exact small replay of product-table compression and programmable blank tests."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError("Run the exact checks without -O.")


def eye(n):
    return [[Q(i == j) for i in range(n)] for j in range(n)]


def ortho(n, rng):
    m = eye(n)
    for _ in range(n + 1):
        i, j = rng.sample(range(n), 2)
        u = rng.choice([Q(-3), Q(2), Q(1, 2), Q(1, 3)])
        c, s = (1-u*u)/(1+u*u), 2*u/(1+u*u)
        aa, bb = m[i], m[j]
        m[i] = [c*a+s*b for a, b in zip(aa, bb)]
        m[j] = [-s*a+c*b for a, b in zip(aa, bb)]
    return m


def nozeros(a):
    return {z: v for z, v in a.items() if v}


def move(adapter, state):
    out = defaultdict(Q)
    for (reg, table), a in state.items():
        for k, row in enumerate(adapter):
            out[k, table] += row[reg] * a
    return nozeros(out)


def extract(z, d):
    f = any(a == z for a, _ in d)
    j = sum(a < z for a, _ in d)
    if f:
        w = d[j][1]
        out = d[:j] + d[j+1:]
    else:
        w = 0
        out = d
    assert j == sum(a < z for a, _ in out)
    assert bool(w) == f and all(k != z for k, _ in out)
    return out, w


def insert(z, d, w):
    j = sum(a < z for a, _ in d)
    assert all(k != z for k, _ in d)
    return d[:j] + ((z, w),) + d[j:] if w else d


def small_query(state, unitary, number):
    out = defaultdict(Q)
    for (reg, table), amp in state.items():
        z, b = divmod(reg, 2)
        r = unitary[z]
        d, a = extract(z, table)
        assert insert(z, d, a) == table
        for work, row in enumerate(r):
            c = row[a]
            if c:
                b1 = b ^ (work & 1)
                for finish, v in enumerate(row):
                    if v:
                        ds = insert(z, d, finish)
                        assert extract(z, ds) == (d, finish)
                        assert len(ds) <= number
                        out[2*z+b1, ds] += amp*c*v
    return nozeros(out)


def table_query(state, f):
    return {(reg ^ f[reg//2], tab): a for (reg, tab), a in state.items()}


def outer_density(state):
    ds = defaultdict(dict)
    for (z, tab), amp in state.items():
        ds[tab][z] = amp
    out = defaultdict(Q)
    for v in ds.values():
        for z, a in v.items():
            for y, b in v.items():
                out[z, y] += a*b
    return nozeros(out)


def folded_compare():
    rng = Random(19935834)
    comparisons = 0
    for addresses, cell_dim, q in [(2, 2, 1), (3, 2, 4), (2, 4, 5), (3, 4, 3)]*4:
        u = [ortho(cell_dim, rng) for _ in range(addresses)]
        p = [sum(a[0]**2 for a in r[1::2]) for r in u]
        outer = [ortho(2*addresses, rng) for _ in range(q+1)]
        state = {(0, ()): Q(1)}
        cs = [state]
        for j, r in enumerate(outer[:-1], 1):
            state = small_query(move(r, state), u, j)
            cs.append(state)
        mix_initials = [defaultdict(Q) for _ in range(q+1)]
        mix_final = defaultdict(Q)
        total_prob = 0
        for f in product((0, 1), repeat=addresses):
            weight = Q(1)
            for j, bit in enumerate(f):
                weight *= p[j] if bit else 1-p[j]
            total_prob += weight
            st = {(0, ()): Q(1)}
            for j, gate in enumerate(outer[:-1], 1):
                st = table_query(move(gate, st), f)
                for ij, v in outer_density(st).items():
                    mix_initials[j][ij] += weight*v
            for ij, v in outer_density(move(outer[-1], st)).items():
                mix_final[ij] += weight*v
        assert total_prob == 1
        for j in range(1, q+1):
            assert outer_density(cs[j]) == nozeros(mix_initials[j])
        assert outer_density(move(outer[-1], state)) == nozeros(mix_final)
        comparisons += q + 1
    return comparisons



def slot_remove(slots, scratch, z):
    blank = (0, 0, 0)
    ss = slots[:]
    f = any(oc and key == z for oc, key, _ in ss)
    j = sum(oc and key < z for oc, key, _ in ss)
    if f:
        oc, key, w = ss[j]
        assert oc == 1 and key == z and scratch == 0
        ss[j], scratch = (oc ^ 1, key ^ z, scratch), w
        assert ss[j] == blank
        for t in range(j, len(ss)-1):
            ss[t], ss[t+1] = ss[t+1], ss[t]
    j -= sum(oc and key < z for oc, key, _ in ss)
    f ^= bool(scratch)
    assert j == f == 0
    return ss, scratch


def slot_restore(slots, scratch, z):
    blank = (0, 0, 0)
    ss = slots[:]
    f = bool(scratch)
    j = sum(oc and key < z for oc, key, _ in ss)
    if f:
        assert ss[-1] == blank
        for t in range(len(ss)-2, j-1, -1):
            ss[t], ss[t+1] = ss[t+1], ss[t]
        oc, key, w = ss[j]
        assert (oc, key, w) == blank
        ss[j], scratch = (oc ^ 1, key ^ z, scratch), w
    j -= sum(oc and key < z for oc, key, _ in ss)
    f ^= any(oc and key == z for oc, key, _ in ss)
    assert j == f == scratch == 0
    return ss

def dictionary_replay():
    cases = 0
    for d in product(range(3), repeat=7):
        state = tuple((z, w) for z, w in enumerate(d) if w)
        slots = [(1,k,w) for k,w in state] + [(0,0,0)]*(7-len(state))
        for z in range(7):
            exc, val = extract(z, state)
            sparse, value = slot_remove(slots, 0, z)
            assert tuple((k,w) for oc,k,w in sparse if oc) == exc and value == val
            assert slot_restore(sparse, value, z) == slots
            assert val == d[z] and insert(z, exc, val) == state
            for new in range(3):
                expected = d[:z] + (new,) + d[z+1:]
                modified = insert(z, exc, new)
                assert modified == tuple((k, v) for k, v in enumerate(expected) if v)
                assert tuple((k,w) for oc,k,w in slot_restore(sparse,new,z) if oc) == modified
                cases += 1
    return cases


def cyclic(w, b, m):
    vec = {inds: w[inds[0]] * prod(b[i] for i in inds[1:])
           for inds in product((0, 1), repeat=m)}
    vec = nozeros(vec)
    p = defaultdict(Q)
    for s, c in vec.items():
        for j in range(m):
            p[s[j:] + s[:j]] += c/m
    p = nozeros(p)
    assert all(p.get(s, 0) == p.get(s[1:] + s[:1], 0) for s in p)
    return vec, p


def prod(l):
    r = Q(1)
    for g in l:
        r *= g
    return r


def vector_diff(a, b, scalar=1):
    return nozeros({i: a.get(i, 0) - scalar*b.get(i, 0) for i in set(a) | set(b)})


def normalize_examples():
    k = 0
    for m in (2, 3, 4, 5, 8):
        for u in (Q(0), Q(2), Q(1, 2), Q(1, 3)):
            beta = ((1-u*u)/(1+u*u), 2*u/(1+u*u))
            perp = (-beta[1], beta[0])
            assert sum(g*g for g in beta) == sum(g*g for g in perp) == 1
            vblank, pblank = cyclic(beta, beta, m)
            assert vblank == pblank
            vperp, pperp = cyclic(perp, beta, m)
            assert sum(g*g for g in pperp.values()) == Q(1,m)
            rperp = vector_diff(vperp, pperp, 2)
            assert sum(g*g for g in vector_diff(rperp, vperp).values()) == Q(4,m)
            k += 1
    return k


def product_noise_examples():
    rng = Random(48936)
    cases = 0
    for q in (1, 2, 4):
        for _ in range(16):
            f0 = [rng.randrange(2) for _ in range(3)]
            eta = Q(1, 30*q*q)
            rates = [eta*rng.randrange(5)/4 for _ in range(3)]
            aa = [ortho(6, rng) for _ in range(q+1)]

            def outcome(f):
                st = {(0, ()): Q(1)}
                for a in aa[:-1]:
                    st = table_query(move(a, st), f)
                return sum(v*v for (r, _), v in move(aa[-1], st).items() if r & 1)

            noisy = Q(0)
            for f in product((0, 1), repeat=3):
                p = prod(r if f[j] != f0[j] else 1-r for j, r in enumerate(rates))
                noisy += p*outcome(f)
            assert abs(noisy-outcome(f0)) <= 4*q*q*eta
            cases += 1
    return cases


def main():
    d = dictionary_replay()
    a = folded_compare()
    r = normalize_examples()
    n = product_noise_examples()
    assert (d,a,r,n) == (45927,68,20,48)
    print("PASS", d, "record updates;", a, "reduced-density comparisons;",
          r, "programmable reflections;", n, "product noise checks")


if __name__ == "__main__":
    main()
