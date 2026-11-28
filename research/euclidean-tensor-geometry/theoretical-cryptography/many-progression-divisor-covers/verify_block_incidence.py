"""Check the finite colored-hypergraph inequality on fixed small families."""
from fractions import Fraction
from itertools import combinations, product
from math import isqrt

def pp(q):
    points = [x for x in product(range(q), repeat=3)
              if any(x) and next(t for t in x if t) == 1]
    return [frozenset(j for j,y in enumerate(points)
                      if sum(a*b for a,b in zip(x,y)) % q == 0)
            for x in points]

def check(v, families, s):
    assert s*s > v
    ordered_union = set()
    sum_max_degree = sum_max_size = 0
    factor = Fraction(s*s, s*s-v)
    for B in families:
        assert all(len(c & d) <= 1 for c,d in combinations(B,2))
        m = max((len(c) for c in B), default=0)
        degree = max((sum(i in c for c in B) for i in range(v)), default=0)
        sum_max_degree += degree
        sum_max_size += m
        big = [c for c in B if len(c) >= s]
        I = sum(map(len,big))
        assert I <= v*factor
        for b in B:
            ordered_union.update((p,q) for p in b for q in b if p != q)
    assert len(ordered_union) <= s*v*sum_max_degree + v*factor*sum_max_size
    return len(ordered_union)

checks = 0
for q in (2,3,5,7):
    plane = pp(q)
    v = q*q+q+1
    assert len(plane) == v and all(len(b) == q+1 for b in plane)
    assert {len(x & y) for x,y in combinations(plane,2)} == {1}
    colors = (plane[::3], plane[1::3], plane[2::3])
    for s in (q+1, q+2, 2*q+1):
        for families in ((plane,), colors, colors+(plane[:3],)):
            assert check(v,families,s) == v*(v-1)
            checks += 1
for v in (15,36,99):
    large = frozenset(range(1,v))
    pencil = [large]+[frozenset((0,j)) for j in range(1,v)]
    for s in (isqrt(v)+1, isqrt(v)+3):
        assert check(v,(pencil,),s) == v*(v-1)
        assert check(v,(pencil[::2],pencil[1::2]),s) == v*(v-1)
        checks += 2
print(f"PASS: {checks} exact incidence checks on planes, pencils and cross-color overlaps")
