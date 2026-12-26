"""Reproduce both prism tests, the orbit audit, and the labeled-system count.

Requires Python 3.9+ and a C++20 compiler. No third-party libraries.
"""

import argparse
import hashlib
import itertools
from fractions import Fraction
from math import factorial
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
SHARED = HERE.parent / "steiner-21-existential-closure"
DIGEST = "3db99d3791d7361c855d6bbad9e1349eaf2afefe4d63bc0b7d4f8f55a4495cb5"
EXPECTED = {
    "BADCFEHGJILKNMPORQFCBEDALIHKJGRONQPMDGMAQKBPLNFICJRHEO": (2, 12),
    "BADCFEHGJILKNMPORQFCBEDALIHKJGRONQPMGMKOIQANERCPBHDLFJ": (6, 108),
    "BADCFEHGJILKNMPORQDCBARGFIHKJMLONQPECDABJOLQNEPGRIFKHM": (16, 168),
}


def require(ok, reason):
    if not ok:
        raise RuntimeError(reason)


def stabilizer(code):
    """Fix a color permutation. Map one vertex and propagate through all colored edges."""
    edges = [[ord(ch) - 65 for ch in code[i:i + 18]] for i in range(0, 54, 18)]
    points = set(range(18))

    def count(perm, images):
        if len(images) == 18:
            return 1
        x = min(points - images.keys())
        result = 0
        for y in points - set(images.values()):
            todo = [(x, y)]
            table = images.copy()
            while todo:
                i, j = todo.pop()
                if i in table:
                    if table[i] != j:
                        break
                    continue
                if j in table.values():
                    break
                table[i] = j
                todo.extend((edges[c][i], edges[perm[c]][j]) for c in range(3))
            else:
                result += count(perm, table)
        return result

    return sum(count(p, {}) for p in itertools.permutations(range(3)))


def check_model(sign):
    """Direct small check of each model, independent of the C++ completion search."""
    blocks = []
    for layer, direction in enumerate((1, 1, sign)):
        for i in range(7):
            blocks.append(tuple(7 * layer + (i + direction * j) % 7 for j in (0, 1, 3)))
    for i, j in itertools.product(range(7), repeat=2):
        blocks.append((i, j + 7, 14 + (-i - j) % 7))
    third = {}
    for block in blocks:
        for i, j, k in itertools.permutations(block):
            require((i, j) not in third, "Repeated pair")
            third[i, j] = k
    require(len(third) == 420, "Missing pair")
    triangles = {}
    for x, y, z in itertools.combinations(range(21), 3):
        if third[x, y] == z:
            continue
        core = {x, y, z}
        outer = frozenset((third[x, y], third[y, z], third[z, x]))
        previous = triangles.setdefault(outer, [])
        require(all(core & t for t in previous), "Prism in model")
        previous.append(core)
    require(sum(map(len, triangles.values())) == 1260, "Missing triangle")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--compiler", default="c++")
    parser.add_argument("--skip-direct", action="store_true",
                        help="skip the optional second test for prisms")
    args = parser.parse_args()
    for sign in (1, -1):
        check_model(sign)
    print("Both explicit systems passed.", flush=True)
    with TemporaryDirectory() as tmp:
        folder = Path(tmp)
        for src in (SHARED / "roots.cpp", SHARED / "audit.cpp", HERE / "search.cpp"):
            subprocess.run([args.compiler, "-std=c++20", "-O3", "-march=native",
                            str(src), "-o", str(folder / src.stem)], check=True)
        data = folder / "roots.txt"
        with data.open("wb") as out:
            subprocess.run([str(folder / "roots")], stdout=out, check=True)
        digest = hashlib.sha256(data.read_bytes()).hexdigest()
        require(digest == DIGEST, f"Unexpected root digest {digest}")
        with data.open("rb") as source:
            subprocess.run([str(folder / "audit")], stdin=source, check=True)

        def solve(*extra):
            with data.open("rb") as source:
                run = subprocess.run([str(folder / "search"), *extra], stdin=source,
                                     stdout=subprocess.PIPE, text=True, check=True)
            lines = run.stdout.splitlines()
            print(run.stdout, end="", flush=True)
            require(lines[-1] == "219104 27009 73804391 24", "Wrong search totals")
            require(len(lines) == 4, "Wrong number of successful roots")
            return {row.split()[0]: int(row.split()[1]) for row in lines[:-1]}

        counts = solve()
        if not args.skip_direct:
            require(counts == solve("--direct"), "Prism tests disagree")

    table = {r: (c, stabilizer(r)) for r, c in counts.items()}
    require(table == EXPECTED, f"Unexpected completion or stabilizer counts {table}")
    mass = sum(Fraction(c, s) for c, s in table.values())
    models = 70 * (Fraction(1, 882) + Fraction(1, 294))
    require(mass == models == Fraction(20, 63), "Mass mismatch")
    print("Normalized count", mass)
    print("Labeled systems containing a given block", 6 * factorial(18) * mass)
    print("Verified the two-class classification.")


if __name__ == "__main__":
    main()
