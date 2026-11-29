#!/usr/bin/env python3
"""Verify translation image sizes, Ore remainders, and prefix collisions."""
from fractions import Fraction
from itertools import product
from random import Random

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


def span(gens, F):
    ans = {0}
    for g in gens:
        ans = {F.add[x][F.mul[c][g]] for x in ans for c in range(F.p)}
    return ans


def vanish(S, F):
    pol = [1]
    for root in sorted(S):
        out = [0]*(len(pol)+1)
        for i, a in enumerate(pol):
            out[i+1] = F.add[out[i+1]][a]
            out[i] = F.add[out[i]][F.mul[a][F.neg[root]]]
        pol = out
    d = 0
    while F.p**d < len(S):
        d += 1
    assert F.p**d == len(S)
    good = {F.p**j for j in range(d+1)}
    assert all(v == 0 or i in good for i,v in enumerate(pol))
    return [pol[F.p**j] for j in range(d+1)]


def remainder(j, q, F):
    x = [0]*j + [1]
    d = len(q)-1
    assert q[-1] == 1
    while len(x) > d:
        if x[-1]:
            j = len(x)-1-d
            c = F.neg[x[-1]]
            for l, a in enumerate(q):
                a = F.power(a,F.p**j)
                x[j+l] = F.add[x[j+l]][F.mul[c][a]]
        assert not x[-1]
        x.pop()
    return x+[0]*(d-len(x))


def lclm(polys, F):
    size = sum(len(q)-1 for q in polys)
    if not size:
        return [1]
    columns = [[v for q in polys for v in remainder(j,q,F)] for j in range(size+1)]
    return rel([list(t) for t in zip(*columns)],F)


def translation_panels():
    rng=Random(230481)
    checks = anchors = products = coll = nonconstant = 0
    for p,poly in ((2,[1,1,0,0]),(3,[2,2,0]),(5,None)):
        F=Finite(p,poly)
        for j in range(42):
            ng=1+j%4
            spaces = [span([rng.randrange(F.q) for _ in range(rng.randrange(3))],F)
                      for i in range(ng)]
            ids = [rng.randrange(1+(j%3)) for i in spaces]
            names = sorted(set(ids))
            Q = [vanish(S,F) for S in spaces]
            dims = []
            for o in names:
                lists = [s for a,s in zip(ids,spaces) if a==o]
                rhs = span({u for V in lists for u in V}, F)
                assert lclm([q for q,a in zip(Q,ids) if a==o],F) == vanish(rhs,F)
                dims.append(len(rhs))
                anchors += 1
                nonconstant += len(rhs) > 1
            image = set()
            num=0
            for t in product(*[sorted(s) for s in spaces]):
                ans = {a:0 for a in names}
                for a,x in zip(ids,t):
                    ans[a] = F.add[ans[a]][x]
                image.add(tuple(ans[a] for a in names))
                num+=1
            expect=1
            for d in dims:
                expect*=d
            assert len(image)==expect
            coll += num > len(image)
            products+=num
            checks+=1
    return checks, anchors, products, coll, nonconstant


def depth_panels():
    examples = depths = reduced = common = 0
    for p in (2,3,5,7):
        for z in range(1,11):
            # Two paired heads cancel at depth z despite distinct anchor exponents.
            b = [(-1,0),(-1,-p**z)]
            a = [(0,0),(0,1)]
            terms = {}
            for n in range(1,z+1):
                for i in range(2):
                    g=tuple(ai+Fraction(bi,p**n) for ai,bi in zip(a[i],b[i]))
                    w=1 if i==0 else -1
                    terms[g]=(terms.get(g,0)+w)%p
                    assert g[0].denominator == p**n
            terms={g:v for g,v in terms.items() if v}
            wanted=z-1
            for e in range(z+1):
                got=all(all((x*p**e).denominator==1 for x in g) for g in terms)
                assert got==(e>=wanted)
                depths+=1
            assert not any(g[0].denominator==p**z for g in terms)
            reduced += wanted < z
            examples += 1
        for n in range(1,17):
            x=(-Fraction(1,p**n),Fraction(0))
            y=(-Fraction(1,p**n),Fraction(1,p**n))
            assert x != y and x[0]==y[0] and x[0].denominator==p**n
            # B=Z × Z[1/p], so first coordinate alone is the class.
            common+=1
    return examples, depths, reduced, common


def main():
    print("Translation panels / anchor groups / product points / collapsed products / nontrivial anchors:",
          *translation_panels())
    print("Head-cancellation cases / direct Frobenius checks / actual drops / deep shared-coset depths:",
          *depth_panels())


if __name__=="__main__":
    main()
