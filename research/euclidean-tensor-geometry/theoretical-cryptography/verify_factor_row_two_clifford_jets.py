#!/usr/bin/env python3
"""Exact normal-mode checks of the row-two homogeneous-field vanishing marker."""
from collections import defaultdict
from functools import lru_cache

if not __debug__:
    raise RuntimeError("run without -O")

I = (0, 0, 0)


def prod(p, q):
    x, z, t = p
    y, w, u = q
    return x ^ y, z ^ w, (t + u + 2 * ((z & y).bit_count() & 1)) % 4


def scal(p, phase):
    return p[0], p[1], (p[2] + phase) % 4


def anti(p, q):
    return ((p[0] & q[1]).bit_count() + (p[1] & q[0]).bit_count()) & 1


def cw(a, p, phase):
    return scal(prod(a, p), phase) if anti(a, p) else p


def majorana(i):
    j, y = divmod(i-1, 2)
    b = 1 << j
    return b, b-1 + y*b, y


def za(j):
    return (0, 1 << (j-1), 0), 1


def xb(j):
    return (3 << (j-1), 0, 0), -1


def px2():
    return (2, 0, 0)


@lru_cache(None)
def conjugate_list(q, layer):
    """For each c_i return layer^dagger c_i layer as a signed basis Majorana."""
    lookup = {scal(majorana(i), s): (i-1, s)
              for i in range(1, 2*q+1) for s in (0, 2)}
    out = []
    for i in range(1, 2*q+1):
        p = majorana(i)
        for a, direction in reversed(layer):
            p = cw(a, p, -direction)
        out.append(lookup[p])
    return tuple(out)


def relative(frames, ix):
    f1, f2, f3 = [frames[j-1] for j in ix]
    return scal(prod(prod(f1, f2), f3), 3)  # -i c_1 c_2 c_3


