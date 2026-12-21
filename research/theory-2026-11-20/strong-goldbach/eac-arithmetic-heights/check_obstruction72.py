"""Integer checks for the four-factor model in FourFactorModel.md."""
from collections import Counter
from itertools import combinations
from math import factorial, prod
from pathlib import Path

N = 72


def multiplicity(indices):
    return prod(factorial(k) for k in Counter(indices).values())


def verify():
    cells = {}
    single = Counter()
    pair = Counter()
    mass = Counter()
    for line in Path(__file__).with_name('obstruction72.txt').read_text().splitlines():
        *row, w = map(int, line.split())
        row = tuple(row)
        assert row not in cells and w > 0
        assert len(row) in (3, 4) and sorted(row) == list(row)
        assert sum(row) == N and row[0] >= 2 and row[-1] < N // 2
        cells[row] = w
        mass[len(row)] += w
        if len(row) == 3:
            for a in row:
                single[a] += w
        else:
            small, big = row[:3], row[3]
            assert big > N // 3 > small[-1]
            assert small[0] + big >= N // 2 + 2
            single[big] -= w
            for a in small:
                single[a] += w
            for bc in combinations(small, 2):
                pair[bc] += w
    den = 2 * mass[3]
    assert den > 0
    for row, w in cells.items():
        assert w * multiplicity(row) * prod(a + 1 for a in row) < N * den
    for a, w in single.items():
        assert abs(w) * (a + 1) * (N - a + 1) < N * den
    for (b, c), w in pair.items():
        assert (w * multiplicity((b, c)) * (b + 1) * (c + 1)
                * (N - b - c + 2)) < N * den
    assert sum(pair.values()) == 3 * mass[4]
    assert sum(single.values()) == 3 * mass[3] + 2 * mass[4]
    print(f'{len(cells)} cells, denominator {den}, quadruple numerator {mass[4]}')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Use ordinary Python with assertions enabled.')
    verify()
