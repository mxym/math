# Rank at most forty: the (1,1,4) three-component template

Zhang, Yongxian.

For the same physical 35-site template classification and obligatory far common-neighbor test as the separate [(3,1,2) capsule](../2026-12-22-rank40-337-template312/README.md), the (1,1,4) case has **1,331,648** labeled near configurations in **20,810** orbits under the 64 colored automorphisms including possible simultaneous root exchange. Root-preserving p-deck orbit reduction leaves 41,614 before full quotient. Among all canonical representatives the 45-principal Seidel 7-ranks are 38 in one case, 39 in 34 cases, and 40 in 20,775 cases. At least one mandatory same-root near pair has zero admissible far witnesses in every case. Thus this entire negative template is excluded at ranks ≤40. No (3,1,1) claim is necessary for this result; no 121/135/234 absence is used.

The certified (3,1,2) capsule source already includes the explicit `GR["114"]` data, full rank-restricted near generator, automorphism saturation, and integral far obstruction. The short driver below imports that file, fixes the expected canonical representative digest, checks all 20,810 actual ranks and empty-stock results, and prints the full histogram. Unlike the 312 literal check, the 114 rerun computes all near representatives from scratch with no supplied seed list. The independent original search used a different far row generator (Python set/DFS rather than vectorized bit-mask pools) and six-dimensional exact Schur reduction; its final log was:
```
LEFT 114 0 []
DONE 114 {(40, True): 20775, (39, True): 34, (38, True): 1}
```
The core proof of rank≤40 near matching and exact 44-minor far exclusion is unchanged from the (3,1,2) capsule. The roots have four independent near zeros per side; near decks are mutually anticomplete here since pᵀz_q = qᵀz_p = 8. The rank≥43 real pivot is proved within each call, not assumed from a sample.

Run with Python 3.10+ and NumPy:
```sh
OPENBLAS_NUM_THREADS=1 python verify-114.py ../2026-12-22-rank40-337-template312/capsule-verify.py
```


A standalone literal route is available as well: concatenate `literal.part1` through `literal.part5`, in order, producing 126,020 ASCII bytes (base85 of Python lzma compression). For example: `cat literal.part1 literal.part2 literal.part3 literal.part4 literal.part5 | tr -d '\r\n' > reps114.b85`. Decode size 832,400 bytes; the SHA-256 of those uncompressed canonical bytes is `8edce1ca386987e9ccf5e71df09a2bdc512d6c3b1a14392872830826df666f6f`. Format is identical to the 312 canonical payload: each representative is 40 bytes, four little-endian 5-byte masks on each of two decks. Verify with `OPENBLAS_NUM_THREADS=1 python verify-114.py ../2026-12-22-rank40-337-template312/capsule-verify.py --literal reps114.b85`. Both modes also verify canonical sorted JSON SHA-256 `b0a20650d8c8d977828e52471c2364918e701ea8cb4c555a7f239a5ef7945062`.


**Independent verification.** The full generation was replayed independently from the earlier capsule and gave all 41,614 p-deck-reduced, 1,331,648 labeled, and 20,810 canonical cases, with the published binary and JSON hashes. The literal-only replay of the identical canonical bytes independently verified that every seed lacks its mandatory far witness; it ended with `114 exhaustive PASS [(38, 1), (39, 34), (40, 20775)]` in about 297 seconds wall time. This leaves only template (3,1,1) open among the three in the stated rank-at-most-forty scope.
