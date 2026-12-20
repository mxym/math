# A+A+B: two more current orbits cannot supply the required 50 far sites

Zhang, Yongxian · 2026-12-20

This supplements the 65-chart A+A+B check; it closes charts 121,156,226,237 of the same 300 labels. The two independent groups therefore certify 69 distinct labels, not the entire wing or rank-38 case. No far graph is being asserted.

A ten-star of w is enumerated as before, but the program now emits **every** local solution instead of ending at the first. For 121 use w=1 in the first A. For 226 exchange the two named A components first and use w=1 in the resulting first A. The centered mod-seven currents and footprint ordering are unchanged; a footprint ID is local to its declared chart/copy order. The previous chart-orbit checker gives {121,156} and {226,237}.

For any one certified full star, precisely 50 far vertices are still required. None can have w in its old footprint. If z is another proposed word, w and z are nonadjacent, so the number of its neighbors among the ten star sites is exactly 2−|contacts(z)∩N_W(w)|. There are at most 45 patterns of a given required size. Each footprint occurs at most once, since duplicate footprints would give six common neighbors to two distinct vertices.

**First, a direct check that does not reuse the four-current nullspace algorithm.** Build the entire 46-by-46 principal marking matrix on the 36 wing sites and the ten chosen far sites, using diagonal 0, off-diagonal 4 minus adjacency. Every one of these fifteen local solutions has principal rank 38 of square determinant class. Split off a 38-row nonsingular principal basis I and let J denote the other eight rows. An eleventh mark's pairing p is determined by its old footprint and its 0/1 pattern to the ten; we require
```
p_J = G_JI G_II^{-1} p_I ,
p_I^t G_II^{-1} p_I = 0 .
```
These are only necessary conditions. Computing the first equation by subtracting the at-most-two column changes is exactly the same test as substituting each of the patterns. Count distinct eligible footprints, not options. All 13 stars in chart 121 leave **at most 9** such words; both in 226 leave **at most 5**. Either bound already contradicts 50. No free 7-dimensional or quadratic-extension assumption is involved in this replay.

**A second direct count with additional valid common-neighbor constraints.** Against each selected star mark i, already known shared wing sites and the known member of the local matching adjacent to i count towards 2−[i~z]. Against a wing site, old common neighbors and selected star neighbors count toward the same allowance. Exclude any joint usage of a one-capacity pair row. The earlier nonsquare-line restriction is applied on the 11 marks as an independent local Gram check. This leaves **0** possible new words for eleven of chart 121’s stars, **1** for two; chart 226’s two stars both have **0**. These are exact numbers passing the listed tests, not counts of realizable neighbors. In particular it would be wrong to say the global test needs no eleventh word ever to pass.

```
chart, root, swap, first/second cap choices, exhaustive nodes, local stars, required outside words, maximum passing direct 46-Gram / stronger test:
121,1,0,76/59,10728884,13,50,9/1
226,1,1,71/52,4680722,2,50,5/0
```

`stars-receipt.txt` lists all 15 exact stars: chart, root, copy swap, ten word IDs, their 0-based mate indices in that order (−1 means isolated), full-core rank, determinant, candidate count after direct full-Gram, count after joint geometry, count of accepted patterns after geometry, and number of underfilled original marginal rows. The final two sets of counts do not assume all the prospective words coexist.

```sh
c++ -O3 -std=c++17 enumerate-star.cpp -o enum
node make-star.js 226 1 1 | ./enum -1 -1 0 | node extend.js 226 1 1
node make-star.js 121 1 0 | ./enum -1 -1 0 | node extend.js 121 1 0
```
Use the 65-chart package for the standalone `make-star.js`. No solver or third-party package is needed. As an independent existence check on a stored line alone, format its ten comma-separated ID and mate columns as `WIT id:mate ...` in the given order and pipe it to `node extend.js chart root swap`. The complete two runs, not just this last check, establish that every local star is covered.
