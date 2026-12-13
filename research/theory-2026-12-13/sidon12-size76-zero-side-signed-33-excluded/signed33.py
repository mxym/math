"""Exact finite step for the signed 33-point correction. Python 3.10+, assertions on."""
from collections import Counter
from itertools import combinations

def parity(x):
    return x.bit_count() & 1

def kernel(checks, n):
    """Basis in n binary coordinates for the vectors orthogonal to all checks."""
    basis = [1 << i for i in range(n)]
    for v in checks:
        pivot = next((i for i, w in enumerate(basis) if parity(w & v)), None)
        if pivot is None:
            continue
        p = basis.pop(pivot)
        basis = [w ^ p if parity(w & v) else w for w in basis]
    return basis

def project(x, basis):
    return sum(parity(x & w) << i for i, w in enumerate(basis))

def walsh(row):
    h = 1
    while h < len(row):
        for s in range(0, len(row), 2*h):
            for i in range(s, s+h):
                row[i], row[i+h] = row[i]+row[i+h], row[i]-row[i+h]
        h *= 2

# Binary symplectic graph code; pointwise shifts act transitively.
G = [sum(1 << ((i+j) % 12) for j in (3, 5, 6, 7, 9)) for i in range(12)]
for i in range(12):
    assert not (G[i] >> i & 1)
    assert G[(i+1) % 12] == ((G[i] << 1) & 4095) | (G[i] >> 11)
    for j in range(12):
        assert ((G[i] >> j) ^ (G[j] >> i)) & 1 == 0
# The first components give the identity matrix; test the actual 4096 words.
weights = Counter((x | project(x,G)).bit_count() for x in range(4096))
assert weights == {0:1, 6:396, 8:1485, 10:1980, 12:234}
print("graph rows", G)
print("self-dual weight table", sorted(weights.items()))
K = kernel([1,G[0]],12)
assert len(K) == 10
lines = []
for i in range(1,12):
    x, y = project(1 << i,K), project(G[i],K)
    lines.append((x,y,x ^ y))
A = {x for line in lines for x in line}
B = {x ^ y for line, other in combinations(lines,2) for x in line for y in other}
C = set(range(1,1024)) - A - B
assert not (0 in A or 0 in B or A & B)
assert (len(A), len(B), len(C)) == (33,495,495)
print("shortened lines", lines)

# All anchor choices. Ambiguity between a and b has no effect on W.
cases = []
intersections = Counter()
for line in lines:
    for z in line:
        u,v = [x for x in line if x != z]
        for a in sorted(B):
            b = a ^ z
            if b not in B or a > b:
                continue
            w = int((a ^ u) in C) + int((a ^ v) in C)
            intersections[w] += 1
            if w == 2:
                cases.append((z,a,b))
assert intersections == {0:1314, 1:1566, 2:1080}
assert len(cases) == len(set(cases)) == 1080
print("overlap counts", sorted(intersections.items()))

def in_span(pivots, word):
    """Return True for a dependent column; otherwise append a new pivot."""
    while word:
        k = word.bit_length()
        if k not in pivots:
            pivots[k] = word
            return False
        word ^= pivots[k]
    return True

# Truth-table bit i = value at the 8-bit input i.
cubic = [sum(((x & y) == x) << y for y in range(256))
         for x in range(256) if x.bit_count() <= 3]
linear = [sum(parity(x & y) << y for y in range(256)) for x in range(256)]
def quartics(roots):
    H = kernel(roots,8)
    assert len(H) + len(roots) == 8
    return [linear[a] & linear[b] & linear[c] & linear[d]
            for a,b,c,d in combinations(H,4)]
single = {r:quartics([r]) for r in range(1,256)}
singles_checked = planes_checked = 0
summary = Counter()
for z,a,b in cases:
    coords = kernel([z,a],10)
    assert len(coords) == 8
    spec = [0]*256
    for x in A - {z}:
        spec[project(x,coords)] += 1
    walsh(spec)
    assert Counter(spec) == {32:1, 8:66, -8:70, 0:119}
    mask = sum((v != 0) << i for i,v in enumerate(spec))
    rhs = sum((v == -8 or v == 32) << i for i,v in enumerate(spec))
    base = {}
    for col in cubic:
        in_span(base, col & mask)
    assert len(base) == 93
    def passes(extra):
        trial = base.copy()
        for col in extra:
            in_span(trial, col & mask)
        return in_span(trial, rhs)
    R = [r for r in single if passes(single[r])]
    singles_checked += len(single)
    summary[len(R)] += 1
    for r,s in combinations(R,2):
        if s < (r ^ s) and (r ^ s) in R:
            planes_checked += 1
            assert not passes(quartics([r,s])), (z,a,b,r,s)
assert singles_checked == 1080*255
assert summary == {0:594, 1:405, 2:27, 3:54}
print("single-root tests", singles_checked)
print("single-root survivors per case", sorted(summary.items()))
print("compatible root planes actually tested", planes_checked)
print("surviving root planes 0")

