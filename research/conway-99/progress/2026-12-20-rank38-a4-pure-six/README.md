# The purely 24-supported single loss on the A4 wing: six of seven profiles are empty
Zhang, Yongxian · 2026-12-20. Under the rank-38 hypotheses of the [four-plus-one reduction](../2026-12-20-rank38-24-12-d4-d1/README.md), any *purely 24-supported* single loss on A4 necessarily has scalar ray 2164, profile index 0 in the common A6/24+12 orientation. The other six normalized ray/profile records fail before introducing any individual 12-component labels. This is not an exclusion of the remaining pure relation, of a mixed relation, or of rank 38. A pure 12-supported relation is already impossible by the 12-site full-column-rank lemma.

## What is actually tested
The earlier 24-site profile generator (mmeta.py and coh24dump.cpp at 1f1597f4) gives exactly seven (ray,profile) records for a pure lost direction on A4: (1820,0), (938,1), (987,0), (1330,0), (2164,0), (1828,0), (2129,0). Each far vertex chooses four of the 24 big sites. Distinct far vertices never have the same four-word, and cannot share three big sites. For distinct big sites a,b let
Q[a,b] = 2 - W[a,b] - (W²)[a,b] - [same root colour].
Every true selection of 60 distinct four-words uses every pair exactly Q[a,b] times, every four-residue type exactly the supplied total, and the ten words at each site have one of the supplied profiles. These are necessary conditions. Discarding small-component restrictions on the 60 words enlarges the set searched here.

For a chosen word y, its eight far neighbours collectively meet site a precisely
2 - [a in y] - |N_W(a) intersect y|
times, by counting common neighbours of a and y. For adjacent far y,z their big words can share at most one site; no zero coordinate of the above demand may be used. For two far neighbours of y, their big words can likewise share at most one site because both already have the common neighbour y. If the local eight-neighbour subtest uses its 3,500-node budget, the word is conservatively retained. Whole-star support and bounds only discard choices impossible for integer multiplicities. GF(2) row operations reduce parity consequences of the pair, type and local profile equations, fixing an entry only when its expression has no free symbol; a contradictory row is a valid rejection. The full recursive search either splits on a binary variable, or on the first chosen member of an unfilled required group in fixed order. It reports whether it reached its outer node cap independently of any found model. All six reported searches completed without reaching the outer cap and never reached a complete 60-word frontier. No LP solver or search log alone is required to check the result.

| Coefficient ID | profile index | search nodes | completed 60-word selections |
|---:|---:|---:|---:|
| 1820 | 0 | 9 | 0 |
| 938 | 1 | 1303 | 0 |
| 987 | 0 | 7140 | 0 |
| 1330 | 0 | 10929 | 0 |
| 1828 | 0 | 8486 | 0 |
| 2129 | 0 | 83871 | 0 |

## Replay
In a copy of the [A6 source folder](../2026-12-20-rank38-24-12-a6-d1/), put the three files of this overlay. With Python 3, NumPy and SymPy as in that original package, and a C++17 compiler:
```sh
c++ -O3 -std=c++17 coh24dump.cpp -o coh24dump
python3 mmeta.py 4
python3 generate.py
c++ -O3 -std=c++17 purecheck.cpp -o purecheck
python3 replay.py
```
The helper needs no independently supplied arrays; it derives the physical adjacency and profiles from that atlas. Assertions must be enabled. In particular, the executable used by this overlay accepts **any** complete four-word selection it reaches. No hidden small-wing gate can make the result stronger. A real completion producing a forbidden row or a missed normalized profile would falsify the argument. The node limit left the 2164 test undecided; do not infer emptiness from a timeout.

**Follow-up on 2164:** An exact [signed-shore test](../2026-12-20-rank38-a4-pure2164-signed/README.md) eliminates the three-internal-edge case. Cases with zero, one or two edges remain, as does the mixed loss branch.
