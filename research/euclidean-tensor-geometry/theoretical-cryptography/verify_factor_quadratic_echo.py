#!/usr/bin/env python3
"""Exact finite replay of the weak-echo amplitudes and oracle witnesses."""
from fractions import Fraction as F
from itertools import product
from random import Random

if not __debug__:
    raise SystemExit("Run without Python -O.")


def mul(a, b):
    return (a[0]*b[0] - a[1]*b[1], a[0]*b[1] + a[1]*b[0])


def cossin(r):
    return F(16*r*r-1,16*r*r+1), F(8*r,16*r*r+1)


def echo(vals):
    c, s = cossin(len(vals))
    W = (F(1), F(0))
    for v in vals:
        W = mul(W, (c,v*s))
    return W


def acceptance(W):
    x,y = W
    return (x+y)**2 / (2*(x*x+y*y))


def compilation():
    count = 0
    rng = Random(89674)
    for r in range(1, 49):
        c,s = cossin(r)
        assert c*c+s*s == 1 and s <= F(1,4*r)*2
        lo, hi = F(8,17*r), F(8,15*r)
        assert lo <= s/c <= hi
        for u in (F(0), F(1,3), F(1,2), F(3,4), F(1)):
            a,b = echo([u]*r)
            p = acceptance((a,b))
            assert 1-F(1,4*r) <= a*a+b*b <= 1
            assert acceptance((a,-b)) == 1-p
            if u >= F(1,3):
                assert p >= F(1,2)+F(1,17)
            count += 1
        for _ in range(4):
            a,b = echo([F(rng.randrange(-13,14),13) for _ in range(r)])
            assert 1-F(1,4*r) <= a*a+b*b <= 1
            count += 1
    print("rational weak echoes:", count)


def abstract_query_pair():
    rng = Random(585942358)
    tests = 0
    for n in range(2, 12, 2):
        N = 1 << n
        for r in (1, 2, 3, 5, 8):
            by_query = [
                [rng.randrange(4**n) for j in range(r)]
                for _ in range(N//4)
            ]
            removed = [set() for k in range(r)]
            for row in by_query:
                for k, p in enumerate(row):
                    idx = sum((p >> (2*j) & 1) << j for j in range(n))
                    removed[k].add(idx)
            def evaluation(p, S):
                idx = sum((p >> (2*j) & 1) << j for j in range(n))
                sign = (-1)**sum((p >> (2*j+1)) & 1 for j in range(n))
                ans = F(0) if idx in S else F(sign, 2**(n//2))
                return ans
            for row in by_query:
                vals = [evaluation(p,S) for p,S in zip(row,removed)]
                assert echo(vals) == (cossin(r)[0]**r,F(0))
                tests += 1
            vals = [1-F(len(S),N) for S in removed]
            assert all(F(3,4) <= v <= 1 for v in vals)
            plus, minus = echo(vals), echo([-v for v in vals])
            assert acceptance(plus) > F(3,5) > F(2,5) > acceptance(minus)
    print("abstract exact grid collisions:", tests)


def physical():
    # For a |+> input, state column after diagonal Z rotations is
    # (t, conjugate t)/sqrt(2). Its X and -Y expectations are the real
    # and imaginary components of t^2. Evaluate at the four Clifford points.
    roots = [1, 1j, -1, -1j]

    def code_value(bit, k, l):
        if bit == 0:
            return int(roots[(k-l)%4].real)
        return int(roots[(k+l)%4].imag)

    for k,l in product(range(4),repeat=2):
        assert int(code_value(0,k,l) != 0)+int(code_value(1,k,l) != 0) == 1
        assert code_value((k+l)&1,k,l) in (-1,1)
        assert code_value(((k+l)&1)^1,k,l) == 0
    assert code_value(0,0,0) == code_value(1,0,1) == 1

    def function_at_edge(step_pair,sigma):
        value = 1
        for j,(k,l) in enumerate(step_pair):
            value *= code_value((sigma>>j)&1,k,l)
        return value

    t_j = list(product(range(4),repeat=2))
    count = 0
    for m in range(1,5):
        for data in product(t_j,repeat=m):
            code = sum(((k+l)&1)<<j for j,(k,l) in enumerate(data))
            assert function_at_edge(data,code) in (-1,1)
            assert all(function_at_edge(data,other) == 0
                       for other in range(1<<m) if other!=code)
            count += 1
    for r in range(1,40):
        W = echo([F(1)]*r)
        assert W[0]**2+W[1]**2 == 1
        assert acceptance(W) > F(9,10)
        assert acceptance(echo([F(-1)]*r)) < F(1,10)
    print("physical disjoint grid supports:", count)


def mean_and_score():
    rng = Random(1821434)
    count = 0
    for r in range(1, 8):
        cases = list(product((-1,1),repeat=r))
        vertices = [(F(rng.randrange(-10,11),7),F(rng.randrange(-10,11),11))
                    for _ in cases]
        for i in range(-6,7):
            t = F(i,7)
            weights, slopes = [], []
            for row in cases:
                p = row.count(1)
                q = r-p
                weights.append((1+t)**p*(1-t)**q/2**r)
                slopes.append(((p*(1+t)**(p-1)*(1-t)**q if p else 0) -
                               (q*(1+t)**p*(1-t)**(q-1) if q else 0))/2**r)
            assert sum(weights) == 1 and sum(slopes) == 0
            h = [sum(w*y[j] for w,y in zip(weights,vertices)) for j in range(2)]
            actual = [sum(w*y[j] for w,y in zip(slopes,vertices)) for j in range(2)]
            score = [sum(w*(y[j]-h[j])*(sum(x)-r*t)
                         for w,y,x in zip(weights,vertices,cases))/(1-t*t)
                     for j in range(2)]
            assert actual == score
            count += 1
    print("Bernoulli derivative replays:", count)


if __name__ == "__main__":
    compilation()
    abstract_query_pair()
    physical()
    mean_and_score()
    print("PASS")
