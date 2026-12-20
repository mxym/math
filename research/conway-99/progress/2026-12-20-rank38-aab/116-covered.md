# Rank-38 A+A+B chart receipts, previously 107 through 116

Zhang, Yongxian. This is a continuation on the same special triangle-shell atlas, not a claim for the 300-chart wing or rank 38 as a whole. The nine new original direction charts are 84,191,231,238,233,243,281,288,289. The cumulative original atlas coverage is 116/300. Counts below are search leaves, not counts of graphs.

The real Schur filter described in the prior 107-chart note is augmented by exact pair and three-site minors before its short integer certificate gate; its source is `aab-real-gated-star.cpp`. For the full three roots (281,1,0), (231,9,0), (84,9,0), the solver exhausted the entire ten-neighbor domain with zero complete stars. Each represents respectively {281}, {231,238}, {84,191}. Reproduction: compile with C++17 and `-O3`, then pipe the existing `node aab-real-make-star.js representative site swap` into the executable with no additional flags and no node cutoff. The extra determinant tests use normalized integer coefficients and their code path conservatively permits an option unless the precise indicated adjacency choice is excluded. The preceding rational 34-row grounded Gram and finite-field checks are unchanged.

```
RESULT -1 -1 72 72 8563976 0 0 1 28 732 29881 826105 6939850 760785 6593 1 0 0
RECEIPT 281 1 0 0 0 0 0 1000
RESULT -1 -1 78 60 6811553 0 0 1 24 793 28195 729174 5523857 524953 4554 2 0 0
RECEIPT 231 9 0 0 0 0 0 1000
RESULT -1 -1 58 65 10064365 0 0 1 28 926 35076 933873 8090763 992845 10849 4 0 0
RECEIPT 84 9 0 0 0 0 0 1000
```

Separately the unmodified finite ten-star search on (233,9,1) and (288,1,1) returned five and two leaves. Their two original chart orbits are {233,243} and {288,289}. A second, direct 46-site F7 elimination and extension test rebuilt all seven actual adjacency matrices; maximum distinct additional far words were 7 and 10 respectively, before any optional geometric selection. Fifty are required. Reproduce with the `make-star.js → enumerate-star → extend.js` pipeline and the following exact chart arguments; relabeling only concerns the two old isomorphic A components and the original chart orbits.
```
RESULT -1 -1 61 68 7409112 5 0 1 21 426 16686 504484 5837417 1028287 21760 20 5 5
SUMMARY 233 9 1 5 0 11 518 {"11,520":1,"10,525":1,"10,523":1,"11,518":1,"10,524":1}
RESULT -1 -1 72 59 7336707 2 0 1 22 411 15530 475604 5720983 1101732 22394 26 2 2
SUMMARY 288 1 1 2 0 13 506 {"13,506":1,"11,516":1}
233: (rank,det,upper) by leaf: (38,2,4),(38,2,3),(38,4,5),(38,4,7),(38,4,3)
288: (rank,det,upper) by leaf: (38,4,10),(38,1,5)
```
