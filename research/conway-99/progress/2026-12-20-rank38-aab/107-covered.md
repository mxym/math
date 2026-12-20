# Eleven more A+A+B direction charts: direct 46-row extensions and the real Schur gate

Zhang, Yongxian. This is a continuation of the covered union of 96 original direction-chart labels in the 300-chart normalized atlas for the special 12+12+12 A+A+B triangle wing. The following eleven original labels are new to that union: 72,75,81,123,129,132,160,181,264,267,276. Total covered by the compiled receipts: **107/300**, not all A+A+B and certainly not all rank 38. No graph count is asserted.

**Direct extension (seven original labels).** For (representative,anchor w,A-block swap) = (72,9,1), (81,1,0), (123,1,1), (267,1,0), the represented original orbits are respectively {72,132}, {81,181}, {123,160}, {267}. The usual full ten-star search returned 4,1,5,3 complete leaves. Each leaf's 46-site matrix was independently checked over F7, and the largest count of additional compatible far words before the optional geometric refinement in each chart was 6,6,7,5. Fifty are required. Replay with the previous `make-star.js → enumerate-star → extend.js` pipeline for these arguments. The full receipts are below.

**Real Schur assisted finite extension (four further singleton chart labels).** The triples (264,1,0), (129,5,0), (75,5,0), (276,1,0) all yield zero complete ten-stars even before any eleventh-word test. These use the original finite constraints, and in addition positivity of the real projector M=3I−A+J/9 on the actual selected subset. For 36 old wing vertices, J0=9M_W has a rank-34 positive regular principal block. T/128520 is its exact inverse on the pivots, padded by zero rows and columns. For a footprint x put p=1−9C_x. After elimination, the real Gram of selected new words is positive semidefinite only if the following integer matrix is:

    R_xy=128520*(28·[x=y]+(1−[x=y])*(1−9e_xy))−p_xᵀ T p_y.

The real integrality test is only a further necessary condition in a chart already derived from rank 38. It is not an unrestricted graph-rank exclusion. Pairwise tests use squared integer minors. For a larger selected Gram a floating LDL approximation is allowed to *propose* a concrete integer vector (last coordinate 1024). A branch is rejected on this test only if its full integer quadratic evaluation on R, including all chosen mate edges, is strictly negative. Coordinates proposed are capped by 1024×10^7 or the test is skipped; at dimension at most ten, 128-bit signed arithmetic suffices by many orders of magnitude for these input cells. No bare numerical PSD verdict or elapsed timeout certifies impossibility. No node cap was used. As a control the previously checked representative 121 returned 13 complete raw finite leaves without the real gate; it returns zero with the real gate. Independently found short exact negative vectors for its leaves confirm that repeated test is not an additional original chart.

```sh
python aab-real-ground.py aab-real-make-star.js  # optional independent rational table check, NumPy
c++ -O3 -std=c++17 aab-real-star.cpp -o aab-real-star
node aab-real-make-star.js 264 1 0 | ./aab-real-star
node aab-real-make-star.js 129 5 0 | ./aab-real-star
node aab-real-make-star.js 75 5 0 | ./aab-real-star
node aab-real-make-star.js 276 1 0 | ./aab-real-star
```

On every RESULT below, the node count is followed by the count of complete leaves and a cutoff flag; the latter two are both zero on real Schur runs. Ignore wall-clock timing for reproduction.

```
LEAF 72 9 1 3140,3128,1375,325,2396,872,1878,2061,2680,2955 5,7,-1,8,-1,0,9,1,3,6 38 1 4 1 1 512
LEAF 72 9 1 3143,3127,1393,2641,2974,313,912,1837,2062,2358 5,6,-1,4,3,0,1,8,7,-1 38 1 6 0 0 522
LEAF 72 9 1 3152,3127,1424,2363,1845,2959,325,865,2038,2655 7,9,-1,-1,8,6,5,0,4,1 38 1 4 0 0 523
LEAF 72 9 1 3159,3117,1409,336,2380,2960,863,1878,2049,2631 8,7,-1,9,-1,6,5,1,0,3 38 4 5 0 0 522
RECEIPT 72 9 1 4 0 1 6 512
LEAF 267 1 0 443,478,900,986,701,592,555,667,821,856 7,3,-1,1,9,-1,8,0,6,4 38 4 5 1 1 518
LEAF 267 1 0 456,476,901,593,772,556,679,728,852,1000 7,6,-1,-1,5,4,1,0,9,8 38 4 4 0 0 520
LEAF 267 1 0 458,482,916,864,628,672,548,746,773,957 9,7,-1,5,-1,3,8,1,6,0 38 1 2 0 0 525
RECEIPT 267 1 0 3 0 1 5 518
LEAF 123 1 1 499,466,605,932,739,571,650,792,857,1015 8,5,-1,-1,7,1,9,4,0,6 38 2 5 1 1 518
LEAF 123 1 1 499,491,587,946,753,697,798,523,861,1006 9,6,-1,-1,8,7,1,5,4,0 38 1 2 0 0 526
LEAF 123 1 1 502,490,951,587,864,978,576,677,761,784 6,9,-1,-1,7,8,0,4,5,1 38 2 7 0 0 524
LEAF 123 1 1 502,494,611,652,904,769,531,820,887,992 8,9,-1,6,-1,7,3,5,0,1 38 2 7 0 0 525
LEAF 123 1 1 504,491,593,924,871,575,687,707,793,1016 5,6,-1,-1,8,0,1,9,4,7 38 4 6 0 0 525
RECEIPT 123 1 1 5 0 1 7 518
LEAF 81 1 0 477,453,914,742,525,558,659,817,885,962 4,3,-1,1,0,-1,9,8,7,6 38 4 6 1 1 517
RECEIPT 81 1 0 1 0 1 6 517
RBENCH 121 1 0
RESULT -1 -1 76 59 7937612 0 0 1 22 588 22710 664955 6519899 721507 7927 3 0 0
RBENCH 264 1 0
RESULT -1 -1 76 72 10418509 0 0 1 30 802 33422 951469 8589004 835257 8523 1 0 0
RBENCH 129 5 0
RESULT -1 -1 73 73 8156178 0 0 1 26 750 31398 877274 6971346 273153 2230 0 0 0
RBENCH 75 5 0
RESULT -1 -1 66 58 3204054 0 0 1 31 940 27372 562912 2562851 49704 243 0 0 0
RBENCH 276 1 0
RESULT -1 -1 80 62 4838497 0 0 1 27 816 27447 634011 3928911 245678 1606 0 0 0
```