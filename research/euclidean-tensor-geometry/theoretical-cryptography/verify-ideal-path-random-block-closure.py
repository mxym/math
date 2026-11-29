#!/usr/bin/env python3
"""Exact checks for the finite ideal-path elimination law, no dependencies."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from math import prod


class Ring:
    def __init__(self, size, add, mul, neg, m, q):
        self.size, self.add, self.mul, self.neg = size, add, mul, neg
        self.m, self.q, self.el = tuple(m), q, tuple(range(size))

    def vsum(self, x, y):
        return tuple(self.add(u, v) for u, v in zip(x, y))

    def scale(self, s, v):
        return tuple(self.mul(s, x) for x in v)

    def span(self, rows, width, coeff=None):
        W = {(0,) * width}
        coeff = self.el if coeff is None else coeff
        for row in rows:
            row = tuple(row)
            if row not in W or 1 not in coeff:
                scaled = {self.scale(c, row) for c in coeff}
                W = {self.vsum(x, y) for x in W for y in scaled}
        return frozenset(W)

    def b(self, W):
        width = len(next(iter(W)))
        mW = self.span(W, width, self.m)
        index = len(W) // len(mW)
        b = 0
        while index > 1:
            assert index % self.q == 0
            index //= self.q
            b += 1
        return b


def zring(n, p):
    return Ring(n, lambda x, y: (x+y) % n, lambda x, y: (x*y) % n,
                lambda x: (-x) % n, range(0, n, p), p)


def dual_mul(x, y):
    return ((y if x & 1 else 0) ^ (x if y & 1 else 0) ^ (x & y & 1))


def truncated_mul(x, y):
    z = 0
    for j in range(3):
        if (x >> j) & 1:
            z ^= y << j
    return z & 7


def qproduct(q, r, b):
    return prod((1-Q(q)**(i-r) for i in range(b)), start=Q(1))


def scalar_generation_tests(rings):
    count = 0
    for R in rings:
        ideals = {R.span(((x,), (y,)), 1) for x, y in product(R.el, repeat=2)}
        for T in ideals:
            for r in range(4):
                h = Counter(R.span(a, 1) for a in product(T, repeat=r))
                for W in (W for W in ideals if W <= T):
                    expected = Q(len(W), len(T))**r * qproduct(R.q, r, R.b(W))
                    assert Q(h[W], len(T)**r) == expected
                    count += 1
    return count


def offsets(widths):
    q = [0]
    for x in widths:
        q.append(q[-1]+x)
    return q


def mv_sum(R, A, B):
    return [list(R.vsum(x, y)) for x, y in zip(A, B)]


def matmul(R, A, B, nc):
    bt = list(zip(*B))
    C = []
    for row in A:
        result = [0]*nc
        for i, col in enumerate(bt):
            for x, y in zip(row,col):
                result[i] = R.add(result[i], R.mul(x,y))
        C.append(result)
    return C


def observed_histogram(R, p, a, d, ideal):
    """Enumerate original ideal entries; directly expand the full inverse block."""
    op, oa, od = offsets(p), offsets(a), offsets(d)
    tt = (("B",op,op), ("V",op,od), ("U",oa,op), ("Z",oa,od))
    slots, alphabets = [], []
    for name, orow, ocol in tt:
        for (i,j), I in ideal.items():
            for h in range(orow[i], orow[i+1]):
                for ell in range(ocol[j], ocol[j+1]):
                    slots.append((name,h,ell))
                    alphabets.append(I)
    counts = Counter()
    for coefficients in product(*alphabets):
        matrices = {name:[[0]*ocol[-1] for _ in range(orow[-1])]
                    for name,orow,ocol in tt}
        for (name,h,ell), value in zip(slots,coefficients):
            matrices[name][h][ell] = value
        B,V,U,Z = (matrices[k] for k in "BVUZ")
        term = V
        P = V
        for _ in range(1, len(p)*R.size):
            term = [[R.neg(x) for x in row] for row in matmul(R,B,term,od[-1])]
            if not any(any(row) for row in term):
                break
            P = mv_sum(R,P,term)
        S = mv_sum(R,Z,[[R.neg(x) for x in row]
                        for row in matmul(R,U,P,od[-1])])
        mark = tuple(R.span(P[op[i]:op[i+1]],od[-1]) for i in range(len(p)))
        counts[mark, tuple(map(tuple,S))] += 1
    return counts


def predicted_histogram(R, p, a, d, ideals, cyclic):
    """Separate exact process: condition on residual row modules, never use pivots."""
    cols = offsets(d)
    width = cols[-1]
    E = [frozenset((0,)*j + (1,) + (0,)*(width-j-1)
                   for j in range(cols[i],cols[i+1])) for i in range(len(d))]
    zero = frozenset({(0,)*width})

    def receiving(i, previous):
        T = zero
        for j,W in enumerate(previous):
            I = ideals.get((i,j),(0,))
            Z = R.span(E[j] | W, width, I)
            T = frozenset(R.vsum(x,y) for x in T for y in Z)
        return T

    outputs = defaultdict(Q)

    def record(W, T, mass):
        choices = [A for n,A in zip(a,T) for _ in range(n)]
        pr = mass / prod(len(A) for A in choices)
        for rows in product(*choices):
            outputs[W, rows] += pr

    def visit(i, W, T, mass):
        if i == len(p):
            record(W,T,mass)
            return
        S = receiving(i, W)
        h = Counter(R.span(rows,width) for rows in product(S, repeat=p[i]))
        for V,count in h.items():
            pr = Q(count,len(S)**p[i])
            assert pr == Q(len(V),len(S))**p[i]*qproduct(R.q,p[i],R.b(V))
            visit(i+1,W+(V,),T+(S,),mass*pr)

    maximal = (zero,)*len(p)
    while True:
        step = tuple(receiving(i,maximal) for i in range(len(p)))
        if step == maximal:
            break
        assert all(A<=B for A,B in zip(maximal,step))
        maximal = step

    def submodules(S):
        found, stack = {zero}, [zero]
        while stack:
            W = stack.pop()
            for r in S-W:
                Z = R.span(set(W)|{r},width)
                if Z not in found:
                    found.add(Z)
                    stack.append(Z)
        return found

    if not cyclic:
        visit(0,(),(),Q(1))
    else:
        # Joint mass of compatible modules, not an iteration of conditional laws.
        for W in product(*(submodules(S) for S in maximal)):
            T = tuple(receiving(i,W) for i in range(len(p)))
            if all(A <= B for A,B in zip(W,T)):
                mass = prod(Q(len(A),len(B))**r * qproduct(R.q,r,R.b(A))
                            for A,B,r in zip(W,T,p))
                if mass:
                    record(W,T,mass)
    assert sum(outputs.values()) == 1
    flags = sum(v for (W,_),v in outputs.items() if W == maximal)
    gens = [R.b(S) for S in maximal]
    assert flags == prod(qproduct(R.q,n,g) for n,g in zip(p,gens))
    observed = defaultdict(Q)
    for (_,rows),prob in outputs.items():
        observed[rows] += prob
    choices = [S for n,S in zip(a,maximal) for _ in range(n)]
    uniform = {rows:Q(1,prod(len(S) for S in choices)) for rows in product(*choices)}
    assert set(observed) <= set(uniform)
    tv = sum(abs(prob-observed[key]) for key,prob in uniform.items())/2
    bound = sum((Q(R.q)**(-n)*(R.q**g-1)/(R.q-1) for n,g in zip(p,gens)),Q(0))
    assert tv <= 1-flags <= min(1,bound)
    direct = [receiving(i, [zero]*len(p)) for i in range(len(p))]
    assert (tv==0) == all(not u or D==S for u,D,S in zip(a,direct,maximal))
    origin = ((0,)*width,)*sum(a)
    assert (observed[origin] == uniform[origin]) == (tv==0)
    return outputs


def diagonal_rank_tests():
    def rk(M,q):
        rows, rr = [list(r) for r in M], 0
        for j in range(len(rows[0])):
            k = next((h for h in range(rr,len(rows)) if rows[h][j] % q),None)
            if k is None:
                continue
            rows[k],rows[rr] = rows[rr],rows[k]
            row = rows[rr]
            inv = pow(row[j],-1,q)
            for h in range(rr+1,len(rows)):
                m = inv*rows[h][j] % q
                rows[h] = [(a-m*b)%q for a,b in zip(rows[h],row)]
            rr += 1
        return rr

    c = 0
    for q, nr, nc in [(2,3,4),(2,4,3),(2,4,4),(3,2,3),(3,3,2),(3,3,3)]:
        hist = Counter()
        for m in product(range(q),repeat=nr*nc):
            hist[nr-rk([m[j*nc:(j+1)*nc] for j in range(nr)],q)] += 1
            c += 1
        P = lambda z: prod(1-Q(q)**(-h) for h in range(1,z+1))
        for a in range(max(0,nr-nc),nr+1):
            u = nc-nr
            p = Q(q)**(-a*(a+u))*P(nr)*P(nc)/(P(a)*P(a+u)*P(nr-a))
            assert Q(hist[a],q**(nr*nc)) == p
    return c


def cases():
    f2, z4, z8 = (zring(2,2),zring(4,2),zring(8,2))
    squarezero = Ring(8,int.__xor__,dual_mul,lambda x:x,(0,2,4,6),2)
    cubic = Ring(8,int.__xor__,truncated_mul,lambda x:x,(0,2,4,6),2)
    chain = ((0,2,0),(0,0,1),(1,0,0))
    fork = ((0,1,0,0),(0,0,1,1),(1,0,0,0))
    diamond = ((0,1,1,0),(0,0,0,1),(1,0,0,0))
    triangle = ((1,1,1),(1,1,1),(1,1,1))
    specs = [
        (z8, chain,{(1,0):z8.m,(2,1):z8.m}),
        (cubic, chain,{(1,0):cubic.m,(2,1):cubic.m}),
        (squarezero, chain,{(1,0):squarezero.m,(2,1):squarezero.m}),
        (f2,fork,{(1,0):f2.el,(2,1):f2.el,(3,1):f2.el}),
        (z4,fork,{(1,0):z4.el,(2,1):z4.el,(3,1):z4.el}),
        (f2,diamond,{(1,0):f2.el,(2,0):f2.el,(3,1):f2.el,(3,2):f2.el}),
        (f2,triangle,{(1,0):f2.el,(2,1):f2.el,(2,0):f2.el}),
        (z4,triangle,{(1,0):z4.m,(2,1):z4.el,(2,0):z4.m}),
        (squarezero,((0,1,1),(0,0,1),(1,1,0)),
         {(1,0):(0,2),(2,1):squarezero.el,(2,0):(0,4)}),
        (z4,((1,1),(1,1),(1,1)),{(1,0):z4.el,(0,1):z4.m}),
        (cubic,((1,1),(1,0),(1,1)),{(1,0):cubic.m,(0,1):cubic.m}),
    ]
    n, c = 0, 0
    for R,(p,a,d),ideals in specs:
        actual = observed_histogram(R,p,a,d,ideals)
        total = sum(actual.values())
        formula = predicted_histogram(R,p,a,d,ideals,any(j>=i for i,j in ideals))
        assert {key:Q(n,total) for key,n in actual.items()} == formula
        n += total
        c += len(actual)
        if (R,p,a,d)==(f2,*fork):
            assert Q(sum(v for (_,rows),v in actual.items() if rows==((0,),(0,))),total)==Q(5,8)
        if R is cubic and (0,1) in ideals:
            assert Q(sum(v for (_,rows),v in actual.items() if rows[0][0]==0),total)==Q(3,4)
        if (R,p,a,d)==(cubic,*chain):
            assert Q(sum(v for (_,rows),v in actual.items() if rows==((0,),)),total)==Q(5,8)
    count = scalar_generation_tests((f2,z4,z8,squarezero,cubic))
    return n,c,count


def tensor_fixture():
    decomposable = {tuple(a*b for a in x for b in y)
                    for x in product(range(2),repeat=2)
                    for y in product(range(2),repeat=2)}
    assert len(decomposable) == 10
    for data in decomposable:
        a,b,c,d = data
        assert (a*d-b*c)%2 == 0
    assert len({tuple(a^b for a,b in zip(x,y))
                for x in decomposable for y in decomposable}) == 16
    return len(decomposable),16


if __name__ == "__main__":
    print("PASS full Schur draws / exact joint states / module-generation checks:", *cases())
    print("PASS finite rank enumeration draws:", diagonal_rank_tests())
    print("PASS tensor rank bottleneck support sizes:", *tensor_fixture())
