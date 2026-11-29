#!/usr/bin/env python3
"""Standard-library finite replay for quadratic-local-uniformity.md.

Exact small prime-field arithmetic only; the proof covers all finite fields.
No sampling-based test is used to infer the complexity conclusions.
"""
from collections import Counter
from fractions import Fraction
from itertools import product
import random


def dot(a, b, p):
    return sum(x*y for x, y in zip(a, b)) % p


def matrix(M, a, p):
    return tuple(dot(row, a, p) for row in M)


def nullspace(M, n, p):
    A = [list(row) for row in M]
    piv = []
    for i in range(n):
        k = len(piv)
        row = next((j for j in range(k, len(A)) if A[j][i] % p), None)
        if row is None:
            continue
        A[k], A[row] = A[row], A[k]
        z = pow(A[k][i], -1, p)
        A[k] = [x*z % p for x in A[k]]
        for j in range(len(A)):
            if j != k and A[j][i]:
                z = A[j][i]
                A[j] = [(x-z*y) % p for x,y in zip(A[j], A[k])]
        piv.append(i)
    ans = []
    for i in range(n):
        if i not in piv:
            a = [0]*n
            a[i] = 1
            for k, j in enumerate(piv):
                a[j] = -A[k][i] % p
            ans.append(tuple(a))
    return ans


def prune(C, N, p):
    n = len(N)
    R = list(C)
    while True:
        V = nullspace(R, n, p)
        forced = [row for i, row in enumerate(N)
                  if all(v[i] == 0 for v in V)
                  and any(dot(row, v, p) for v in V)]
        if not forced:
            return V
        R += forced


def stepwise_checks():
    rng = random.Random(50916)
    law_checks = 0
    poly_checks = 0
    for p, n, reps in ((2, 2, 100), (2, 3, 140), (2, 4, 30),
                      (3, 2, 90), (3, 3, 45), (5, 2, 65)):
        values = list(product(range(p), repeat=n))
        for _ in range(reps):
            r = rng.randrange(3 if p < 5 else 2)
            C = [tuple(rng.randrange(p) for _ in range(n)) for _ in range(r)]
            N = [tuple(rng.randrange(p) for _ in range(n)) for _ in range(n)]
            W = {a for a in values if any(a) and not any(matrix(C, a, p))
                 and all(x or not y for x,y in zip(a, matrix(N, a, p)))}
            lines = {a for a in W if next(x for x in a if x) == 1}
            assert len(W) == (p-1)*len(lines)
            observed = Counter()
            for x in values:
                for z in product(range(p), repeat=r):
                    sums = [(sum(N[i][j]*x[i] for i in range(n))
                          + sum(C[k][j]*z[k] for k in range(r))) % p
                            for j in range(n)]
                    # Enumerate the Y_i contribution through its image, with multiplicity.
                    free = [range(p) if xi else (0,) for xi in x]
                    mult = p**x.count(0)
                    for ypart in product(*free):
                        u = tuple((s+y) % p for s,y in zip(sums,ypart))
                        observed[u] += mult
            for u in values:
                c = p**(n+r)
                for a in lines:
                    c += p**(n+r-sum(x != 0 for x in a))*((p-1) if not dot(a,u,p) else -1)
                assert observed[u] == c
                law_checks += 1
            v = prune(C,N,p)
            proj = set()
            for i in range(n):
                a = tuple(b[i] for b in v)
                if any(a):
                    z = pow(next(x for x in a if x), -1, p)
                    proj.add(tuple(z*x % p for x in a))
            if not v or len(proj) <= p:
                assert bool(v) == bool(W)
                poly_checks += 1
    for p in (2,3,5,7,11,13):
        n = p+1
        def vec(entries):
            a = [0]*n
            for i,v in entries:
                a[i] += v
            return a
        C = [vec([(0,-1),(p,-t),(t,1)]) for t in range(1,p)]
        N = [vec([(p,1)]) for _ in range(p)] + [vec([(0,1)])]
        assert len(prune(C,N,p)) == 2
        for u,v in product(range(p), repeat=2):
            a = tuple((u+t*v)%p for t in range(p))+(v,)
            assert not any(matrix(C,a,p))
            if u or v:
                assert any(not x and y for x,y in zip(a,matrix(N,a,p)))
    return law_checks, poly_checks


