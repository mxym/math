#!/usr/bin/env python3
"""Finite exact tests for FactorWeakCoreReadout.md (standard library only)."""
from fractions import Fraction as F
from itertools import combinations
from random import Random


def subsets(seq):
    seq = tuple(seq)
    return (s for k in range(len(seq)+1) for s in combinations(seq, k))


def gate(p, angle, control=None):
    """Real rational rotation, possibly controlled; column-vector meaning."""
    a = (1-angle*angle)/(1+angle*angle)
    b = 2*angle/(1+angle*angle)
    return (p, a, b, control)


def support(g):
    p, a, b, c = g
    return {p} if c is None else {p, c}


def run_gate(v, g, adjoint=False):
    p, a, b, c = g
    if adjoint:
        b = -b
    w = v[:]
    for i in range(len(v)):
        j = i ^ (1 << p)
        if i < j and (c is None or (i >> c)&1):
            w[i], w[j] = a*v[i]-b*v[j], b*v[i]+a*v[j]
    return w


def apply_pauli(v, p):
    x, z = p
    return [(-1)**((z & (i^x)).bit_count() & 1)*v[i^x]
            for i in range(len(v))]


def poly_monomials(n, word, pauli, permitted, keep_strong):
    # For each activated monomial simulate just that term, not the ratio or
    # its polymer split. Occurrences have independent interpolation switches.
    out = [F(0)]*(len(permitted)+1)
    for act in subsets(permitted):
        active = set(act)
        v = [F(1)] + [F(0)]*((1 << n)-1)
        for kind, idx, g, adjoint in word:
            if kind == "P":
                v = apply_pauli(v, pauli)
            elif kind == "strong":
                if keep_strong:
                    v = run_gate(v, g, adjoint)
            elif idx in active:
                v = [x-y for x, y in zip(run_gate(v, g, adjoint), v)]
        out[len(act)] += v[0]
    return out


def series_log(d, kmax):
    c = [F(0)]*(kmax+1)
    d = d+[F(0)]*(kmax+1)
    assert d[0] == 1
    for k in range(1, kmax+1):
        c[k] = d[k]-sum((j*c[j]*d[k-j] for j in range(1, k)), F(0))/k
    return c


def series_ratio(n, d, kmax):
    r = [F(0)]*(kmax+1)
    n, d = n+[F(0)]*(kmax+1), d+[F(0)]*(kmax+1)
    assert d[0] == 1
    for k in range(kmax+1):
        r[k] = n[k]-sum(d[k-j]*r[j] for j in range(k))
    return r


def val(p, t):
    return sum(x*t**i for i, x in enumerate(p))


def components(vertices, graph):
    cs = []
    todo = set(vertices)
    while todo:
        c = {todo.pop()}
        while 1:
            more = {v for i in c for v in graph[i] if v in todo}
            if not more:
                break
            c |= more
            todo -= more
        cs.append(c)
    return cs


def make_word(forward):
    word, supports, core = [], [], set()
    def record(item, adjoint):
        label, g = item
        if label == "weak":
            idx = len(supports)
            supports.append(support(g))
        else:
            idx = None
            core.update(support(g))
        word.append((label, idx, g, adjoint))
    for item in forward:
        record(item, False)
    word.append(("P", None, None, False))
    for item in reversed(forward):
        record(item, True)
    graph = [set(j for j, other in enumerate(supports)
                 if j != i and bool(other & here))
             for i, here in enumerate(supports)]
    return word, supports, core, graph


def check_small_cases():
    rng = Random(28)
    for trial in range(12):
        r = lambda: F(rng.choice((-1, 1)), 6000)
        q = rng.randrange(4)
        coregate = gate(q, F(2, 3), (q+1)%4 if trial%2 else None)
        future = gate((q+1)%4, F(-3, 5), q)
        weak = [gate((q+2)%4, r()), gate((q+3)%4, r(), (q+2)%4),
                gate(q if trial%3 else (q+3)%4, r())]
        chronological = [("weak", weak[0]), ("strong", coregate),
                         ("weak", weak[1]), ("strong", future),
                         ("weak", weak[2])]
        word, supports, core, graph = make_word(chronological)
        # Real Hermitian tensor Paulis (disjoint X and Z lists).
        x = rng.randrange(16) if trial%4 else 0
        z = rng.randrange(16) & ~x
        flip = {j for j in range(4) if (x >> j)&1}
        marks = {i for i, support_i in enumerate(supports)
                 if support_i & (core | flip)}
        universe = tuple(range(len(supports)))
        allsets = list(subsets(universe))
        delta = max(map(len, graph))
        rho = F(1, 4*(delta+1))
        kmax = 4
        nums = {s: poly_monomials(4, word, (x,z), s, True) for s in allsets}
        dens = {s: poly_monomials(4, word, (0,z), s, False) for s in allsets}
        lseries = {s: series_log(dens[s], kmax) for s in allsets}
        rseries = {s: series_ratio(nums[s], dens[s], kmax) for s in allsets}
        for inp, cond in ((lseries, lambda cs: len(cs) == 1),
                          (rseries, lambda cs: all(c & marks for c in cs))):
            result = [F(0)]*(kmax+1)
            for t in allsets:
                pcs = components(t, graph)
                for k in range(kmax+1):
                    coeff = sum((-1)**(len(t)-len(s))*inp[s][k]
                                for s in subsets(t))
                    if len(t) <= k and cond(pcs):
                        result[k] += coeff
                    else:
                        assert coeff == 0
            assert result == inp[universe]

        # Check the full ordered physical scalar against direct unitary
        # evolution at t=1, and verify splitting and ratios at a different t.
        psi = [F(1)]+[F(0)]*15
        for label, g in chronological:
            psi = run_gate(psi, g)
        exact = sum(a*b for a, b in zip(psi, apply_pauli(psi, (x,z))))
        assert val(nums[universe], F(1)) == exact
        test = F(2) if trial%2 else F(-3, 2)
        den = {s: val(dens[s], test) for s in allsets}
        assert all(den.values())
        for s in allsets:
            for i in s:
                smaller = tuple(j for j in s if j != i)
                assert abs(den[s]/den[smaller]-1) <= rho
        assert abs(val(nums[universe], test)/den[universe]) <= 2**len(marks)
        split = F(0)
        for b in allsets:
            if all(c & marks for c in components(b, graph)):
                w = nums[b][-1]*test**len(b)
                banned = set(b) | marks
                for j in b:
                    banned |= graph[j]
                rest = tuple(j for j in universe if j not in banned)
                split += w*den[rest]
        assert split == val(nums[universe], test)
    print("12 exact interleaved-core words: normalized coefficients, signed readout, marked split, deletion ratios")


def check_off_diagonal():
    for n in range(1, 9):
        theta = F(1, 4000)
        _, a, b, _ = gate(0, theta)
        beta = F(1, 800)
        # Frobenius bound certifies the rotation is weak at overlap degree 1.
        assert 2*((a-1)**2+b*b) <= beta**2 <= F(1, 256)**2
        for count in range(1, n+1):
            actual = (2*a*b)**count  # X on these sites; others identity.
            assert abs(actual) <= ((1+beta)**2-1)**count <= F(1, 2)**count
    print("36 exact off-diagonal defect-count checks")


if __name__ == "__main__":
    check_small_cases()
    check_off_diagonal()
