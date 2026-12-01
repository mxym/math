#!/usr/bin/env python3
"""Exact finite checks of the coherent Bell compilation and record limit."""
from fractions import Fraction as F
from itertools import product
from random import Random


def bit(x, i):
    return (x >> i) & 1


def dot(x, y):
    return (x & y).bit_count() & 1


def ph(x):
    return int(x == 7)


def apply(v, g):
    kind, *i = g
    out = [0]*len(v)
    for x, w in enumerate(v):
        if not w:
            continue
        if kind == "h":
            k = i[0]
            y = x & ~(1 << k)
            out[y] += w
            out[y | (1 << k)] += w*(-1)**bit(x, k)
        elif kind == "cx":
            out[x ^ (bit(x, i[0]) << i[1])] += w
        elif kind == "x":
            out[x ^ (1 << i[0])] += w
        elif kind == "cz":
            out[x] += w*(-1)**(bit(x, i[0]) & bit(x, i[1]))
        elif kind == "ccz":
            out[x] += w*(-1)**(bit(x, i[0]) & bit(x, i[1]) & bit(x, i[2]))
        else:
            raise AssertionError(g)
    return out


def test_native():
    d = 8
    data, a, t = list(range(3)), list(range(3,6)), list(range(6,9))
    resource = [("h", j) for j in a] + [("cx", j, k) for j,k in zip(a,t)]
    resource += [("ccz", *t)]
    bell = [("cx", j, k) for j,k in zip(data,a)] + [("h", j) for j in data]
    corr = [("cz", a[i], data[i]) for i in range(3)]
    corr += [("cz", data[i], t[i]) for i in range(3)]
    for i in range(3):
        j, k = ({0, 1, 2}-{i})
        corr += [("ccz", a[i], t[j], t[k]), ("ccz", a[j], a[k], t[i])]
    corr += [("ccz", *a)] + [("cx", j, k) for j,k in zip(a,t)]
    for q in range(d):
        v = [int(i == q) for i in range(d**3)]
        for g in resource+bell:
            v = apply(v,g)
        expected = [0]*(d**3)
        for aa, bb in product(range(d),repeat=2):
            expected[bb + d*aa + d*d*(q^aa)] = (-1)**(dot(bb,q)^ph(q^aa))
        assert v == expected
        assert sum(x*x for x in v) == d*d
        for g in corr:
            v = apply(v,g)
        expected = [0]*(d**3)
        for aa, bb in product(range(d),repeat=2):
            expected[bb+d*aa+d*d*q] = (-1)**ph(q)
        assert v == expected

    # Keep an old frame (A,B), then remove its product with the new Bell frame,
    # including the global Pauli phase in a fixed coherent record.
    for A,B,a,b,q in product(range(d),repeat=5):
        x = q ^ A ^ a
        raw_phase = dot(B,q) ^ dot(b,q ^ A) ^ ph(x)
        u,v = a ^ A,b ^ B
        repair_phase = dot(u,v) ^ dot(v,x) ^ ph(x)^ph(x ^ u)^dot(b,A)
        assert x ^ u == q and raw_phase ^ repair_phase == ph(q)

    # Optimize over every Pauli replacement on fixed records; shifts must match
    # for nonzero Choi overlap, so only the replacement phase remains to test.
    vals = []
    for a,b in product(range(d),repeat=2):
        coeffs = [sum((-1)**(dot(b,x)^ph(x^a)^dot(v,x^a)^ph(x))
                      for x in range(d)) for v in range(d)]
        val = max(F(c*c,d*d) for c in coeffs)
        assert val == (1 if a == 0 else F(1,4))
        vals.append(val)
    assert sum(vals)/len(vals) == F(11,32)
    print("native coherent CCZ and uniform records; all cross-round frame signs; optimal Pauli fidelity 11/32")


def allzero(n, word):
    v = [1]+[0]*((1 << n)-1)
    for g in word:
        v = apply(v,g)
    return v


def test_return_word():
    n, out = 3, 0
    rng = Random(12012026)
    for _ in range(32):
        C = [rng.choice([("h",i) for i in range(n)] +
                        [("cx",i,j) for i in range(n) for j in range(n) if i != j]
                        + [("ccz",0,1,2)]) for _ in range(12)]
        h = sum(g[0]=="h" for g in C)
        v = allzero(n,C)
        p = F(sum(x*x for i,x in enumerate(v) if bit(i,out)),1 << h)
        U = C+[("x",out),("cx",out,n),("x",out)]+list(reversed(C))
        ret = allzero(n+1,U)
        assert F(ret[0],1 << h) == p
        assert F(ret[0]*ret[0],1 << (2*h)) == p*p
    print("native complete-family return amplitude p and physical probability p^2")


def test_record_bound():
    # Fixed input zero under identity teleport: conditioned on a rank-one
    # record amplitude vector w, the receiver amplitude is (1/d) sum_b w[a,b].
    d = 4
    d2 = d*d
    for M in range(1,d+1):
        # Project onto any of M shift labels, then retract each shift on data.
        masses = [sum(F(1,d2) for _b in range(d)) for _a in range(M)]
        assert sum(masses) == F(M,d)
    # Explicit coherent record instrument using rotated computational labels.
    basis = [[F(int(i == j)) for i in range(d2)] for j in range(d2)]
    for (j,k) in [(0,1),(4,8),(2,13),(1,12),(8,11),(13,15)]:
        a,b = basis[j],basis[k]
        basis[j] = [(3*x+4*y)/5 for x,y in zip(a,b)]
        basis[k] = [(-4*x+3*y)/5 for x,y in zip(a,b)]
    rm = [[sum(w[a*d+b] for b in range(d))/d for a in range(d)] for w in basis]
    for a,b in product(range(d),repeat=2):
        assert sum(u[a]*u[b] for u in rm) == F(a==b,d)
    for M in range(1,9):
        targets = [(i*i+1)%d for i in range(M)]
        assert sum(w[a]**2 for w,a in zip(rm,targets)) <= F(len(set(targets)),d)
    # The normalized Choi basis contains all distinct Pauli operators; thus a
    # rank-one record in their basis has success 1/d^2 and target overlap w[0]^2.
    for w in basis:
        branch = sum((c/d)**2 for c in w)
        joint_target = (w[0]/d)**2
        assert branch == F(1,d2) and joint_target <= F(1,d2)
    print("fixed-input Pauli twirl, coherent record-choice bounds and Choi normalization")


if __name__ == "__main__":
    test_native()
    test_return_word()
    test_record_bound()
