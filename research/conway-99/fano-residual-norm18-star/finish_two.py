"""Verify coverage of the last two-edge cases and optionally replay selected jobs."""

import argparse
import shutil
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

from two_edge import HERE, group, read

WEIGHTED = {55, 61, 68, 90, 102}


def prepare(directory, use_weights):
    for name in ("extension.cpp", "search.cpp", "signatures.txt"):
        shutil.copyfile(HERE / name, directory / name)
    if use_weights:
        with (HERE / "weights.patch").open() as f:
            subprocess.run(["patch", "-p1"], cwd=directory, stdin=f, check=True)
    subprocess.run(
        ["c++", "-O3", "-std=c++17", "extension.cpp", "-o", "extension"],
        cwd=directory,
        check=True,
    )


def replay(results, reverse):
    for use_weights in (False, True):
        selected = {
            i: row for i, row in results.items() if (i in WEIGHTED) == use_weights
        }
        if not selected:
            continue
        with TemporaryDirectory() as scratch:
            directory = Path(scratch)
            prepare(directory, use_weights)
            for i, row in selected.items():
                cmd = ["./extension", "--range", str(i), str(i)]
                if reverse:
                    cmd.append("--reverse")
                run = subprocess.run(
                    cmd,
                    cwd=directory,
                    text=True,
                    check=True,
                    capture_output=True,
                )
                got = tuple(map(int, run.stdout.splitlines()[1].split()))
                if got != row:
                    raise ValueError(f"Signature {i} mismatch: {got} versus {row}")
                print(*got, flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay", action="store_true", help="run the C++ checker")
    parser.add_argument(
        "--reverse", action="store_true", help="select the reversed checks"
    )
    parser.add_argument(
        "--range", type=int, nargs=2, default=(0, 367), metavar=("LO", "HI")
    )
    args = parser.parse_args()
    signatures = read("signatures")
    todo = {i for i, row in signatures.items() if group(row) == "remaining"}
    forward = read("two-edge-final")
    reverse = read("two-edge-final-check")
    if set(forward) != todo or len(todo) != 46 or not WEIGHTED <= todo:
        raise ValueError("Wrong coverage")
    if set(reverse) != {26, 68}:
        raise ValueError("Wrong spot checks")
    for i, row in forward.items():
        if len(row) != 8 or row[6]:
            raise ValueError(f"Check signature {i}")
    for i, row in reverse.items():
        if len(row) != 8 or row[:-1] != forward[i][:-1]:
            raise ValueError(f"Reverse mismatch at {i}")
    print(
        "weighted signatures charts projected Hall domains assignments survivors nodes"
    )
    for weighted in (False, True):
        rows = [row[1:] for i, row in forward.items() if (i in WEIGHTED) == weighted]
        print(weighted, len(rows), *map(sum, zip(*rows)))
    lo, hi = args.range
    if not 0 <= lo <= hi <= 367:
        raise ValueError("Bad signature range")
    rows = reverse if args.reverse else forward
    if args.replay:
        replay({i: row for i, row in rows.items() if lo <= i <= hi}, args.reverse)


if __name__ == "__main__":
    main()
