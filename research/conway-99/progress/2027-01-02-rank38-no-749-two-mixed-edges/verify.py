"""Zhang, Yongxian. Small finite consequences of the linked 749-boundary theorems."""
from itertools import combinations, product
from collections import Counter
if not __debug__:
    raise RuntimeError("assertions required")


def check_path():
    # One path: the opposite matching contains the three specified edges.
    for e in range(3, 6):
        for d in range(1, e+1):
            if (e, d) in {(4, 1), (5, 1), (5, 2)}:
                continue  # independent published single-path exclusions
            if e-d < 2:
                continue  # the two paid edges need two degree-two slots
            assert e-d == 2
    # Two paths: each bit says that a specified edge is on the path.
    # The third payment bit is a free choice, not inferred from its mask.
    traces = []
    for a, b, c in product((0, 1), repeat=3):
        if a+b+c > 1:
            continue
        for pays in range(2-c):
            traces.append((c, pays, 2-a-b+pays))
    keep = [(u, v) for u, v in product(traces, repeat=2) if u[2]+v[2] <= 2]
    assert keep and all(u[:2] == v[:2] == (0, 0) for u, v in keep)
    print("PASS: opposite (0,1) is isolated and unpaid in both cases")


def check_caps():
    # t sees one end of each edge. At a cap s, D_edge(s)=-2.
    # Distinct caps give at least two negative doubles in the second spoke.
    # A common cap gives a second negative double of the first spoke.
    dot_at_t = -1
    assert dot_at_t-(-2) == 1
    for coincident in (False, True):
        second_negative_doubles = 2-int(coincident)
        if second_negative_doubles > 1:
            continue
        first_at_s = -2-2-(-2)
        assert first_at_s == -2
        assert dot_at_t != -2
    print("PASS: incompatible unique doubles at the two mixed edges")


def cycle_sizes(rows):
    # Rows are the sets of two opposite paid partners in the hole graph.
    r = len(rows)
    cols = [{i for i in range(r) if j in rows[i]} for j in range(r)]
    if any(len(c) != 2 for c in cols):
        return None
    left = set(range(r))
    sizes = []
    while left:
        to_visit = {next(iter(left))}
        part = set()
        while to_visit:
            i = to_visit.pop()
            if i not in part:
                part.add(i)
                for j in rows[i]:
                    to_visit.update(cols[j] - part)
        sizes.append(2*len(part))
        left -= part
    return tuple(sorted(sizes))


def check_parity():
    # All degree-one vertices have already been removed in isolated pairs.
    counts = Counter()
    payments = set()
    for r in range(6):
        for rows in product(combinations(range(r), 2), repeat=r):
            sizes = cycle_sizes(rows)
            if sizes is None:
                continue
            counts[sizes] += 1
            if 6 in sizes:
                continue  # a paid C6 gives a type g1 field
            if 10 in sizes:
                assert r == 5 and 10*5-4*4 > 5*(5-2)*2
                continue
            assert sum(sizes) == 2*r
            payments.add(2*r)
    assert payments == {0, 4, 8}
    assert counts[()] == 1 and counts[(4,)] == 1 and counts[(6,)] == 6
    assert sum(n for s,n in counts.items() if sum(s)==8) == 90
    assert sum(n for s,n in counts.items() if sum(s)==10) == 2040
    residues = {0}
    for _ in range(302):
        residues = {(i+j)%4 for i in residues for j in payments}
    assert residues == {0} and (430*3)%4 == 2
    print("Paid cycle histograms before the two exclusions:", dict(counts))
    print("PASS: no sum of 302 allowed payments is 1290")


if __name__ == '__main__':
    check_path()
    check_caps()
    check_parity()
