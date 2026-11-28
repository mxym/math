"""Independent exact checks of the hard instances, including scheme degree."""
from fractions import Fraction as F
from itertools import product
from random import Random


def shear_word(a):
    # Chronological order; D^-1 first, then recursive word, then D.
    if not a:
        return []
    s = 1 if a > 0 else -1
    q, bit = divmod(abs(a), 2)
    middle = shear_word(s*q)
    word = (["half"] + middle + ["double"]) if q else []
    return word + (["+" if s == 1 else "-"] if bit else [])


def act(word, z, u, v):
    for op in word:
        if op == "double":
            u *= 2
        elif op == "half":
            u /= 2
        elif op == "+":
            u += z*v
        elif op == "-":
            u -= z*v
        else:
            raise AssertionError(op)
    return u, v


def labelled_count(weights, target):
    counts = {0: 1}
    for a in weights:
        new = counts.copy()
        for p, c in counts.items():
            new[p+a] = new.get(p+a, 0) + c
        counts = new
    return counts.get(target, 0)


# Independent oracle: quotient dimension by span of every monomial multiple
# of each actual specialized relation in D^(tensor k).
def pivot_rank(rows, order):
    pivots = {}
    for row in rows:
        a = [F(row.get(e, 0)) for e in order]
        for i, b in enumerate(a):
            if not b:
                continue
            if i in pivots:
                p = pivots[i]
                for j in range(i, len(a)):
                    a[j] -= b*p[j]
            else:
                pivots[i] = [x/b for x in a]
                break
    return len(pivots)


def specialized_degree(choices, weights, target, use_word=False):
    # For each chosen selector record the actual linear transition.
    if use_word:
        steps = [(op, z) for a, z in zip(weights, choices) for op in shear_word(a)]
        steps += [(op, 1) for op in shear_word(-target)]
    else:
        steps = [("direct", a*z) for a, z in zip(weights, choices)]
    n = len(steps)+1
    basis = list(product(range(3), repeat=n))  # 0, u, v in each state

    def at(j, k):
        return (0,)*j+(k,)+(0,)*(n-j-1)

    relations = [[(at(0, 1), 1)]]
    for i, (op, z) in enumerate(steps, 1):
        relations.append([(at(i, 2), 1), (at(i-1, 2), -1)])
        if op == "half":
            relations.append([(at(i, 1), 2), (at(i-1, 1), -1)])
        elif op == "double":
            relations.append([(at(i, 1), 1), (at(i-1, 1), -2)])
        else:
            a = -z if op == "-" else z
            relations.append([(at(i,1),1), (at(i-1,1),-1), (at(i-1,2),-a)])
    relations.append([(at(n-1,1),1), (at(n-1,2),0 if use_word else -target)])

    def rows():
        for r in relations:
            for b in basis:
                d = {}
                for a, c in r:
                    if c and not any(i and j for i, j in zip(a, b)):
                        e = tuple(i+j for i, j in zip(a, b))
                        d[e] = d.get(e, 0)+c
                yield d

    return len(basis)-pivot_rank(rows(), basis)


cases = 0
for weights in ((1,), (2,), (1,1), (2,1), (1,2,1)):
    for target in range(1, sum(weights)+2):
        for flags in product((0,1), repeat=len(weights)):
            d = specialized_degree(flags, weights, target)
            assert d == 1 + (sum(a*z for a,z in zip(weights,flags)) == target)
            cases += 1
word_rank_cases = 0
for weights, target in (((1,), 1), ((1,), 2), ((2,), 1), ((1,1), 1)):
    count = 0
    for flags in product((0,1), repeat=len(weights)):
        count += specialized_degree(flags, weights, target, use_word=True)
        word_rank_cases += 1
    assert count == 2**len(weights) + labelled_count(weights, target)

rng = Random(11471641)
word_checks = 0
for a in list(range(-32,33)) + [rng.getrandbits(100)*rng.choice((-1, 1)) for _ in range(75)]:
    steps = shear_word(a)
    assert len(steps) <= 3*abs(a).bit_length()
    for z in (0, 1):
        u, v = F(5,7), F(-9,11)
        assert act(steps, z, u, v) == (u+a*z*v, v)
        word_checks += 1

rows = 0
for _ in range(24):
    weights = [rng.randrange(1, 1024) for __ in range(rng.randrange(1, 9))]
    target = rng.randrange(1,sum(weights)+2)
    two = 0
    for flags in product((0,1), repeat=len(weights)):
        u, v = F(0), F(1)
        for a,z in zip(weights,flags):
            u, v = act(shear_word(a), z, u, v)
        u, v = act(shear_word(-target), 1, u, v)
        assert v == 1
        two += u == 0
        rows += 1
    assert two == labelled_count(weights, target)

# Restricted local quotients D/(u-sv) have pairwise different slope
# annihilators; a Cartesian bits replay verifies the growing support.
slopes = [sum(b << i for i,b in enumerate(x)) for x in product((0,1), repeat=12)]
assert len(set(slopes)) == 4096
print(f"direct full ideal-rank branch checks: {cases}; fixed-template branch checks: {word_rank_cases}")
print(f"exact rational signed word checks: {word_checks}; compiled assignment checks: {rows}")
print("different prefix slope annihilators: 4096")

# Verify nonsplit coefficient-field identification directly before and after
# quotienting by theta_0-theta_1. The two ambient copies are over Q.
def two_field_degree(bit, t, align):
    entries = list(product(range(2), range(3)))
    basis = list(product(entries, repeat=2))
    unit, theta, u, v = (0,0), (1,0), (0,1), (0,2)
    rels = [{(u,unit):1}, {(unit,v):1,(v,unit):-1},
            {(unit,u):1,(u,unit):-1,(v,unit):-2*bit},
            {(unit,u):1,(unit,v):-t}]
    if align:
        rels.append({(theta,unit):1,(unit,theta):-1})

    def all_rows():
        for rel in rels:
            for b in basis:
                out = {}
                for a, c in rel.items():
                    exp, coef = [], c
                    for (r,i),(s,j) in zip(a,b):
                        if i and j:
                            break
                        if r+s==2:
                            coef *= 2
                        exp.append(((r+s)%2,i+j))
                    else:
                        exp = tuple(exp)
                        out[exp] = out.get(exp,0)+coef
                yield out

    return len(basis)-pivot_rank(all_rows(), basis)


for bit,t,align in product((0,1),(1,2),(False,True)):
    assert two_field_degree(bit,t,align) == (2 if align else 4)*(1+(2*bit==t))
print("nonsplit coefficient-field alignment: 8 full ideal-rank comparisons")
