# The final four old-principal-rank-33 double-aligned shells

Research: Zhang, Yongxian.

Assume Seidel rank 38 modulo seven and the specific doubly aligned connected 39-site shells of the [true-rank-35 reduction](../2026-12-20-rank38-double-aligned-r33-true35/README.md). That reduction applies to all four and guarantees exactly one old harmonic ray lost and two true independent isotropic marks, including cases where the scalar certificates here do not hit every two-dimensional plane. We complete all remaining candidates in this six-shell stratum, together with already excluded [33_7](../2026-12-20-rank38-double-aligned-endpoint-33-7/README.md) and [23_12](../2026-12-20-rank38-double-aligned-r33-next/README.md). No exclusion of all rank-38 graphs is implied.

| Physical chart | Old regular determinant | Ray orbits | Star representatives | Ordered cap pairs |
|---|---:|---:|---:|---:|
| 23_2 | 3 | 21 | 13 | 268,292 |
| 23_5 | 3 | 13 | 8 | 152,204 |
| 38_13 | 5 | 11 | 7 | 209,495 |
| 40_19 | 6 | 15 | 11 | 346,880 |

All 976,871 cap pairs fail. These are physical chart completions local to a first root, not whole graphs. Exact per-ray signed prices and per-cap receipts are in the input files. The reusable geometric proof of the star model is in the [preceding five-dimensional endpoint](../2026-12-20-rank38-double-aligned-endpoint-33-7/README.md). Run the true-rank-35 checker there or at its linked sibling address to verify the preliminary independent pair-of-relations gate, before these per-ray exclusions.

## Reproduce

Run from this directory with Python 3.10+, Node and NumPy. The two local checkers are general and read the input named on their command line. Only the fresh cap enumeration requires NumPy and Node. The earlier *generator* and *star solver* are reused, not its example-specific check.py/receipt.py.

```sh
set -e -o pipefail
base=../2026-12-20-rank38-double-aligned-endpoint-33-7
true35=../2026-12-20-rank38-double-aligned-r33-true35
for k in 23_2 23_5 38_13 40_19; do
  src=input-$k.json
  python3 "$true35/check.py" "$true35/$src"
  python3 check.py "$src"
  python3 receipt.py "$src"
  rays=$(python3 -c 'import json,sys;print(*(row[0] for row in json.load(open(sys.argv[1]))["basis"]))' "$src")
  for i in $rays; do
    echo RAY "$i"
    python3 "$base/generate.py" "$src" "$i" | node --expose-gc "$base/star.js"
  done > "$k.live.txt"
  python3 receipt.py "$src" "$k.live.txt"
done
```
