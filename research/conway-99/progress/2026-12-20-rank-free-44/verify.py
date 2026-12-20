"""Generate the signed families and check every block of the extension test."""

import os
import subprocess
import sys
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "2026-12-20-rank-free-62"
GEN = HERE.parent / "2026-12-20-rank-free-422"
STEP = 65536
FAMILIES = 67
CENSUS = (67838501, 36029488, 1921847694)


def catalogue():
    rows = subprocess.check_output([sys.executable, "-B", HERE / "supports.py"])
    assert [int(r.split()[0]) for r in rows.splitlines()] == list(range(FAMILIES))
    return rows


def replay(d, jobs, src, simple):
    exe = d / "check"
    subprocess.run(
        [
            os.environ.get("CXX", "c++"),
            "-O3",
            "-std=c++17",
            *(["-DSIMPLE"] if simple else []),
            "-I",
            GEN,
            SOURCE / "fast.cpp",
            "-o",
            exe,
        ],
        check=True,
    )

    def part(j):
        with (d / f"{j}.log").open("wb") as out, (d / f"{j}.info").open("wb") as err:
            subprocess.run([exe, str(j)], input=src, stdout=out, stderr=err, check=True)

    with ThreadPoolExecutor(max_workers=jobs) as pool:
        list(pool.map(part, range(FAMILIES)))


def tally(d):
    sums = []
    hashes = []
    for j in range(FAMILIES):
        rows = (d / f"{j}.info").read_text().splitlines()
        assert len(rows) == 1
        summary = tuple(map(int, rows[0].split()))
        k, tables, kept, n, neg, pos, masks, nodes, audits, hmasks, hnodes, hpassed = (
            summary
        )
        assert k == j and min(summary) >= 0 and kept <= tables and neg + pos == n
        raw = (d / f"{j}.log").read_bytes()
        blocks = [tuple(map(int, line.split())) for line in raw.splitlines()]
        assert [r[1] for r in blocks] == list(range(STEP, n, STEP)) + [n]
        start = 0
        for row in blocks:
            idx, end, bad, ok, m, v, largest, checked, _hm, hv, hp = row
            assert idx == j and min(row) >= 0 and bad + ok == end - start
            assert hv >= ok >= hp and v >= hp
            assert (v == 0 and m == largest == 0) or (v > 0 and 35 <= largest < 56)
            assert checked == (end + STEP - 1) // STEP
            start = end
        assert audits == blocks[-1][7]
        assert tuple(sum(r[k] for r in blocks) for k in (2, 3, 4, 5, 8, 9, 10)) == (
            neg,
            pos,
            masks,
            nodes,
            hmasks,
            hnodes,
            hpassed,
        )
        sums.append(summary)
        hashes.append(
            f"{j} {len(blocks)} {max(r[6] for r in blocks)} {sha256(raw).hexdigest()}\n"
        )
    totals = tuple(map(sum, zip(*(r[1:] for r in sums))))
    assert totals[:3] == CENSUS
    print("Totals", *totals)
    print(
        "Blocks",
        sum(int(x.split()[1]) for x in hashes),
        "max order",
        max(int(x.split()[2]) for x in hashes),
    )
    return "".join(" ".join(map(str, r)) + "\n" for r in sums), "".join(hashes)


def main():
    if not __debug__:
        raise SystemExit("Enable assertions")
    cli = ArgumentParser()
    cli.add_argument("--jobs", type=int, default=1)
    cli.add_argument(
        "--simple", action="store_true", help="Use checked ordinary division throughout"
    )
    cli.add_argument(
        "--input", type=Path, help="Check existing per-family .log and .info files"
    )
    args = cli.parse_args()
    assert 1 <= args.jobs <= FAMILIES
    src = catalogue()
    assert sha256(src).hexdigest() == (HERE / "signed.sha256").read_text().strip()
    with TemporaryDirectory() as tmp:
        d = args.input or Path(tmp)
        if not args.input:
            replay(d, args.jobs, src, args.simple)
        sums, hashes = tally(d)
        assert sums == (HERE / "summary.txt").read_text()
        assert hashes == (HERE / "digests.txt").read_text()
    print("PASS", "archived jobs" if args.input else "full replay")


if __name__ == "__main__":
    main()
