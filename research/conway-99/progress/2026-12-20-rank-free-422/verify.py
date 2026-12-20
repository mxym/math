"""Replay the 4+2+2 calculation, or verify the accounting of completed jobs."""

import argparse
import hashlib
import os
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ENGINE = ROOT.parent / "2026-12-20-rank-free-480" / "search.cpp"
SOURCE = "1046b501c697b0a2b6dce549cd3ad0528036805c3c06ff0ce354ae7d165e738b"
STEP = 16384


def check(ok, reason):
    if not ok:
        raise RuntimeError(reason)


def replay(folder, jobs):
    # Import the unchanged general extension search, omitting only its CLI.
    body, marker, _ = ENGINE.read_bytes().partition(b"int main()")
    check(marker and hashlib.sha256(body).hexdigest() == SOURCE, "unexpected extension source")
    (folder / "extension.hpp").write_bytes(body)
    exe = folder / "run"
    subprocess.run(
        [
            os.environ.get("CXX", "c++"),
            "-std=c++17",
            "-O3",
            "-I",
            folder,
            ROOT / "run.cpp",
            "-o",
            exe,
        ],
        check=True,
    )
    source = subprocess.check_output([sys.executable, "-B", ROOT / "supports.py"])
    check(len(source.splitlines()) == 22, "signed catalogue")

    def worker(i):
        with (
            (folder / f"part{i}.log").open("wb") as out,
            (folder / f"part{i}.info").open("wb") as err,
        ):
            args = [exe] + [str(j) for j in range(i, 22, jobs)]
            subprocess.run(args, input=source, stdout=out, stderr=err, check=True)

    with ThreadPoolExecutor(max_workers=jobs) as pool:
        list(pool.map(worker, range(jobs)))


def rows(files):
    return sorted(
        tuple(map(int, s.split())) for p in files for s in p.read_text("ascii").splitlines()
    )


def render(table):
    return "".join(" ".join(map(str, t)) + "\n" for t in table)


def audit(blocks, sums):
    check([r[0] for r in sums] == list(range(22)), "missing or repeated family")
    check(all(len(r) == 8 and min(r) >= 0 and r[0] < 22 for r in blocks), "block format")
    for j, tables, kept, charts, neg, pos, masks, nodes, samples in sums:
        check(0 <= kept <= tables and pos + neg == charts, ("family", j))
        records = [t for t in blocks if t[0] == j]
        ends = list(range(STEP, charts, STEP)) + [charts]
        check([r[1] for r in records] == ends, ("coverage", j))
        start = 0
        for _, end, rejected, passed, words, visits, largest, audits in records:
            check(rejected + passed == end - start and visits >= passed, ("cases", j, end))
            check(
                (not passed and not words and not visits and not largest)
                or (passed and 35 <= largest < 56),
                ("search", j, end),
            )
            check(audits == (end + 4095) // 4096, ("sample count", j, end))
            start = end
        check(samples == records[-1][-1], ("audit total", j))
        check(
            tuple(sum(r[k] for r in records) for k in range(2, 6)) == (neg, pos, masks, nodes),
            ("totals", j),
        )
    totals = tuple(sum(r[k] for r in sums) for k in range(1, 9))
    check(totals[:3] == (573634, 314870, 17840012), "census")
    print("Tables, kept, charts, rejected, searched, masks, nodes, comparisons:", *totals)
    print("Blocks:", len(blocks), "maximum order:", max(t[6] for t in blocks))


def collect(folder):
    logs = sorted(folder.glob("*.log"))
    return rows(logs), rows([p.with_suffix(".info") for p in logs])


def main():
    cli = argparse.ArgumentParser()
    group = cli.add_mutually_exclusive_group()
    group.add_argument("--jobs", type=int, default=1)
    group.add_argument("--input", type=Path, help="completed .log/.info pairs")
    group.add_argument("--receipts", action="store_true", help="only check saved accounting")
    args = cli.parse_args()
    check(1 <= args.jobs <= 22, "worker count")
    transcript = [ROOT / "blocks.txt", ROOT / "summary.txt"]
    stored = [rows([p]) for p in transcript]
    if args.receipts:
        audit(*stored)
        print("Checked saved counts only")
        return
    with tempfile.TemporaryDirectory() as d:
        folder = args.input or Path(d)
        if not args.input:
            replay(folder, args.jobs)
        result = collect(folder)
        audit(*result)
        for a, b in zip(stored, result):
            check(a == b, "different transcript")
    print("PASS", "saved jobs" if args.input else "complete replay")


if __name__ == "__main__":
    main()
