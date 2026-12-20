"""Read the pinned public v1.0.1 archive. Never execute code from the ZIP."""
import argparse
import concurrent.futures
import hashlib
import io
import json
from pathlib import Path
import subprocess
import tempfile
import zipfile

if not __debug__:
    raise RuntimeError("Enable assertions.")
here = Path(__file__).resolve().parent


def read_catalogue(path):
    raw = path.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == (
        "a4a3a84a7b26af8edf1759d3aba4d999719c1a76a18974df8db05efbd1f89710")
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        hashes = z.read("SHA256SUMS").decode("utf-8-sig").splitlines()
        assert len(hashes) == 1079
        for line in hashes:
            h, n = line.split(maxsplit=1)
            assert hashlib.sha256(z.read(n.lstrip("*"))).hexdigest() == h
        folder = "chatty_review/Stand/Kernraum/Voll016/"
        lens = {r["id"]: r["n"] for r in json.loads(z.read(folder+"T.json"))}
        assert len(lens) == 86
        prefixes = {}
        expected = set()
        for f in range(5):
            for j, data in enumerate(z.read(folder+f"F{f}_in.txt").splitlines()):
                i, t, *m = map(int, data.split())
                assert i == j and len(m) == 16
                prefixes[f, i] = m
                for lo in range(0, max(1, lens[t]), 4096):
                    expected.add((f, i, t, lo, min(lens[t], lo+4096)))
        assert len(prefixes) == 338 and len(expected) == 52047
        survivors = []
        positive = 0
        for data in z.read("replay016/results.jsonl").splitlines():
            record = json.loads(data)
            task = record["task"]
            expected.remove(tuple(task))
            positive += bool(record["single"])
            assert record["stats"].get("single", 0) == len(record["single"])
            for row in record["single"]:
                assert task[3] <= row[0] < task[4]
                assert row[1:17] == prefixes[tuple(task[:2])]
                survivors.append(task+[row])
        assert not expected and positive == 299 and len(survivors) == 480
        given = z.read("chatty_review/Endtest/kerne480.jsonl")
        assert hashlib.sha256(given).hexdigest() == (
            "14cb3386ee71c09ab9a2d8945e219c5838244ec1296c6fa2f8d871598e4249df")
        records = [json.loads(line) for line in given.splitlines()]
        assert sorted(records) == sorted(survivors)
    print("All 52,047 recorded intervals accounted for. 299 positive, 480 occurrences.")
    return [r[-1][1:] for r in records]


def core(v, reverse):
    assert len(v) == 35
    a = [[0]*35 for _ in range(35)]

    def join(i, j, edge):
        assert i != j or not edge
        a[i][j] = a[j][i] = edge

    for i in range(8):
        assert 0 <= v[i] < 256 and 0 <= v[i+8] < 65536
        for j in range(8):
            join(8+i, j, v[i] >> j & 1)
        for j in range(16):
            join(16+i, j, v[i+8] >> j & 1)
    for i in range(19):
        assert 0 <= v[i+16] < 2048
        for j in range(11):
            e = v[i+16] >> j & 1
            if i >= 8:
                assert e == (v[24+j] >> (i-8) & 1)
            join(16+i, 24+j, e)
    for i, row in enumerate(a):
        assert sum(row[:8]) == (0 if i < 8 else 4 if i < 16 else 2 if i < 24 else 0)
        assert sum(row[8:16]) == (4 if i < 8 else 0 if i < 16 else 2 if i < 24 else 0)
    order = [7-i%8+8*(i//8) if i < 24 else 58-i for i in range(35)] if reverse else range(35)
    return [sum(a[i][j] << l for l,j in enumerate(order)) for i in order]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("zip", type=Path)
    p.add_argument("--reverse", action="store_true", help="Reverse labels within the four strata.")
    p.add_argument("--jobs", type=int, default=1, choices=range(1, 9))
    args = p.parse_args()
    rows = read_catalogue(args.zip)
    inputs = [" ".join(map(str, [i, *core(v, args.reverse)]))+"\n" for i,v in enumerate(rows)]
    with tempfile.TemporaryDirectory() as d:
        prog = Path(d)/"search"
        subprocess.run(["c++", "-O3", "-std=c++17", str(here/"search.cpp"), "-o", str(prog)],
                       check=True)

        def run(i):
            return subprocess.run([str(prog)], check=True, text=True, stdout=subprocess.PIPE,
                                  input="".join(inputs[i::args.jobs])).stdout.splitlines()

        with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as pool:
            log = [line for block in pool.map(run, range(args.jobs)) for line in block]
    answers = sorted(tuple(map(int,line.split())) for line in log)
    assert [i for i, *_ in answers] == list(range(480))
    assert all(len(row) == 4 for row in answers)
    receipt = "".join(" ".join(map(str,row))+"\n" for row in answers).encode()
    label = "reverse" if args.reverse else "normal"
    print(label, "counted search nodes", sum(r[2] for r in answers))
    print("Largest visited order", max(r[3] for r in answers))
    print("Initial negative pivots", [r[0] for r in answers if not r[2]])
    print("Per-record output SHA-256", hashlib.sha256(receipt).hexdigest())
    assert receipt == (here/(label+".txt")).read_bytes()
    print("All 480 excluded.")


if __name__ == "__main__":
    main()
