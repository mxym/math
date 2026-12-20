"""Full replay for one value of m, or verify saved stdout/stderr files."""
import argparse
import hashlib
import os
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
import tempfile
from terminal import require, terminal

HERE = Path(__file__).resolve().parent
PRIOR = {33279, 33287}
SIZES = {3: 2647, 4: 13371, 5: 13723, 6: 3519, 7: 242, 8: 5, 9: 1}
FIELDS = "rows IJ U V core4 dep4 dep5 dep6 dep7 dep8 leaves".split()
MODES = {2: (36, 1), 3: (36, -1), 4: (35, None), 5: (35, None)}


def catalogue(lines, m):
    cat = {}
    sizes = Counter()
    last = -1
    for k, s in enumerate(lines):
        i, mask, parameter = map(int, s.split())
        require(i == k and last < mask < 2**39 and mask.bit_count() == 15, ("catalogue", i))
        sizes[parameter] += 1
        if parameter == m and i not in PRIOR:
            cat[i] = mask
        last = mask
    require(sizes == SIZES and len(cat) == SIZES[m] - 2 * (m == 7), "catalogue counts")
    return cat


def replay(folder, exe, m, jobs):
    def run(j):
        with (folder / f"{j}.log").open("wb") as out, (folder / f"{j}.info").open("wb") as err:
            subprocess.run([exe, str(j), "33502", str(jobs), str(m)],
                           stdout=out, stderr=err, check=True)
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        list(pool.map(run, range(jobs)))


def read(folder, cat):
    data = defaultdict(dict)
    cases = Counter()
    for path in folder.glob("*.log"):
        for line in path.read_text("ascii").splitlines():
            r = tuple(map(int, line.split()))
            require(len(r) == 16 and min(r[5:]) >= 0, (path, r))
            i, mask, mode, rank, sign = r[:5]
            require(cat.get(i) == mask and mode in MODES and mode not in data[i], (path, r))
            rr, ss = MODES[mode]
            require(rank == rr and abs(sign) == 1 and (ss is None or sign == ss), (path, r))
            require(r[-1] <= r[-2], ("leaf count", r))
            data[i][mode] = r
        for line in path.with_suffix(".info").read_text("ascii").splitlines():
            t = line.split()
            if line in ("Catalogue size 33508", "Marked catalogue size 33508"):
                continue
            require(len(t) == 12 and t[0] == "surviving" and t[2] == "mode", (path, line))
            cases[(int(t[1]), int(t[3]), tuple(map(int, t[4:])))] += 1
    require(data.keys() == cat.keys(), "missing or extra diagrams")
    totals = Counter()
    for (i, mode, rows), n in cases.items():
        totals[i, mode] += n
    for i, group in data.items():
        require(sorted(group) in ([2], [3], [4, 5]), ("missing mode", i))
        require(len({v[4] for v in group.values()}) == 1, ("mixed signs", i))
        for mode, r in group.items():
            require(totals.pop((i, mode), 0) == r[-1], ("leaf log", i))
    require(not totals, "unexpected leaves")
    return data, cases


def line(items):
    return " ".join(map(str, items)) + "\n"


def summarize(m, cat, folder):
    data, cases = read(folder, cat)
    rows = [data[i][k] for i in sorted(data) for k in sorted(data[i])]
    for mode in [0, *sorted({r[2] for r in rows})]:
        group = [r[5:] for r in rows if mode == 0 or mode == r[2]]
        print("mode", mode or "all", "records", len(group),
              *(f"{name}={sum(v)}" for name, v in zip(FIELDS, zip(*group))))
    if m == 7:
        proof = "# index mask mode rank sign " + " ".join(FIELDS) + "\n"
        proof += "".join(map(line, rows))
    else:
        proof = "# firstIndex lastIndex records sha256\n"
        indices = sorted(cat)
        for k in range(0, len(indices), 64):
            part = indices[k:k+64]
            block = [data[i][u] for i in part for u in sorted(data[i])]
            digest = hashlib.sha256("".join(map(line, block)).encode()).hexdigest()
            proof += line([part[0], part[-1], len(block), digest])
    leaves = "# index mask mode multiplicity I J U V s2 s3 s6 s7 test details\n"
    labels = Counter()
    for (i, mode, rows), count in sorted(cases.items()):
        result = terminal(cat[i], rows, use_columns=(m != 7))
        labels[result[0]] += 1
        leaves += line([i, cat[i], mode, count, *rows, *result])
    print(len(cat), "diagrams,", len(cases), "terminal records,", dict(labels))
    return {f"proof-m{m}.txt": proof, f"leaves-m{m}.txt": leaves}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--m", type=int, default=7, choices=range(3, 8))
    parser.add_argument("--scalar", action="store_true", help="disable the Arm vector path")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--jobs", type=int, default=1)
    group.add_argument("--input", type=Path, help="saved *.log and corresponding *.info files")
    args = parser.parse_args()
    require(args.jobs > 0, "positive worker count required")
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        exe = folder / "stars"
        flags = ["-DSCALAR"] if args.scalar else []
        subprocess.run([os.environ.get("CXX", "c++"), "-std=c++17", "-O3", *flags,
                        str(HERE / "stars.cpp"), "-o", exe], check=True)
        source = subprocess.check_output([exe, "--catalog"], text=True)
        cat = catalogue(source.splitlines(), args.m)
        if args.input is None:
            replay(folder, exe, args.m, args.jobs)
        results = summarize(args.m, cat, args.input or folder)
        for path, value in results.items():
            require((HERE / path).read_text("ascii") == value, ("replay mismatch", path))
    print("Verified two-star search and all terminal tests for m =", args.m)


if __name__ == "__main__":
    main()
