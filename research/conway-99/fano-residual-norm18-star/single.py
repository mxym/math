"""Verify the last single high contacts. Optionally replay in a temporary directory."""

import argparse
import shutil
import subprocess
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory

from one_edge import HERE, read, replay, signatures


def build(folder, data, weighted):
    (folder / "signatures.txt").write_bytes(data)
    for name in ("search.cpp", "extension.cpp"):
        shutil.copyfile(HERE / name, folder / name)
    patches = ["one-edge.patch"]
    if weighted:
        patches.append("weights.patch")
    for name in patches:
        with (HERE / name).open() as patch:
            subprocess.run(["patch", "-p1"], cwd=folder, stdin=patch, check=True)
    subprocess.run(
        ["c++", "-std=c++17", "-O3", "extension.cpp", "-o", "extension"],
        cwd=folder,
        check=True,
    )


def cases():
    data, alpha = signatures()
    counts = Counter()
    groups = {}
    for i, row in enumerate(data.splitlines()):
        fields = tuple(map(int, row.split()))
        if i != fields[0]:
            raise ValueError("Signature number mismatch")
        if alpha[i] >= 2:
            counts["earlier"] += 1
        elif min(fields[-3:-1]) < -1:
            counts[f"fiber alpha={alpha[i]}"] += 1
        elif alpha[i] == 0:
            counts["remaining"] += 1
        else:
            groups[i] = sum(fields[8:10])
    expected = {
        "earlier": 63,
        "fiber alpha=0": 12,
        "fiber alpha=1": 13,
        "remaining": 595,
    }
    if counts != expected or Counter(groups.values()) != {3: 26, 4: 167, 5: 175}:
        raise ValueError("Unexpected partition")
    return data, groups


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay", action="store_true", help="rerun the checker")
    parser.add_argument("--reverse", action="store_true", help="use reverse checks")
    parser.add_argument("--range", type=int, nargs=2, default=(0, 1050))
    args = parser.parse_args()
    data, groups = cases()
    forward = read("one-edge-single.txt")
    reverse = read("one-edge-single-check.txt")
    if set(forward) != set(groups) or set(reverse) != {3, 252, 927}:
        raise ValueError("Wrong recorded coverage")
    if any(row[:-1] != forward[i][:-1] for i, row in reverse.items()):
        raise ValueError("Search-order discrepancy")
    print("low signatures charts projected Hall domains assignments survivors nodes")
    for low in (3, 4, 5):
        rows = [t[1:] for i, t in forward.items() if groups[i] == low]
        print(low, len(rows), *map(sum, zip(*rows)))
    lo, hi = args.range
    if not 0 <= lo <= hi <= 1050:
        raise ValueError("Bad signature range")
    if args.replay:
        records = reverse if args.reverse else forward
        for weighted in (False, True):
            tasks = {
                i: row
                for i, row in records.items()
                if lo <= i <= hi and (groups[i] > 3) == weighted
            }
            if tasks:
                with TemporaryDirectory() as scratch:
                    folder = Path(scratch)
                    build(folder, data, weighted)
                    replay(folder, tasks, args.reverse)


if __name__ == "__main__":
    main()
