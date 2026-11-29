#!/usr/bin/env python3
"""Compare finite twisted stream bounds to exact eventual state cycles."""
from random import Random
from fractions import Fraction

class Finite:
    """Prime field or the specified small polynomial field."""
    def __init__(self, p, modulus=None):
        self.p = p
        if modulus is None:
            self.q = p
            self.add = [[(x + y) % p for y in range(p)] for x in range(p)]
            self.mul = [[x * y % p for y in range(p)] for x in range(p)]
            self.neg = [(-x) % p for x in range(p)]
        else:
            k = len(modulus)
            q = self.q = p ** k
            digits = [tuple(x // (p ** j) % p for j in range(k)) for x in range(q)]
            place = [p ** j for j in range(k)]
            self.add = [[sum(((a + b) % p) * w for a, b, w in zip(x, y, place))
                         for y in digits] for x in digits]
            self.neg = [sum((-a % p) * w for a, w in zip(x, place)) for x in digits]
            def multiply(x, y):
                z = [0] * (2 * k - 1)
                for i, a in enumerate(x):
                    for j, b in enumerate(y):
                        z[i + j] += a * b
                for i in reversed(range(k, 2 * k - 1)):
                    for j, a in enumerate(modulus):
                        z[i - k + j] -= z[i] * a
                return sum((z[j] % p) * place[j] for j in range(k))
            self.mul = [[multiply(x, y) for y in digits] for x in digits]
        self.inv = [0] + [self.mul[x].index(1) for x in range(1, self.q)]

    def power(self, b, e):
        if e < 0:
            return self.power(self.inv[b], -e)
        r = 1
        while e:
            if e % 2:
                r = self.mul[r][b]
            b = self.mul[b][b]
            e //= 2
        return r


def rel(rows, field):
    add, mul, neg, inv = field.add, field.mul, field.neg, field.inv
    width = len(rows[0])
    pivots = {}
    for j in range(width):
        v = [row[j] for row in rows]
        coeff = [0]*width
        coeff[j] = 1
        for i in range(len(v)):
            if not v[i]:
                continue
            if i not in pivots:
                c = inv[v[i]]
                pivots[i] = ([mul[c][z] for z in v], [mul[c][z] for z in coeff])
                break
            c = neg[v[i]]
            rv, rc = pivots[i]
            v = [add[a][mul[c][b]] for a, b in zip(v, rv)]
            coeff = [add[a][mul[c][b]] for a, b in zip(coeff, rc)]
        else:
            assert coeff[j] == 1 and not any(coeff[j+1:])
            return coeff[:j+1]
    raise AssertionError("no relation within stated bound")


def stream(init, trans, field):
    states = {}
    vec = tuple(init)
    data = []
    while vec not in states:
        states[vec] = len(data)
        data.append(vec[0])
        a = 0
        for u, v in zip(trans, vec):
            a = field.add[a][field.mul[u][v]]
        vec = (*vec[1:], a)
    cut = states[vec]
    period = len(data)-cut
    def get(n):
        if n >= len(data):
            n = cut + ((n-cut) % period)
        return data[n]
    return len(data), get


def val(coef, n, get, field, frob):
    a = 0
    for j, u in enumerate(coef):
        a = field.add[a][field.mul[u][frob[j][get(n+j)]]]
    return a


def panels():
    rng = Random(216287)
    cases = rows_count = fullstates = heads = exponent_checks = 0
    maxd = 0
    systems = [(2, None, 1), (2, [1, 1], 2), (2, [1, 1, 0], 3),
               (3, None, 1), (3, [1, 0], 2)]
    # x^2+x+1 over F2, x^3+x+1 over F2, x^2+1 over F3.
    for p, poly, f in systems:
        field = Finite(p, poly)
        frob = [[field.power(x, p ** (j % f)) for x in range(field.q)]
                for j in range(80)]
        for case in range(36):
            ds = [rng.randint(1,3) for _ in range(1+case%3)]
            D = f * sum(ds)
            S = [stream([rng.randrange(field.q) for _ in range(d)],
                        [rng.randrange(field.q) for _ in range(d)], field)
                 for d in ds]
            def colrow(n, get, cap):
                return [frob[j][get(n+j)] for j in range(cap+1)]
            short = [colrow(n, v, D) for d, (m, v) in zip(ds, S) for n in range(f*d)]
            long = [colrow(n, v, D) for m,v in S for n in range(m)]
            coeff = rel(short, field)
            assert coeff == rel(long, field)
            rows_count += len(short)
            fullstates += len(long)
            r = len(coeff)-1
            maxd = max(maxd,r)
            cases += 1
            assert all(val(coeff, n, v, field, frob) == 0 for m,v in S for n in range(m))
            for i, (d,(m,v)) in enumerate(zip(ds,S)):
                L = rel([colrow(n,v,f*d) for n in range(f*d)],field)
                e = next(j for j,a in enumerate(L) if a)
                q = [frob[(-e)%f][a] for a in L[e:]]
                prefix = [v(n) for n in range(e)]
                def fixed(n):
                    return prefix[n] if n < e else v(n)
                for n in reversed(range(e)):
                    rhs = val([0]+q[1:],n,fixed,field,frob)
                    prefix[n] = field.mul[field.neg[rhs]][field.inv[q[0]]]
                assert all(val(q,n,fixed,field,frob)==0 for n in range(m+e+2))
                if e:
                    assert prefix[e-1] != v(e-1)
                    heads += e
                # Tail finite formal substitution at all depths separated
                # from the cutoff; original exact A exponents may share a B coset.
                b = (-1, i)
                B = {}
                cut = len(L) + 12
                for j,a in enumerate(L):
                    for n in range(1, cut+1):
                        exponent = tuple(Fraction(x * p ** j, p ** n) for x in b)
                        u = field.mul[a][frob[j][v(n-1)]]
                        B[exponent] = field.add[B.get(exponent,0)][u]
                for n in range(1, 12):
                    exponent = tuple(Fraction(z,p**n) for z in b)
                    assert not B.get(exponent, 0)
                    exponent_checks += 1
    return cases, rows_count, fullstates, heads, maxd, exponent_checks


def sharp():
    grids = [(2,[1,1],2),(2,[1,1,0],3),(3,[1,0],2)]
    count = 0
    for p, poly, f in grids:
        field = Finite(p,poly)
        x = p
        assert len({field.power(x,p**j) for j in range(f)}) == f
        rows = [[field.power(x, (n+j)* p**j) for j in range(f+1)]
                for n in range(f)]
        L = rel(rows,field)
        assert len(L)-1 == f
        assert L[0] == field.neg[field.power(x,f)] and L[-1] == 1
        count += 1
    return count


def main():
    print("Twisted generator bundles / short rows / full state rows / repaired prefix depth / max order / coefficients:",
          *panels())
    print("Full-degree one-state sharp systems:", sharp())


if __name__ == "__main__":
    main()
