"""Generate all ten families and check every remaining common-neighbour demand."""
import argparse
import hashlib
import subprocess
import tempfile
from pathlib import Path
from catalogue import check, forests, mixed, pure, matrices

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "2026-12-20-rank-free-480" / "search.cpp"


def run(exe, name, rows, blocks, bases):
    data = "".join(" ".join(map(str, (i,) + a)) + "\n"
                   for i, a in enumerate(matrices(rows, blocks, bases))).encode("ascii")
    result = subprocess.run([exe], input=data, stdout=subprocess.PIPE, check=True).stdout
    table = [tuple(map(int, s.split())) for s in result.splitlines()]
    check(len(table) == len(bases) == 2433)
    for j, (i, masks, nodes, top) in enumerate(table):
        check(i == j and masks >= 0 and nodes >= 0)
        check((top == 0 and masks == nodes == 0) or (35 <= top < 56 and nodes > 0))
    return " ".join(map(str, (name, len(table), sum(r[3] == 0 for r in table),
                              sum(r[1] for r in table), sum(r[2] for r in table),
                              max(r[3] for r in table),
                              hashlib.sha256(data).hexdigest(),
                              hashlib.sha256(result).hexdigest())))


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument("--emit", action="store_true", help="print transcript without comparing")
    cli.add_argument("--cxx", default="c++")
    args = cli.parse_args()
    families = list(mixed()) + list(pure())
    check(len(families) == 10)
    bases = list(forests())
    lines = []
    with tempfile.TemporaryDirectory() as d:
        exe = Path(d) / "search"
        subprocess.run([args.cxx, "-std=c++17", "-O3", SOURCE, "-o", exe], check=True)
        for name, rows, blocks in families:
            line = run(exe, name, rows, blocks, bases)
            print(line, flush=True)
            lines.append(line)
    if not args.emit:
        check(lines == (HERE / "summary.txt").read_text().splitlines())
        print("PASS", len(families) * len(bases), "charts")


if __name__ == "__main__":
    main()
