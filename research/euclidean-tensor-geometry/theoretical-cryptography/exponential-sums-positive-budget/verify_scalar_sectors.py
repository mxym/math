"""Direct exact scalar-sector enumeration, independent of polytope clipping."""
from fractions import Fraction as F
from itertools import product
from math import prod


def choices(costs, remaining):
    if remaining < 0:
        return
    if not costs:
        yield ()
        return
    for i in range(1 + remaining // costs[0]):
        for rest in choices(costs[1:], remaining - i * costs[0]):
            yield (i,) + rest


def values(sectors, n):
    answer = set()
    for d, costs, terms in sectors:
        for x in choices(costs, n-d):
            answer.add(sum((F(c)*prod(F(a)**i for a, i in zip(b, x))
                            for c, b in terms), F(0)))
    return answer


plus = (0, (1, 1), ((1, (2, 1)), (1, (1, 4))))
minus = (0, (1, 1), ((1, (2, 1)), (-1, (1, 4))))
odd_even = (0, (1, 2), ((1, (4, 1)), (2, (1, 4))))
even_odd_shift = (2, (1, 3), ((2, (4, 1)), (1, (1, 4))))
repeated_zero = (1, (5,), ((2, (3,)), (-2, (3,))))
nonnormal = (0, (1, 1, 1), ((1, (16, 81, 6)),))
parity_zero = (0, (1, 2), ((1, (-2, 3)), (2, (1, 0)), (-1, (1, 0))))


def prefix_geom_counts(n):
    a = (n+1)*(n+2)//2
    j = sum(max(0, min(n-2*u, (n-u)//2)+1) for u in range(n+1))
    fixed = n//3+1
    return (2*a-j+fixed)//2, a-fixed+1


def parity_union_count(n):
    # Both sectors are described by ordered (even, odd) half-exponents.
    return sum(max(0, (n-i)//2+1, n-2-3*i+1) for i in range(n+1))


def conductive_count(n):
    # (a,b)=(4u+h,4v+h); reducing h modulo 4 reduces the cost.
    return sum(1 for a, b in product(range(4*n+1), repeat=2)
               if a % 4 == b % 4 and a+b+2*(a % 4) <= 4*n)


asym = []
for n in range(44):
    expected_plus, expected_minus = prefix_geom_counts(n)
    assert len(values((plus,), n)) == expected_plus
    assert len(values((minus,), n)) == expected_minus
    asym.append(expected_plus)
    assert len(values((odd_even, even_odd_shift, repeated_zero), n)) == (
        parity_union_count(n) + int(n >= 1)
    )
    assert len(values((nonnormal,), n)) == conductive_count(n)

    parity_normalized = []
    for e in [0, 1]:
        # y=0 and y>=1 are separated before x=2u+e.
        parity_normalized.append((e, (2,), (((-2)**e, (4,)), (1, (1,)))))
        parity_normalized.append((e+2, (2, 2), ((3*(-2)**e, (4, 3)),)))
    assert values((parity_zero,), n) == values(tuple(parity_normalized), n)

# The leading coefficient agrees across the exact quasi-polynomial residues.
for r in range(6):
    f = asym[r::6]
    for a,b,c in zip(f, f[1:], f[2:]):
        assert c-2*b+a == 30
# Adjoining zero detects first hitting, and deleting the one ordered
# solution requires excluding all of its parameter representations.
toy = (0, (1, 1), ((1, (2, 1)), (1, (1, 2)), (-8, (1, 1))))
zero = (0, (), ())
trim = []
for a in (0, 1):
    trim.append((a,(1,),((2**a,(1,)),(1,(2,)),(-8,(1,)))))
trim.append((3,(1,1),((8,(2,1)),(1,(1,2)),(-8,(1,1)))))
for b in (0, 1):
    trim.append((2+b,(),((4+2**b-8,()),)))
trim.append((5,(1,),((4,(1,)),(8,(2,)),(-8,(1,)))))
for n in range(16):
    v = values((toy,), n)
    w = values(tuple(trim), n)
    assert len(values((toy,zero),n))-len(v) == int(n<4)
    assert w == v-{0}
    assert len(values(tuple(trim)+(zero,),n))-len(w) == 1

print("44 budgets each: direct signed, parity-overlap, canceled, nonnormal and zero-base sectors; 6 exact leading residues; 16 zero indicators PASS")
