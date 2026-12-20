"""Check the partition and recorded counts. Optionally replay selected signatures."""

import argparse
import subprocess
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def group(row):
    _, e, n0, n1, p, n, q, m, a, b, shared_high, *_ = row
    if e != 2 or (n0, n1) not in {(1, 2), (1, 5)}:
        raise ValueError(row)
    star = n1 == 5
    if a + b == 5:
        return "star-five" if star else "matching-five"
    if star and a + b == 3:
        return "normal"
    if min(p, q) <= 2 or n in (n0, n1) or m in (n0, n1):
        return "high-labels"
    if a + b == 4 and shared_high:
        return "shared-mixed"
    if 3 in (a, b):
        return "all-low"
    if p == q or n == m:
        return "same-label"
    if star:
        return "star"
    return "remaining"


def read(name):
    rows = {}
    for line in (HERE / f"{name}.txt").read_text().splitlines():
        if not line[:1].isdigit():
            continue
        row = tuple(map(int, line.split()))
        if row[0] in rows:
            raise ValueError(f"Repeated signature {row[0]} in {name}")
        rows[row[0]] = row
    return rows


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--list", action="store_true", help="list the new signatures")
    ap.add_argument("--replay", action="store_true", help="run the C++ checker")
    ap.add_argument(
        "--range", type=int, nargs=2, default=(0, 367), metavar=("LO", "HI")
    )
    args = ap.parse_args()

    sig = read("signatures")
    if sorted(sig) != list(range(368)):
        raise ValueError("Run signatures.py first")
    groups = {i: group(row) for i, row in sig.items()}
    early = set()
    for name in ("normal", "matching-five", "star-five", "high-labels", "shared-mixed"):
        counts = read(name)
        extra = {46, 197} if name == "shared-mixed" else set()
        if set(counts) != {i for i in sig if groups[i] == name} | extra:
            raise ValueError(f"Wrong signature set in {name}")
        for i, row in counts.items():
            if len(row) != (9 if name == "normal" else 8) or row[-2] != 0:
                raise ValueError(f"Check {name} signature {i}")
        early.update(counts)
    results = read("two-edge-reduction")
    if set(results) != {
        i for i in sig if groups[i] in {"all-low", "same-label", "star"}
    }:
        raise ValueError("Wrong signature set for the reduction")
    for i, row in results.items():
        if len(row) != 8 or row[6] != 0:
            raise ValueError(f"Check reduction signature {i}")
    reverse = read("two-edge-reduction-check")
    if set(reverse) != {6, 101, 230}:
        raise ValueError("Wrong reverse checks")
    for i, row in reverse.items():
        if row[:-1] != results[i][:-1]:
            raise ValueError(f"Reverse check mismatch at {i}")
    left = set(sig) - early - set(results)
    if len(left) != 46 or any(groups[i] != "remaining" for i in left):
        raise ValueError("Wrong remainder")

    if not args.list:
        print("earlier", len(early), "reduction", len(results), "remaining", len(left))
        print("groups", dict(Counter(groups.values())))
        print("group charts projected Hall domains assignments survivors nodes")
        for name in ("all-low", "same-label", "star"):
            rows = [r[1:] for i, r in results.items() if groups[i] == name]
            print(name, *map(sum, zip(*rows)))
    lo, hi = args.range
    if not 0 <= lo <= hi <= 367:
        raise ValueError("Bad range")
    for i in sorted(results):
        if not lo <= i <= hi:
            continue
        if args.list:
            print(i)
        if args.replay:
            proc = subprocess.run(
                [str(HERE / "extension"), "--range", str(i), str(i)],
                cwd=HERE,
                text=True,
                check=True,
                capture_output=True,
            )
            got = tuple(map(int, proc.stdout.splitlines()[1].split()))
            if got != results[i]:
                raise ValueError(f"Replay mismatch at {i}: {got} versus {results[i]}")
            print(*got, flush=True)


if __name__ == "__main__":
    main()
