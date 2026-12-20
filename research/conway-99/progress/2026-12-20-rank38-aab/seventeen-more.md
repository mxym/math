# Seventeen further original rank-38 A+A+B chart exclusions by the ten-star and additional-word tests

Zhang, Yongxian. This continues the preceding 79 original chart exclusions in the same 300-chart atlas. The additional seventeen original labels are 19, 78, 85, 86, 184, 189, 190, 208, 209, 211, 224, 230, 239, 245, 262, 297, 299. These are chart labels, not isomorphism classes of 99-graphs; the result alone does not eliminate the A+A+B shell or mod-seven rank 38.

| Representative | Anchor | A-block swap | Original chart labels | Complete ten-stars | Maximum extra words by independent direct rank extension | Maximum after old-pair geometry |
|---:|---:|---:|---|---:|---:|---:|
| 19 | 1 | 0 | 19 | 1 | 5 | 1 |
| 78 | 1 | 0 | 78, 184 | 1 | 4 | 2 |
| 85 | 1 | 1 | 85, 190 | 2 | 4 | 0 |
| 86 | 9 | 1 | 86, 189 | 4 | 7 | 1 |
| 208 | 9 | 1 | 208, 262 | 2 | 5 | 1 |
| 209 | 9 | 0 | 209, 245 | 2 | 10 | 0 |
| 211 | 9 | 0 | 211, 224 | 3 | 4 | 0 |
| 230 | 1 | 1 | 230, 239 | 2 | 4 | 0 |
| 299 | 9 | 0 | 297, 299 | 3 | 6 | 1 |

Every listed independent 46-row old-wing-plus-star matrix has rank 38 and square determinant class on its regular part. For a new far vertex the 36 entries on the wing are fixed by its footprint, and the ten old-star adjacencies are tested exhaustively (retaining the necessary count of common neighbors with the anchor). The old-star rank thus forces its diagonal, and at least fifty other distinct far footprints are required. Every leaf has at most ten even before the additional old-pair geometry. Original charts in this increment and the previous 79 are disjoint. Auditable union total: 96/300.

Replay each representative with the same [chart generator and full native enumerator](extension.md), no node limit: `node make-star.js Z ANCHOR SWAP | ./enumerate-star -1 -1 0 | node extend.js Z ANCHOR SWAP`. The first integer list on each LEAF is the ten word indices; the second list gives mutual mate indices (−1 is an isolated point). The final six values are rank, basis determinant residue, number of feasible extra words before and after the extra geometric constraints, number of feasible full adjacency patterns after that stronger check, and number of uncovered old-incidence requirements. The rows are in traversal order; LEAF collation may differ.

```
LEAF 78 1 0 492,473,605,759,650,520,830,834,917,1003 5,6,-1,7,9,0,1,3,-1,4 38 2 4 2 2 512
RECEIPT 78 1 0 1 0 2 4 512
LEAF 208 9 1 3193,3183,2456,908,1438,2724,300,1936,2106,3031 7,8,-1,9,-1,6,5,0,1,3 38 1 3 0 0 524
LEAF 208 9 1 3200,3183,2404,923,341,1444,1892,2130,2761,2970 1,0,-1,9,7,-1,8,4,6,3 38 1 5 1 1 517
RECEIPT 208 9 1 2 0 1 5 517
LEAF 299 9 0 3143,3176,1404,2439,2132,289,898,1900,2680,2989 7,4,-1,-1,1,6,5,0,9,8 38 4 5 1 1 520
LEAF 299 9 0 3154,3185,1428,2991,2390,317,929,1878,2067,2729 9,7,-1,5,-1,3,8,1,6,0 38 1 6 0 0 522
LEAF 299 9 0 3162,3192,1409,2408,2127,297,882,1931,2676,2950 5,6,-1,-1,8,0,1,9,4,7 38 2 5 1 1 515
RECEIPT 299 9 0 3 0 1 6 515
LEAF 230 1 1 491,475,592,932,772,1003,515,634,733,878 7,9,-1,-1,5,4,8,0,6,1 38 1 4 0 0 525
LEAF 230 1 1 494,478,912,502,789,672,628,741,872,963 3,9,-1,0,5,4,-1,8,7,1 38 4 3 0 0 525
RECEIPT 230 1 1 2 0 0 4 525
LEAF 19 1 0 492,501,901,736,635,605,807,525,837,1004 3,9,-1,0,8,-1,7,6,4,1 38 2 5 1 1 518
RECEIPT 19 1 0 1 0 1 5 518
LEAF 86 9 1 3114,3094,886,2391,1390,310,1818,2078,2639,2928 1,0,5,-1,-1,2,9,8,7,6 38 2 5 0 0 520
LEAF 86 9 1 3119,3086,2374,1388,2669,2083,290,871,1817,2943 6,4,-1,-1,1,7,0,5,9,8 38 1 7 0 0 526
LEAF 86 9 1 3126,3097,2394,2036,1411,876,279,1868,2635,2889 8,7,-1,6,-1,9,3,1,0,5 38 4 4 0 0 523
LEAF 86 9 1 3127,3097,2368,2880,1394,286,884,1847,2088,2636 9,6,-1,5,-1,3,1,8,7,0 38 2 4 1 1 513
RECEIPT 86 9 1 4 0 1 7 513
LEAF 209 9 0 3126,3161,1388,923,2373,303,1864,2054,2649,2977 5,9,-1,7,-1,0,8,3,6,1 38 2 1 0 0 523
LEAF 209 9 0 3137,3154,1403,2374,2042,1840,318,882,2708,2955 6,9,-1,-1,8,7,0,5,4,1 38 4 10 0 0 525
RECEIPT 209 9 0 2 0 0 10 523
LEAF 85 1 1 479,464,909,847,766,950,541,591,671,733 4,6,-1,8,0,9,1,-1,3,5 38 2 4 0 0 524
LEAF 85 1 1 480,449,653,559,789,723,518,879,916,957 7,2,1,-1,5,4,9,0,-1,6 38 2 2 0 0 522
RECEIPT 85 1 1 2 0 0 4 522
LEAF 211 9 0 3130,3112,2336,1416,2666,289,870,1874,2023,2967 9,4,-1,-1,1,6,5,8,7,0 38 4 2 0 0 523
LEAF 211 9 0 3139,3110,2670,873,2364,1410,268,1845,2031,2965 2,7,0,8,-1,-1,9,1,3,6 38 4 4 0 0 519
LEAF 211 9 0 3143,3110,2062,2386,2703,284,839,1375,1827,2976 8,5,4,-1,2,1,9,-1,0,6 38 1 4 0 0 522
RECEIPT 211 9 0 3 0 0 4 519
```
