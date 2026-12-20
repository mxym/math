"""Verify the single H-edge exclusion. Python 3.10+ and C++17."""

from argparse import ArgumentParser
from hashlib import sha256
from itertools import zip_longest
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
ENGINE = HERE.parent / "2026-12-20-rank-free-480" / "search.cpp"
SIZES = {"62": 17649, "44": 78470, "8": 166869}


def replay(d):
    exe = d / "test"
    subprocess.run(["c++", "-O3", "-std=c++17", ENGINE, "-o", exe], check=True)
    for deck in SIZES:
        with (d / f"{deck}.in").open("wb") as w:
            subprocess.run(
                [sys.executable, "-B", HERE / "generate.py", deck], stdout=w, check=True
            )
        with (d / f"{deck}.in").open("rb") as r, (d / f"{deck}.out").open("wb") as w:
            subprocess.run([exe], stdin=r, stdout=w, check=True)


def records(d):
    for deck, n in SIZES.items():
        with (d / f"{deck}.in").open("rb") as a, (d / f"{deck}.out").open("rb") as b:
            m = v = k = pos = big = 0
            for i, (x, y) in enumerate(zip_longest(a, b)):
                if i % 4096 == 0:
                    left = sha256()
                    right = sha256()
                source = x.split()
                assert len(source) == 36 and int(source[0]) == i
                j, c, t, h = map(int, y.split())
                assert (
                    i == j
                    and i < n
                    and min(c, t, h) >= 0
                    and ((t == 0 and h == c == 0) or (t > 0 and 35 <= h < 99))
                )
                m += c
                v += t
                pos += bool(t)
                k += 1
                big = max(big, h)
                left.update(x)
                right.update(y)
                if k % 4096 == 0 or k == n:
                    yield f"{deck} {k} {left.hexdigest()} {right.hexdigest()}\n"
            assert k == n
            yield f"total {deck} {n} {pos} {m} {v} {big}\n"


def main():
    if not __debug__:
        raise SystemExit("Enable assertions")
    cli = ArgumentParser()
    cli.add_argument("--input", type=Path, help="Check existing .in/.out records only")
    args = cli.parse_args()
    with TemporaryDirectory() as tmp:
        d = args.input or Path(tmp)
        if args.input is None:
            replay(d)
        results = "".join(records(d))
        assert results == (HERE / "counts.txt").read_text()
        print(*(s for s in results.splitlines() if s.startswith("total")), sep="\n")


if __name__ == "__main__":
    main()
