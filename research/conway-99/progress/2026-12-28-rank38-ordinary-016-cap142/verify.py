"""Check the ordinary incidence counts and the exact integer profile table."""
from itertools import combinations
import os
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent


def incidence():
    rows = (53, 77, 83, 106, 154, 166, 169, 212)
    transpose = tuple(sum(1 << i for i, row in enumerate(rows) if row >> j & 1)
                      for j in range(8))
    for mat in (rows, transpose):
        for x, row in enumerate(mat):
            tips = {j for j in range(8) if row >> j & 1}
            assert len(tips) == 4
            others = [row & mat[j] for j in range(8) if x != j]
            full = [v for v in others if v.bit_count() == 2]
            private = [v for v in others if v.bit_count() == 1]
            assert len(set(full)) == len(full) == 5
            assert len(set(private)) == len(private) == 2
            assert set(full) | {sum(private)} == {
                (1 << i) + (1 << j) for i, j in combinations(tips, 2)}
            assert sorted(sum(v >> i & 1 for v in full) for i in tips) == [2, 2, 3, 3]


def main():
    if not __debug__:
        raise RuntimeError('assertions required')
    incidence()
    with tempfile.TemporaryDirectory() as name:
        exe = Path(name) / 'stars'
        subprocess.run([os.getenv('CXX', 'c++'), '-std=c++17', '-O3',
                        HERE / 'stars.cpp', '-o', exe], check=True)
        output = subprocess.check_output([exe], text=True)
        assert output == (HERE / 'replay.txt').read_text()
        print(output, end='')
    assert 99*23//16 == 142


if __name__ == '__main__':
    main()