def circuit_forms(p, inputs, gates, last):
    D = 1+inputs+len(gates)
    one = tuple(tuple(int(j == i) for j in range(D)) for i in range(D))
    zero = (0,)*D
    def diff(x,y,m=1):
        return tuple((a-m*b)%p for a,b in zip(x,y))
    ids = [(v, zero) for v in one]
    fixed = [diff(one[1+last],one[0])]
    for x in one[1:]:
        ids.append((one[0],x))
        for a in range(2,p):
            ids.append((diff(x,one[0],a),one[0]))
    for i, g in enumerate(gates, start=inputs+1):
        z,x = one[i],one[g[0]+1]
        if len(g) == 1:
            fixed.append(diff(diff(one[0],x),z))
        else:
            y = one[g[1]+1]
            ids.extend([(x,z),(diff(x,one[0]),diff(z,y))])
    return ids, fixed


def boolean_accept(inputs, gates, last):
    yes = set()
    for ini in product(range(2),repeat=inputs):
        xs = list(ini)
        for g in gates:
            xs.append(1-xs[g[0]] if len(g)==1 else xs[g[0]] & xs[g[1]])
        if xs[last]:
            yes.add(tuple(xs))
    return yes


def gate_checks():
    examples = [(1, [], 0), (1,[(0,)],1), (2,[(0,1)],2),
                (1,[(0,),(0,1)],2), (1,[(0,),(0,1),(2,)],3),
                (2,[(0,),(1,),(2,3),(4,)],5),
                (3,[(0,1),(3,2),(4,)],5)]
    count = 0
    pad_count = 0
    digits = 0
    for p in (2,3,5):
        for inputs,gates,last in examples:
            ids, pure = circuit_forms(p,inputs,gates,last)
            D = len(ids[0][0])
            yes = boolean_accept(inputs,gates,last)
            got = Counter()
            weights = []
            for a in product(range(p),repeat=D):
                candidates = [dot(row,a,p) for row,_ in ids]
                # The coordinates of (Na) evaluate the paired b_i.
                passing = (any(a) and not any(matrix(pure,a,p))
                           and all(x or not dot(b,a,p)
                                   for x,(_,b) in zip(candidates,ids)))
                if passing:
                    assert a[0]
                    got[tuple(x*pow(a[0],-1,p)%p for x in a[1:])] += 1
                    weights.append(sum(x != 0 for x in candidates))
                count += 1
            assert got == Counter({x:p-1 for x in yes})
            # Check the repetition/digit transformation independently of the padding code.
            B = p**(D+1)
            compiled_bias = sum((Fraction(1,B**j) for j in weights), Fraction(0))
            num = compiled_bias * B**len(ids)
            assert num.denominator == 1
            whole = num.numerator
            answer = 0
            for _ in range(len(ids)):
                whole, digit = divmod(whole,B)
                answer += digit
                digits += 1
            assert whole == 0 and answer == (p-1)*len(yes)
            n0 = len(ids)
            K, L0, minimum = code_bound(D,p)
            copies = (max(n0,128*D)+L0-1)//L0
            L = copies * L0
            n = n0 + L
            assert 64*copies*minimum >= n >= 128*D
            pad_count += 1
    return count,pad_count,digits


def code_bound(D,p):
    s = 1
    while p**s < 2*D:
        s += 1
    K, ell = (D+s-1)//s, 4*s
    assert 2*K <= p**s
    # Independent finite integer check of the packing choice.
    from math import comb
    din = ell//16+1
    B = sum(comb(ell,i)*(p-1)**i for i in range(din))
    assert p**(s-1) * B < p**ell
    return K, 2*K*ell, (K+1)*din


def inner_code_checks():
    # Try real greedy extension in small cases, then independently verify all words.
    checks = 0
    for p,s in ((2,1),(2,2),(2,3),(2,4),(2,5),(3,1),(3,2),(3,3),(3,4),(5,1),(5,2)):
        ell, mind = 4*s, s//4+1
        span = [(0,)*ell]
        # Low base-p words first; reverse indexing does not affect distance.
        for _ in range(s):
            for x in product(range(p), repeat=ell):
                if all(sum(a!=b for a,b in zip(x,y)) >= mind for y in span):
                    span = [tuple((a+c*b)%p for a,b in zip(y,x))
                            for c in range(p) for y in span]
                    break
            else:
                raise AssertionError("no extension")
        assert len(set(span)) == p**s
        assert min(sum(x != 0 for x in a) for a in span if any(a)) >= mind
        checks += len(span)
    return checks


if __name__ == "__main__":
    print("PASS: forward point counts / pruning", stepwise_checks())
    print("PASS: field circuit assignments / padding / exact base digits", gate_checks())
    print("PASS: greedy code words", inner_code_checks())
