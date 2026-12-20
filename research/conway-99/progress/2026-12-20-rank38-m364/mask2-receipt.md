# Conditional rank-38 exclusion: M #364, endpoint mask 2

**Result.** The specified doubly aligned triangle-wing permutation (mask 2) cannot occur at rank 38 modulo 7. This excludes one of the 32 endpoint orbits of the indicated coarse table (64 of 2048 fixed-axis labelled transfers). It does not exclude the rest of the table, a root without this transfer, or an arbitrary graph of rank 38. No symmetry of the 99-graph is assumed.

Use the [companion theory](README.md), mask2-data.py and mask2-star.cpp, and the command:
```sh
g++ -O3 -std=c++17 mask2-star.cpp -o star
OPENBLAS_NUM_THREADS=1 python mask2-data.py | ./star 26358 27403 2 5 -1 -1 0 > result.txt
```

The Python program uses NumPy for bounded integer matrix products and standard-library exact rational inversion. The native program uses GCC or Clang's 128-bit integers for the three-row determinants; no floating-point sign oracle or SAT solver is used. Reconstructed Gram numerators/divisors coincide exactly with the all-W grounded-Laplacian version. Result.txt has 1045 lines. Each starts with X, word ID, norm mod 7, d, 8-d (or zero placeholder on PSD_NO), modes, isolated-neighbor recursion nodes, paired-neighbor recursion nodes, status; timings are decorative. IDs are exactly 26358..27402, one per row; none was cut off, and none yields an 8-star capable of satisfying the extension gate.

| d | Required root words | Rejected by negative real squared norm | Main recursion calls | Pair recursion calls | Passed |
|---:|---:|---:|---:|---:|---:|
| 6 | 368 | 20 | 4548431 | 0 | 0 |
| 4 | 500 | 75 | 5088450 | 0 | 0 |
| 2 | 168 | 49 | 1248678 | 2532030 | 0 |
| 0 | 9 | 5 | 4 | 37514 | 0 |

The compulsory pair P2,P5 has one old common neighbor (the root triangle vertex in their common physical class), no other common neighbor among the 39 old sites, and is nonadjacent, so precisely one of these 1045 far footprints must occur in an actual graph. None can.

A deterministic output check (ignores wall-clock times):
```python
from collections import Counter
rows=[line.split(' | ')[0].split() for line in open('result.txt')]
assert [int(r[1]) for r in rows]==list(range(26358,27403))
assert all(r[0]=='X' and r[8] in ('PSD_NO','NO') for r in rows)
assert Counter((int(r[3]),r[8]) for r in rows)=={(0,'PSD_NO'):5, (0,'NO'):4, (2,'PSD_NO'):49, (2,'NO'):119, (4,'PSD_NO'):75, (4,'NO'):425, (6,'PSD_NO'):20, (6,'NO'):348}
```
