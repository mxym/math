#!/usr/bin/env python3
"""Exact finite controls for masks, genuine terms, and singular prefixes."""
from fractions import Fraction


def evaluate(term):
    rule, *child = term
    if rule == "parabola_leaf":
        return (1, 0, 0)
    if rule == "norm_leaf":
        return (1, 0)
    if rule == "persistent_leaf":
        return (0, 0, 2)
    if rule == "once":
        return (0, 0, 3)
    value = evaluate(child[0])
    if rule == "parabola_step":
        a, b, c = value
        return (a, a + b, a + 2*b + c)
    if rule == "norm_step":
        a, b = value
        return (3*a + 4*b, 2*a + 3*b)
    if rule == "stay":
        return value
    if rule == "out_parabola":
        return (value[1], value[2], 0)
    if rule == "out_norm":
        return (value[0], value[1], 1)
    if rule == "out_persistent":
        return value
    raise AssertionError(rule)


def seq(root, leaf, step, count):
    tree = (leaf,)
    for _ in range(count):
        yield (root, tree)
        tree = (step, tree)


def size(term):
    return 1 + sum(map(size, term[1:]))


def mask(g, value):
    a = g(value)
    return (a,) + tuple(a*x for x in value)


def unmask(values):
    return {tuple(Fraction(x, a) for x in tail)
            for a, *tail in values if a}


parabola = list(seq("out_parabola", "parabola_leaf", "parabola_step", 71))
norm = list(seq("out_norm", "norm_leaf", "norm_step", 71))
keep = list(seq("out_persistent", "persistent_leaf", "stay", 71))
terms = parabola + norm + keep + [("once",)]
A, B, C = ({evaluate(t) for t in sequences}
           for sequences in (parabola, norm, keep))
S = {evaluate(t) for t in terms}
assert A == {(i, i*i, 0) for i in range(71)}
assert len(B) == 71 and all(x*x - 2*y*y == 1 and z == 1 for x, y, z in B)
assert C == {(0, 0, 2)} and S == A | B | C | {(0, 0, 3)}
masks = [lambda v: 1, lambda v: v[2], lambda v: v[2]*(v[2]-1),
         lambda v: v[2]*(v[2]-1)*(v[2]-2),
         lambda v: v[2]*(v[2]-1)*(v[2]-2)*(v[2]-3)]
panels = [{mask(g, v) for v in S} for g in masks]
assert [unmask(p) for p in panels] == [
    S, B | C | {(0, 0, 3)}, C | {(0, 0, 3)}, {(0, 0, 3)}, set()]
for length in range(2, 73):
    tail = {evaluate(t) for t in terms if size(t) >= length}
    assert tail & A and tail & B and tail & C and (0, 0, 3) not in tail
print("genuine terms:", len(terms), "distinct outputs:", len(S),
      "mask reconstruction:", [len(unmask(p)) for p in panels], "tail panels:", 71)

# A single genuinely singular context, with two different non-tail outputs.
H = ((1, 0, 0, 0, 0), (1, 1, 0, 0, 0), (1, 2, 1, 0, 0),
     (0, 0, 0, 0, 1), (0, 0, 0, 0, 0))
state = (1, 0, 0, 0, 1)
data = []
for n in range(85):
    c, a, b, u, v = state
    assert c == 1
    data.append((a, b, u + 2*v))
    state = tuple(sum(x*y for x, y in zip(row, state)) for row in H)
assert data == [(0, 0, 2), (1, 1, 1)] + [(n, n*n, 0) for n in range(2, 85)]
for cutoff in (0, 1, 2, 5, 15, 84):
    result = unmask({mask(lambda v: v[2], v) for v in data[cutoff:]})
    assert result == set(data[cutoff:2])
assert {mask(lambda _: 0, v) for v in data} == {(0, 0, 0, 0)}
print("singular pump:", len(data), "prefix exceptions:", data[:2], "tail points:", 83)
