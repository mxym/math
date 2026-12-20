"""Replay the original-Fano search or verify its complete, unedited stdout files."""
import argparse
import hashlib
import os
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
COUNT = 33508
WIDTH = 256
TYPES = Counter({(1, 37, -1): 18058, (1, 37, 1): 11389, (2, 36, 1): 369,
                 (3, 36, -1): 3692, (4, 36, -1): 3692})
FIELDS = "lifts IJ U V ps4 depth4 depth5 depth6 depth7 depth8 survivors".split()


def require(ok, message):
    if not ok:
        raise ValueError(message)


def replay(folder, jobs):
    exe = folder / "original"
    subprocess.run([os.environ.get("CXX", "c++"), "-O3", "-std=c++17",
                    str(HERE / "original.cpp"), "-o", str(exe)], check=True)

    def run(i):
        with (folder / f"{i}.log").open("wb") as f:
            subprocess.run([str(exe), str(i), str(COUNT), str(jobs)], stdout=f, check=True)

    with ThreadPoolExecutor(max_workers=jobs) as pool:
        list(pool.map(run, range(jobs)))


def digest(rows):
    return hashlib.sha256("".join(" ".join(map(str, r)) + "\n" for r in rows).encode()).hexdigest()


def summarize(folder):
    data = [[] for _ in range(COUNT)]
    for path in folder.glob("*.log"):
        for line in path.read_text("ascii").splitlines():
            r = tuple(map(int, line.split()))
            require(len(r) == 16 and 0 <= r[0] < COUNT and min(r[5:]) >= 0, (path, r))
            require(r[2:5] in TYPES and r[-1] == 0, ("unexpected type or survivor", r))
            data[r[0]].append(r)
    last = -1
    types = Counter()
    groups = [Counter() for _ in range(5)]
    for i, bucket in enumerate(data):
        bucket.sort()
        require([r[2] for r in bucket] in ([1], [2], [3, 4]), ("missing or duplicate mode", i))
        mask = bucket[0][1]
        require(last < mask < (1 << 39) and mask.bit_count() == 15, ("mask", i))
        last = mask
        for r in bucket:
            require(r[1] == mask, ("mode mismatch", i))
            types[r[2:5]] += 1
            for group in (groups[0], groups[r[2]]):
                group.update(dict(zip(FIELDS, r[5:])))
    require(types == TYPES, types)
    for i, group in enumerate(groups):
        print(i or "total", *(f"{k}={group[k]}" for k in FIELDS))
    lines = ["start stop modes sha256"]
    for start in range(0, COUNT, WIDTH):
        stop = min(COUNT, start + WIDTH)
        rows = [r for bucket in data[start:stop] for r in bucket]
        lines.append(f"{start} {stop} {len(rows)} {digest(rows)}")
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    p = parser.add_mutually_exclusive_group()
    p.add_argument("--jobs", type=int, default=1, help="number of independent C++ processes")
    p.add_argument("--input", type=Path, help="directory of complete *.log outputs instead of rerunning")
    args = parser.parse_args()
    require(args.jobs > 0, "jobs must be positive")
    with tempfile.TemporaryDirectory() as tmp:
        if args.input is None:
            replay(Path(tmp), args.jobs)
        actual = summarize(args.input or Path(tmp))
    require(actual == (HERE / "receipts.txt").read_text("ascii"), "receipt mismatch")
    print(f"Verified {COUNT} diagrams, {sum(TYPES.values())} modes, no survivor.")


if __name__ == "__main__":
    main()
