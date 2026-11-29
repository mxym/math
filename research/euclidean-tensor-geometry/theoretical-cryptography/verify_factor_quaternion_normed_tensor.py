#!/usr/bin/env python3
"""Exact replay examples for FactorQuaternionNormedTensor.md."""
from fractions import Fraction as F
from itertools import combinations
from random import Random

if not __debug__:
    raise RuntimeError("Run in normal mode, not with -O")

zero = (F(0),) * 4
one = (F(1), F(0), F(0), F(0))
I = (F(0), F(1), F(0), F(0))
Jq = (F(0), F(0), F(1), F(0))
K = (F(0), F(0), F(0), F(1))
axes = (I, Jq, K, tuple(-t for t in I),
        (F(0), F(3, 5), F(4, 5), F(0)),
        (F(0), F(0), F(5, 13), F(12, 13)))


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def scale(k, x):
    return tuple(k * a for a in x)


def conj(x):
    return x[:1] + tuple(-v for v in x[1:])


def d2(x, y=zero):
    return sum((a - b) ** 2 for a, b in zip(x, y))


def mul(x, y):
    a,b,c,d = x
    e,f,g,h = y
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


def evaluate(q0, directions, order, pairs):
    for j in order:
        a,b = pairs[j]
        q0 = mul(q0, add(scale(a, one), scale(b, directions[j])))
    return q0


def query_indices(n):
    return (0,) + tuple(1 << j for j in range(n)) + tuple(
        (1 << j) | (1 << k) for j,k in combinations(range(n), 2))


def direction_rules(q0, queried, n, eps):
    inverse = conj(q0)
    u = tuple(mul(inverse, queried[1 << i]) for i in range(n))
    edges = set()
    for j,k in combinations(range(n), 2):
        v = mul(inverse, queried[(1 << j) | (1 << k)])
        order_jk = d2(mul(u[j],u[k]), v) <= (12 * eps) ** 2
        order_kj = d2(mul(u[k],u[j]), v) <= (12 * eps) ** 2
        assert order_jk or order_kj
        if order_jk != order_kj:
            edges.add((j,k) if order_jk else (k,j))
    return u, edges


def sorted_order(n, edges, smaller_first):
    remaining = set(range(n))
    order = []
    while remaining:
        available = remaining - {v for u,v in edges if u in remaining}
        assert available
        j = min(available) if smaller_first else max(available)
        order.append(j)
        remaining.remove(j)
    return tuple(order)


def pairs_at(n, mask):
    return tuple((F(0),F(1)) if mask >> j & 1 else (F(1),F(0))
                 for j in range(n))


# Independent Gaussian-rational complex matrix operations.
gz = (F(0), F(0))
go = (F(1), F(0))
gi = (F(0), F(1))


def ga(x,y):
    return (x[0]+y[0],x[1]+y[1])


def gn(x):
    return -x[0], -x[1]


def gc(x):
    return x[0], -x[1]


def gm(x,y):
    return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]


def mm(A,B):
    return tuple(tuple(ga(gm(A[i][0],B[0][j]), gm(A[i][1],B[1][j]))
                       for j in range(2)) for i in range(2))


def xm(x):
    a,b,c,d = x
    return (((a,b),(-c,-d)),((c,-d),(a,-b)))


def det(A):
    return ga(gm(A[0][0],A[1][1]),gn(gm(A[0][1],A[1][0])))


JM = ((gz,gn(go)),(go,gz))
JI = ((gz,go),(gn(go),gz))
D0 = ((go,gz),(gz,gz))
D1 = ((gz,gz),(gz,go))


def theta(A):
    return mm(mm(JM,tuple(tuple(gc(x) for x in row) for row in A)),JI)


def pivot_check(L,R,z,w):
    # A is z-slice of L diag(z,w) R. p is first column of L,
    # q the first row of R. Reconstruct from A and Theta(A).
    A = mm(mm(L,D0),R)
    B = mm(mm(L,D1),R)
    assert det(A) == det(B) == gz and theta(A) == B
    p = (L[0][0],L[1][0])
    q = R[0]
    assert A == tuple(tuple(gm(p[i],q[j]) for j in range(2)) for i in range(2))
    assert L == ((p[0],gn(gc(p[1]))),(p[1],gc(p[0])))
    assert R == (q,(gn(gc(q[1])),gc(q[0])))
    out = mm(mm(L,((z,gz),(gz,w))),R)
    assert out == tuple(tuple(ga(gm(z,A[i][j]),gm(w,B[i][j]))
                              for j in range(2)) for i in range(2))
    assert det(out) == gm(gm(det(L),det(R)),gm(z,w))


