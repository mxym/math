"""Zhang, Yongxian. Python 3 standard library; no supplied certificates."""
from itertools import combinations


def lower(adj):
    # By matching symmetry the zeros are partners when p~q, and are
    # nonpartners when p and q have two common neighbors (lambda=1).
    zeros = {0, 1 if adj else 2}
    tips = set(range(14)) - zeros
    center = 0 if adj else 1
    npos = 6 if adj else 4
    hist = {}
    for pos_t in combinations(sorted(tips), npos):
        pos = set(pos_t)
        neg = tips - pos
        assert len(pos) - len(neg) == -4 * center
        src, dst = (pos, neg) if adj else (neg, pos)
        ask = sum(4 + ((x ^ 1) in src) for x in src)
        got = sum(((x ^ 1) in dst) + center for x in src)
        min_mass = len(dst) + center + (ask - got + 1) // 2
        hist[min_mass] = hist.get(min_mass, 0) + 1
    return hist


a, b = lower(True), lower(False)
assert (min(a), min(b)) == (15, 16)
assert (sum(a.values()), sum(b.values())) == (924, 495)
for c in range(45, 86, 2):
    L = [2*(s+t)-c-5 for s in range(16, 27, 2)
         for t in range(s, 27, 2) if 2*(s+t)-c-5 >= 14]
    assert L and max(L) == 99-c
    if c >= 71:
        assert max(L) < 2*min(a)
    elif c == 69:
        assert max(L) < 2*min(b) and L.count(30) == 1
print("adjacent root: 924 profiles; minimum required mass 15")
print("nonadjacent root: 495 profiles; minimum required mass 16")
print("21 shell checks; c=69 capacity two, c>=71 capacity one: PASS")
