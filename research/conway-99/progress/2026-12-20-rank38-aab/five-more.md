# Five additional A+A+B star orbits and independent extension receipts

Zhang, Yongxian. Continuation of the ten-star/eleventh-word rank-38 test. This packet excludes ten further original charts: 12, 13, 99, 168, 232, 244, 266, 268, 270, 271. The previous 69 were counted by union; these ten original labels are disjoint from those. The updated rigorously recorded union count is 79/300 original charts; this is not a global rank exclusion or a count of distinct hypothetical graphs.

See the [preceding geometric derivation and program instructions](extension.md) for generating original chart z with anchor w and optional A swap. To reproduce compile `c++ -O3 -std=c++17 enumerate-star.cpp -o enumerate-star`, then run `node make-star.js z w swap | ./enumerate-star -1 -1 0 | node extend.js z w swap`. Do not supply a node cutoff. Each LEAF below independently takes the 36 old wing rows plus the ten selected far rows (one row per far neighbor of a single wing point), finds an actual rank-38 nondegenerate principal block, and searches all remaining word/adjacency choices. The direct raw bound and cap-filtered bound refer to *additional* far footprints, excluding all ten already selected. Fifty distinct ones are required. The direct rank-38 test alone suffices to reject all these ten additional charts; not a single leaf has more than ten possible additional footprints.

| Representative z | Anchor on first A | Swap A roles | Orbit of original z | Number of isolated+matched 10-stars | Largest raw extension count | Largest filtered extension count |
|---:|---:|---:|---|---:|---:|---:|
| 12 | 1 | 0 | 12, 13 | 2 | 6 | 1 |
| 99 | 9 | 0 | 99, 168 | 3 | 6 | 1 |
| 232 | 1 | 1 | 232, 244 | 2 | 6 | 0 |
| 266 | 1 | 1 | 266, 268 | 4 | 5 | 1 |
| 270 | 1 | 0 | 270, 271 | 2 | 10 | 1 |

Full receipts follow; the two lists on LEAF are footprint IDs and mate indices (−1=isolated). Last six fields are (near-plus-star rank, determinant mod 7, raw feasible next footprints, filtered feasible next footprints, filtered adjacency patterns, uncovered old incidence requirements).
```
LEAF 12 1 0 490,482,949,527,902,635,607,758,798,873 5,8,3,2,-1,0,-1,9,1,7 38 1 4 0 0 526
LEAF 12 1 0 498,468,882,789,863,675,528,629,735,947 6,4,-1,9,1,8,0,-1,5,3 38 2 6 1 1 517
RECEIPT 12 1 0 2 0 1 6 517
LEAF 99 9 0 3112,3085,2391,883,2669,329,1398,1849,2072,2907 9,5,-1,7,8,1,-1,3,4,0 38 2 3 0 0 521
LEAF 99 9 0 3117,3087,2388,1433,292,868,1885,2081,2654,2894 4,5,-1,-1,0,1,8,9,6,7 38 1 3 1 1 518
LEAF 99 9 0 3121,3084,2384,2903,2665,303,862,1398,1861,2087 9,8,-1,4,3,6,5,-1,1,0 38 4 6 0 0 522
RECEIPT 99 9 0 3 0 1 6 518
LEAF 232 1 1 470,453,931,563,982,776,540,685,693,861 5,9,-1,-1,8,0,7,6,4,1 38 4 6 0 0 522
LEAF 232 1 1 472,454,950,653,574,697,525,787,875,963 8,7,-1,5,-1,3,9,1,0,6 38 1 3 0 0 520
RECEIPT 232 1 1 2 0 0 6 520
LEAF 266 1 1 485,477,617,938,830,793,519,672,707,990 7,5,-1,-1,6,1,4,0,9,8 38 1 5 1 1 517
LEAF 266 1 1 491,480,627,559,861,659,699,778,884,996 7,6,-1,5,9,3,1,0,-1,4 38 4 4 1 1 516
LEAF 266 1 1 492,480,606,896,532,812,676,718,829,977 9,8,-1,-1,7,6,5,4,1,0 38 4 5 0 0 526
LEAF 266 1 1 506,474,604,903,819,659,521,690,862,986 4,9,-1,-1,0,7,8,5,6,1 38 1 1 0 0 523
RECEIPT 266 1 1 4 0 1 5 516
LEAF 270 1 0 449,474,896,579,777,545,672,743,842,987 9,6,-1,-1,7,8,1,4,5,0 38 2 4 0 0 523
LEAF 270 1 0 457,495,575,910,698,537,625,825,869,985 4,5,-1,-1,0,1,7,6,9,8 38 4 10 1 1 518
RECEIPT 270 1 0 2 0 1 10 518
```
