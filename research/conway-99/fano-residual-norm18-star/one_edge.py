"""Check the recorded one-edge exclusion and optionally replay in a temporary build."""

import argparse
import shutil
import subprocess
from collections import Counter
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory

from signatures import generate

HERE = Path(__file__).resolve().parent
DIGEST = "e8848b11096d44d7c61ebf2b300c5a4b1e68df39fd638349bfc31547c9a70490"


def signatures():
    sig = sorted(generate(1), key=lambda s: (s[1], sum(s[4][:2]), s))
    lines = []
    alphas = {}
    for i, s in enumerate(sig):
        p2, n2, u, v, low, adj, e, wu, wv, wp, wn, d, budget = s
        if (p2, n2, e) != ((1, 2), (1, 4), 1):
            raise ValueError("Unexpected orbit")
        alphas[i] = sum((p in p2) + (n in n2) for p, n in (u, v))
        fields = (i, e, *n2, *u, *v, *low, adj, wu, wv, *wp, *wn, *d, budget)
        lines.append(" ".join(map(str, fields)) + "\n")
    data = "".join(lines).encode()
    if sha256(data).hexdigest() != DIGEST:
        raise ValueError("Unexpected one-edge signatures")
    return data, alphas


def read(name):
    rows = {}
    for line in (HERE / name).read_text().splitlines():
        if line[:1].isdigit():
            row = tuple(map(int, line.split()))
            if len(row) != 8 or row[0] in rows or row[6]:
                raise ValueError(row)
            rows[row[0]] = row
    return rows


def build(folder, data):
    (folder / "signatures.txt").write_bytes(data)
    for name in ("search.cpp", "extension.cpp"):
        shutil.copyfile(HERE / name, folder / name)
    with (HERE / "one-edge.patch").open() as patch:
        subprocess.run(["patch", "-p1"], cwd=folder, stdin=patch, check=True)
    subprocess.run(
        ["c++", "-std=c++17", "-O3", "extension.cpp", "-o", "extension"],
        cwd=folder,
        check=True,
    )


def replay(folder, rows, reverse):
    for i, expected in rows.items():
        cmd = ["./extension", "--range", str(i), str(i)]
        if reverse:
            cmd.append("--reverse")
        proc = subprocess.run(
            cmd, cwd=folder, text=True, capture_output=True, check=True
        )
        got = tuple(map(int, proc.stdout.splitlines()[1].split()))
        if got != expected:
            raise ValueError(f"Signature {i} mismatch: {got} versus {expected}")
        print(*got, flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay", action="store_true", help="run both search orders")
    args = parser.parse_args()
    data, alphas = signatures()
    print("signatures", len(alphas), "by high count", dict(Counter(alphas.values())))
    targets = {i for i in alphas if alphas[i] >= 2}
    forward = read("one-edge-high.txt")
    reverse = read("one-edge-high-reverse.txt")
    if targets != set(forward) or targets != set(reverse):
        raise ValueError("Incomplete coverage")
    for i in targets:
        if forward[i][:-1] != reverse[i][:-1]:
            raise ValueError(f"Inconsistent orders at {i}")
    print("order charts projected Hall domains assignments survivors nodes")
    for name, records in (("forward", forward), ("reverse", reverse)):
        print(name, *map(sum, zip(*(row[1:] for row in records.values()))))
    if args.replay:
        with TemporaryDirectory() as scratch:
            folder = Path(scratch)
            build(folder, data)
            replay(folder, forward, False)
            replay(folder, reverse, True)


if __name__ == "__main__":
    main()
