"""Exhaust the four matched cubes, or verify just the 114 final cases."""

import argparse
import os
import runpy
import subprocess
import tempfile
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import permutations
from pathlib import Path

HERE = Path(__file__).resolve().parent
PRIOR = HERE.parent / "2026-12-20-no-five-matched-cubes" / "verify.py"
SAVED = HERE / "terminal.txt"


def require(ok, what):
    if not ok:
        raise ValueError(what)


def normalized(a):
    for r in permutations(range(4)):
        for s in permutations(range(4)):
            v = [4 * r[0] + j for j in s]
            for i in r[1:]:
                v.extend((a[j] & (15 << (4 * i))).bit_length() - 1 for j in v[:4])
            require(sorted(v) == list(range(16)), "invalid change of labels")
            yield (
                tuple(sum(1 << j for j, x in enumerate(v) if a[i] >> x & 1) for i in v),
                v,
            )


def line(t):
    return " ".join(map(str, t)) + "\n"


def groups():
    bases = list(runpy.run_path(str(PRIOR))["prefix"]())
    seen = set()
    out = []
    for a in map(tuple, bases):
        if a in seen:
            continue
        aut = []
        for b, p in normalized(a):
            seen.add(b)
            if a == b:
                aut.append(p)
        require(aut, "missing identity")
        out.append(line([*a, len(aut), *(v for p in aut for v in p)]))
    require((len(bases), len(out)) == (219, 28), "prefix classes")
    return "".join(out)


def compile_cpp(d, name, simple):
    exe = d / name
    flags = ["-DSIMPLE"] if simple else []
    subprocess.run(
        [
            os.environ.get("CXX", "c++"),
            "-O3",
            "-std=c++17",
            *flags,
            HERE / (name + ".cpp"),
            "-o",
            exe,
        ],
        check=True,
    )
    return exe


def parse(t):
    return [tuple(map(int, s.split())) for s in t.splitlines()]


def totals(rows):
    require([r[0] for r in rows] == list(range(28)), "family indices")
    for r in rows:
        require(len(r) == 21 and min(r) >= 0, "row format")
        (
            _,
            words,
            _covers,
            _forced,
            sides,
            canon,
            p28,
            p32,
            p36,
            trip,
            p40,
            quad,
            p44,
            full,
            square,
            lower,
            live,
            bad,
            short,
            attempts,
            items,
        ) = r
        require(words < 100 and sides >= canon >= p28 >= p32 >= p36, "positive graph")
        require(
            trip >= p40 and quad >= p44 == full + lower and square <= full,
            "Gram counts",
        )
        require(
            square + lower == bad + short + live and attempts >= items, "terminal count"
        )
    sums = [sum(v) for v in zip(*rows)]
    require(sums[16] == 114, "unexpected number of terminals")
    print("First stage totals", *sums[2:])


def first(exe, source, jobs):
    def one(i):
        p = subprocess.run(
            [exe, str(i), str(i)],
            input=source,
            text=True,
            capture_output=True,
            check=False,
        )
        require(p.returncode in (0, 1), (i, p.stderr[-300:]))
        rows = parse(p.stdout)
        require(
            len(rows) == 1 and rows[0][0] == i and len(rows[0]) == 21, "missing count"
        )
        require(bool(rows[0][16]) == bool(p.returncode), "exit status")
        return p.stdout, p.stderr

    with ThreadPoolExecutor(max_workers=jobs) as pool:
        res = list(pool.map(one, range(28)))
    return tuple("".join(z) for z in zip(*res))


def last(exe, records, counts):
    data = []
    for s in records.splitlines():
        head, *rest = s.split()
        require(head == "live" and len(rest) == 38, "terminal format")
        data.append(tuple(map(int, rest)))
    require(
        Counter(t[0] for t in data) == Counter({r[0]: r[16] for r in counts if r[16]}),
        "terminal coverage",
    )
    result = parse(subprocess.check_output([exe], input=records, text=True))
    require(len(data) == len(result) == 114, "missing replay")
    checks = []
    for i, (t, r) in enumerate(zip(data, result)):
        require(
            len(r) == 9 and r[:4] == (i, *t[:3]) and r[-1] == 0, "unresolved terminal"
        )
        # The visit ordinal can depend on how equal-sized demands are ordered.
        checks.append((t[0], *t[2:], *r[4:-1]))
    print("Terminal ranks", dict(Counter(t[2] for t in data)))
    print(
        "Individual rows, cover calls",
        sum(r[4] for r in result),
        sum(r[7] for r in result),
    )
    return "".join(map(line, sorted(checks)))


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--jobs", type=int, default=1)
    cli.add_argument("--simple", action="store_true", help="ordinary exact division")
    cli.add_argument(
        "--terminal", action="store_true", help="only the saved terminal graphs"
    )
    a = cli.parse_args()
    require(1 <= a.jobs <= 28, "worker count")
    expected = (HERE / "counts.txt").read_text()
    saved = SAVED.read_text()
    source = groups()
    with tempfile.TemporaryDirectory() as folder:
        d = Path(folder)
        if a.terminal:
            summary = expected
            logs = "".join(
                "live " + line((t[0], i, *t[1:-4])) for i, t in enumerate(parse(saved))
            )
        else:
            summary, logs = first(compile_cpp(d, "run", a.simple), source, a.jobs)
        require(summary == expected, "first-stage transcript")
        counts = parse(summary)
        totals(counts)
        actual = last(compile_cpp(d, "cover", a.simple), logs, counts)
        require(saved == actual, "terminal transcript")
    print("PASS", "saved terminals only" if a.terminal else "complete replay")


if __name__ == "__main__":
    main()