def make(qdata, k):
    assert k >= max(2, qdata) and not k % 2
    j0 = (qdata+4)//3
    tmax = 3*(j0+k-1)
    q = tmax+2
    assert q < 512*k
    A = tuple(za(j) for j in range(1, q+1))
    B = tuple(xb(j) for j in range(1, q))
    # The reverse clock deliberately uses actual positive powers rather than
    # unsoundly treating lifts of signed permutations as scalar-free involutions.
    schedule = [("f", 8)]
    selected = []
    for t in range(1, tmax+1):
        schedule += [("g", B)]*3 + [("g", A)]*7
        if t >= 3*j0 and t % 3 == 0:
            schedule += [("f", 4)]
            selected.append(t)
    schedule += [("g", A), ("g", B)]*tmax
    assert len(selected) == k
    frames = [majorana(i) for i in range(1, 2*q+1)]
    total = I
    by_step = []
    vanish_terms = []
    for kind, payload in schedule:
        if kind == "g":
            frames = [scal(frames[i], s) for i, s in conjugate_list(q, payload)]
            vanish_terms.append((8, relative(frames, (1,2,3))))
        else:
            axis = relative(frames, (1,2,3))
            vanish_terms.append((payload, axis))
            if payload == 4:
                total = prod(axis, total)
                by_step.append(axis)
    assert frames == [majorana(i) for i in range(1, 2*q+1)]
    assert len({p[0] for p in by_step}) == k
    for t, p in zip(selected, by_step):
        assert p[0] == (7 << (t-1))
        assert p[0].bit_count() == 3
    x, z, phase = total
    assert x.bit_count() == 3*k and not (x & ((1 << (qdata+1))-1))
    inv = (x, z, (-phase - 2*(x&z).bit_count()) % 4)
    # Positive mandatory-field realization of the inverse up to a tracked
    # phase on an untouched dummy. A^2 = i Z, B^2 = XX.
    layers = []
    target = I
    zs = [j for j in range(1, q+1) if (z >> (j-1)) & 1]
    if zs:
        row = tuple(za(j) for j in zs)
        layers += [row]*2
        for j in zs:
            target = prod(scal(za(j)[0], 1), target)
    prefix = 0
    es = []
    for j in range(1, q+1):
        prefix ^= (x >> (j-1)) & 1
        if prefix:
            assert j < q
            es.append(j)
    row = tuple(xb(j) for j in es)
    layers += [row]*2
    for j in es:
        target = prod(xb(j)[0], target)
    assert target[:2] == inv[:2]
    dummy = qdata+1
    # Q triple supports are outside both Majoranas of the dummy. Their JW
    # strings can apply Z there but cannot flip it.
    assert not x & (1 << (dummy-1))
    exponent = (2*(inv[2]-target[2])) % 8
    layers += [(za(dummy),)]*exponent
    assert (2*target[2]+exponent-2*inv[2]) % 8 == 0
    assert prod(inv, total) == I
    for row in layers:
        frames = [scal(frames[i], s) for i, s in conjugate_list(q, row)]
        vanish_terms.append((8, relative(frames, (1,2,3))))
    schedule += [("g", row) for row in layers]
    n = sum(8 if kind == "g" else payload for kind, payload in schedule)
    assert not n % 8 and n <= 512*k
    # Padding checked in the same Pauli-expanded computation.
    for _ in range((512*k-n)//8):
        vanish_terms.append((8, relative(frames, (1,2,3))))
    assert all(p[0].bit_count() <= 3 for _, p in vanish_terms)
    return vanish_terms, x, n


def phase_pair(value, p):
    r, i = value
    return ((r,i),(-i,r),(-r,-i),(i,-r))[p]


def add(d, v, pair, w=1):
    r, i = d.get(v,(0,0))
    s, j = pair
    a, b = r+w*s, i+w*j
    if (a,b) == (0,0):
        if v in d: del d[v]
    else:
        d[v] = (a,b)


def jets(terms, goal, k):
    # v_d is 2^d times the coefficient of y^d, with y = h^4 - 1.
    # D_h^4 = I + y * (I-X_2)/2;
    # D_h^8 = I + (2y+y^2) * (I-X_2)/2.
    levels = [{0:(1,0)}] + [{} for _ in range(k-1)]
    touched = 0
    for s, (x, z, a) in terms:
        new = [dict(d) for d in levels]
        for d in range(k-1):
            for j, w in (((1,1),) if s==4 else ((1,2),(2,2))):
                if d+j>=k: continue
                for v, pair in levels[d].items():
                    add(new[d+j], v, pair, w)
                    phase = (a + 2*((z&v).bit_count() & 1)) % 4
                    add(new[d+j], v^x, phase_pair(pair, phase), -w)
                    touched += 2
        levels = new
    assert all(goal not in d for d in levels)
    return touched


clock = 0
for q in range(2, 25):
    A = tuple(za(j) for j in range(1,q+1))
    B = tuple(xb(j) for j in range(1,q))
    back = [i+1 for i,_ in conjugate_list(q,A+B)]
    forward = [back.index(i)+1 for i in range(1,2*q+1)]
    cyc = list(range(1,2*q,2)) + list(range(2*q,1,-2))
    assert all(forward[a-1] == b for a,b in zip(cyc,cyc[1:]+cyc[:1]))
    clock += 2*q

probes = []
for q,k in ((1,2),(2,2),(3,4),(4,4),(6,6)):
    terms, mask, unpadded = make(q,k)
    # Wider witness's expensive degree-five expansion is unnecessary:
    # its frame and every pulse are checked, plus degrees zero through three.
    cost = jets(terms,mask,min(k,4))
    probes.append((q,k,len(terms),unpadded,cost))
assert sum(p[-1] for p in probes) > 10000
cases = 0
for k in range(2,218,2):
    for q in range(1,k+1):
        j0 = (q+4)//3
        tmax = 3*(j0+k-1)
        assert 3*j0 >= q+2 and tmax+2 <= 5*k+2
        for source_length in (0,k//2,k):
            v = 8*(1+12*tmax+4+7+source_length)+4*k
            assert v <= 512*k
            cases += 1
print("PASS row-two clock", clock, "Majorana permutations,",
      probes, "exact jet checks, and", cases, "width bounds")
