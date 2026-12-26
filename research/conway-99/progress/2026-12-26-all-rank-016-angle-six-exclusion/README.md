# No two genuine 016 lines have ordinary absolute inner product six

Zhang, Yongxian

**All ranks, every marker palette.** In a hypothetical strongly regular graph with parameters (99,14,1,2), there is no pair of distinct genuine neutral norm-16 lines at ordinary absolute inner product six. The excluded quantity b6 counts unordered pairs of *unoriented* actual lines. This does not exclude the full rank-38 fourth entry, the whole of rank 38, or the graph itself.

**Immediate rank-38 consequence.** The published [unconditional no-121 lower bound](https://github.com/mxym/math/commit/fbd7145c04416e2d87fa5045237f7311c79ecddc) required at least 2,355 such pairs if actual 018, actual 026 and actual 121 were all absent. Consequently the **entire** no-121 portion of the no-018/no-026 branch is impossible, without restrictions on other markers. In the remainder the [physical 121 tradeoff](https://github.com/mxym/math/commit/f6d8bb23a965346bb92ca6acc895e3f73d32edcf) now gives at least 618 naturally oriented true 121 fields (even population). Independently, the [rank-free triple-fan inequality](https://github.com/mxym/math/commit/af7ac969e8c13f046eed682e4e1757759b592b76) gives at most 433 unoriented actual 016s at every rank. None of these consequences feeds back into the proof of b6=0.

## Why these 18 glue types exhaust all sources

Orient the two actual signed 016s f,g so f·g=6. By the [true seven-edge kernel theorem](https://github.com/mxym/math/commit/4e26d49ec36f0f1ca6aeb43f6be9c656cfc643b8), their entire intersection J consists of three positive and three negative agreeing sites, inducing K3,3 minus two independent edges. Their difference is signed-unit 020 and its two ten-site shores are independent by the [edged-020 exclusion](https://github.com/mxym/math/commit/25bf1b1b847a020cd4c118370303aae4e2843623). Each original [true 016 deck](https://github.com/mxym/math/commit/98c7b12cbd6fcc1d19203ae4d039cb0414534701) is the same 8-by-8 bipartite C8 incidence matrix with rows 53,77,83,106,154,166,169,212. Every exterior site of such a deck sees equally many sites of each sign, and its height is 0,1 or 2.

Choose all three-by-three kernels in this literal deck, rejecting an outside deck vertex with more than two neighbours of the same sign in the shared part. Of the 64 marked sets so obtained, there are eight representatives under the eight sign-preserving deck automorphisms, which are found by testing all 8! column permutations. Choose two representatives, allowing source exchange, then try **all** sign-preserving bijections of their three plus and three minus sites that preserve the full common adjacency. Quotienting by the two *explicit stabilizers*, and rejecting a common pair whose already fixed union of common neighbours exceeds 2 minus adjacency, gives 18 glued shapes. No symmetry of the hypothetical 99-vertex graph is assumed.

In each shape name J as 0..5, the first deck's private sites as 6..15, and the second deck's as 16..25. At a private site all neighbours in the home deck are fixed. Enumerate every subset of the other deck of equal height at most two, with the correct intersection with J. A positive private site of f cannot join a negative private site of g (and likewise with signs reversed), since they have the same sign in f−g and both its shores are independent. The other private height thus equals the number of its opposite-sign neighbours in J. On either deck their total is 4·6−2·7=10, by the internal degree four and the seven common edges. Impose reciprocity, the one/two codegree bounds, and no edge between two known height-two sites of a deck. Arc consistency only discards choices with no possible partner; every remaining option is branched upon. This gives 35,080 labelled full 26-site mother boards.

For each shape we actually generate its explicit symmetries from the deck automorphisms and a simultaneous sign reversal, optionally exchanging decks. Only full vertex permutations that agree on all six glued vertices are accepted. Map the **entire** 26-row adjacency array under each such permutation and retain its lexicographic minimum, ties retained only as the same board. This leaves 13,640 orbits in the 18 separately checked shapes. Treating two shapes as distinct even if further isomorphic cannot remove a real completion.

## Searching extensions without heuristic rejection

For each actual 016 deck the eight high (height two) sites match the eight deficient positive pairs to the eight deficient negative pairs. As in the [previous complete angular-five verification](https://github.com/mxym/math/commit/c02386c65cdcf0f55eaad5355dbf1e7095578513), all 8! matchings are considered; each deck has 1,820 passing its internal tests. The 64 height-one vertices have their exact opposite-pair demands; the 11 blind sites have height zero. The private sites of the partner deck must fit the inventory simultaneously in at least one matching. Every possible outside adjacency word on the 26 sites is then generated by joining the two matching-compatible deck words on precisely the six shared bits, respecting the true height-two independence and the degree/codegree residuals. Dropping some unneeded correlations between the two matchings is a relaxation, never a rejection.

At any named set of order k there remain 99−k vertices. Impose all remaining old-vertex degrees to 14, old-pair common neighbors to 2 minus adjacency, the two exact deck height populations, and the local difference between numbers of blind and high neighbors, 3h−2 at an exterior site of height h (−2 on the deck). An outside word of weight at least three can occur at most once, of weight two at most twice, and of weight one at most 14 times; interval propagation and co-usage restrictions impose only necessary bounds. If a word is compulsory, name one copy. Otherwise choose a positive residual demand and branch over *all* possible suppliers. Excluding previous suppliers in later branches is exhaustive: any completion has a first supplier. Every other potential word is lifted in both ways relative to the newly named vertex unless a codegree, degree, height or PSD bound forbids it.

The necessary PSD matrix is 3I−A+J/9: on the three eigenspaces its eigenvalues are 0,0,7. The integer Schur update and the two-word minor test are inherited from the documented angular-five proof, now starting at 26 named vertices rather than 27. Every accelerated quotient is checked by exact signed multiplication in 128-bit arithmetic. A null pivot does not create a forbidden division or a fictitious negative pivot. There is no numerical LP or hypothesis on the rank over F7. Any node limit, storage limit, order cutoff, arithmetic exception or unclosed branch makes the run fail, never a proof. All 90 independent disjoint enumeration shards here finished with zero unresolved boards. The 7,386 mother orbits reaching the extension stage closed after 2,566,612 named extension nodes (largest order 45). The other orbits had already failed earlier necessary tests.

## Complete replay

Use Python 3.10+ and a C++17 compiler supporting 128-bit integers. Default no node cap. The following compiles the local source, recomputes every shape, and keeps individual outputs in a directory:

    python3 -IBu verify.py --jobs 5 --shards 5 --dir replay

A scoped smoke test uses, for example, `--shapes 9 10`, and reports explicitly that it is **not** a full proof. `--enum-only` also is not a proof. The full rerun consisted of the following results, recomputed independently from the published seven-edge theorem and angular-five engine: it does not splice in an interrupted earlier run of another verifier. Shard indexing is the lexicographic-representative DFS serial number modulo the shard count; every serial from zero to the true orbit count minus one is accounted for. See `replay.tsv` for the counters for **every** shard. With five workers the measured interval from the last input-file creation to the last shard log was 454 seconds on this cloud run (compiler setup excluded; not a resource guarantee).

| Shape | Labelled mothers | Orbits | Extending | Extension nodes | Max named order |
|---:|---:|---:|---:|---:|---:|
| 1 | 0 | 0 | 0 | 0 | 0 |
| 2 | 0 | 0 | 0 | 0 | 0 |
| 3 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 | 0 |
| 5 | 0 | 0 | 0 | 0 | 0 |
| 6 | 0 | 0 | 0 | 0 | 0 |
| 7 | 1,296 | 1,296 | 413 | 117,385 | 43 |
| 8 | 1,296 | 1,296 | 284 | 73,314 | 43 |
| 9 | 100 | 55 | 18 | 744 | 38 |
| 10 | 100 | 55 | 24 | 2,012 | 42 |
| 11 | 224 | 120 | 94 | 44,336 | 44 |
| 12 | 224 | 120 | 103 | 55,613 | 43 |
| 13 | 224 | 224 | 217 | 153,749 | 43 |
| 14 | 224 | 224 | 217 | 160,416 | 43 |
| 15 | 14,400 | 3,829 | 2,605 | 813,183 | 45 |
| 16 | 14,400 | 3,829 | 2,714 | 1,014,355 | 44 |
| 17 | 1,296 | 1,296 | 284 | 40,384 | 43 |
| 18 | 1,296 | 1,296 | 413 | 91,121 | 43 |
| **Total** | **35,080** | **13,640** | **7,386** | **2,566,612** | **45** |

The two hardest shapes independently reproduce the previous 14,400 labelled boards, 3,829 orbits and largest orders 45 and 44. The new proof uses its own deterministic ordering, so its node totals need not equal another implementation’s. The table is a reproducibility aid, not an input to the search.

## Independent full cold replay

A second cloud-side cold run recompiled the same frozen source and covered all 18 shapes in two disjoint shape sets (`--shapes 16 15 8 9` and `--shapes 1 2 3 4 5 6 7 10 11 12 13 14 17 18`, both with `--shards 5`). Both runs exited zero; their union contains precisely the 90 distinct (shape, shard) pairs. The complete counters of all 90 replays match `replay.tsv` exactly, including 2,566,612 extension nodes, maximum named order 45, and zero unresolved or surviving boards. The earlier interrupted run is not used.