def circle(t):
    return (1-t*t)/(1+t*t),2*t/(1+t*t)


def main():
    assert mul(I,Jq) == K and mul(Jq,I) == scale(-1,K)
    # Additional directions from exact stereographic parametrization.
    def direction(x,y):
        d = 1+x*x+y*y
        return F(0), (1-x*x-y*y)/d,2*x/d,2*y/d

    axis_pool = axes[:6] + (direction(F(1,19), F(2,17)), axes[0])
    assert all(d2(u) == 1 and u[0] == 0 for u in axis_pool)
    rng = Random(27320261129)
    tests = masks = 0
    unstable_orders = invisible_pairs = 0
    for n in range(8):
        for rep in range(64):
            q = add(scale(F(3,5),one),scale(F(4,5),rng.choice(axis_pool)))
            order = list(range(n))
            rng.shuffle(order)
            eps = F(1,10_000 + rep)
            if rep % 7 == 0:
                u = (I,) * n  # entirely commuting; recovering true order is unnecessary
            elif rep % 7 == 1:
                # Tiny but nonzero commutators can be ignored by the noisy procedure.
                u = tuple(direction(F(j,120)*eps, F(0)) for j in range(n))
            else:
                u = tuple(rng.choice(axis_pool) for _ in range(n))
            assert d2(q) == 1
            basis = lambda mask: evaluate(q,u,order,pairs_at(n,mask))
            inds = query_indices(n)
            known = {mask:basis(mask) for mask in inds}
            uh, edges = direction_rules(q,known,n,F(0))
            assert uh == u
            for priority in (False, True):
                orderh = sorted_order(n,edges,priority)
                unstable_orders += tuple(order) != orderh
                for mask in range(1 << n):
                    assert evaluate(q,uh,orderh,pairs_at(n,mask)) == basis(mask)
                    masks += 1

            noisy = {mask: add(value,tuple(eps*F(rng.randint(-4,4),8)
                                           for _ in range(4)))
                     for mask,value in known.items()}
            un, edgen = direction_rules(noisy[0],noisy,n,eps)
            assert edgen <= edges
            invisible_pairs += len(edges-edgen)
            ordern = sorted_order(n,edgen,False)
            generic = tuple(circle(F(rng.randint(-8,8),rng.randint(1,9)))
                            for _ in range(n))
            target = evaluate(q,u,order,generic)
            exact_out = evaluate(q,uh,sorted_order(n,edges,True),generic)
            assert target == exact_out and d2(target) == 1
            bound = (23*n*(n-1)//2 + 6*n + 2) * eps
            assert d2(evaluate(noisy[0],un,ordern,generic),target) <= bound**2
            raw_inputs = tuple((F(rng.randint(-7,7),3),F(rng.randint(-7,7),5))
                               for _ in range(n))
            product_norm = F(1)
            for a,b in raw_inputs:
                product_norm *= a*a+b*b
            assert d2(evaluate(q,u,order,raw_inputs)) == product_norm

            a,b = add(q,scale(2,rng.choice(axis_pool))), rng.choice(axis_pool)
            assert xm(mul(a,b)) == mm(xm(a),xm(b))
            assert theta(xm(a)) == xm(a) and det(xm(a)) == (d2(a),F(0))
            pivot_check(xm(a),xm(b),(F(2,3),F(5,7)),(F(4,11),F(0)))
            tests += 1

    # Both extensions match radius-two queries, but only the original is normed.
    # Radius one cannot distinguish genuinely different once-per-input orders.
    assert mul(I,Jq) != mul(Jq,I)
    basis3 = lambda t: evaluate(one,(I,Jq,K),range(3),pairs_at(3,t))
    changed = lambda t: add(basis3(t), one if t == 7 else zero)
    assert all(changed(t) == basis3(t) for t in query_indices(3))
    assert d2(basis3(7)) == 1 and d2(changed(7)) != 1
    assert invisible_pairs > 0 and unstable_orders > 0
    print("PASS",tests,"matrix/noise/real-input examples;",masks,
          "Boolean recoveries;",invisible_pairs,"nonzero noisy-ignored pairs;",
          unstable_orders,"valid alternative orders")


if __name__ == "__main__":
    main()
