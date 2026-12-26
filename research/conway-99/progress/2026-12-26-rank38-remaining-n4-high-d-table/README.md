# N=4: high-D table following the three-payment bound

Zhang, Yongxian

In rank 38 on either no-125 fourth-branch support, let D count actual unoriented 016s, L ordinary unoriented Fano lines, and N=4 the true native 123s. Combining the [L7 signed stock](https://github.com/mxym/math/commit/f486bc963c19bbc0538ca6134d00828cf5333b76) with [the four-payment inverse price](https://github.com/mxym/math/commit/1d403108662c66717f148cac89bf2be2bca05bb2) excludes all of D=387: every one of four genuine independent-positive Y would have to pay at least four Fanos and at least two further distinct nonnative 123 tickets, requiring U≥4+4(4+2)=28>26 on its final L=7 face. The other L values were eliminated previously.

For the remaining D=388,389,390, all four positive shores are independent and all fields are perpendicular to every 016 by the [six-D theorem](https://github.com/mxym/math/commit/8160929862ea9620b24093c2a871d794f6d3e4a3). For each Y, if k lines pay and j_Y∈{0,1}, the [marked wedge inequality](https://github.com/mxym/math/commit/9ae751fd4fc6389878bcca4170d5c4b60788c5ea) becomes

120000000 D + 105000000 L − 83289468 k + 13414512 j_Y ≤ 46900592004.

Thus k≥max(0,ceil((120000000D+105000000L−46900592004)/83289468)), while [the three-payment theorem](https://github.com/mxym/math/commit/776f4ee31754442191967cbeacd9df514bd31d9b) gives k≤3. Together with the prior L lower bounds (in particular the [four-layer phase](https://github.com/mxym/math/commit/99c1a9ae5742304ae144ec8875d9b4803bb11e34)), the complete necessary envelopes are:

| D | possible L | corresponding per-Y lower bounds k in increasing L |
|---|---|---|
|388|3,4,5|0,1,3|
|389|0,1,2,3,4|0,0,0,2,3|
|390|0,1,2,3|0,1,2,3|

In particular there are 12 formal (D,L) pairs for N=4 on this scope; *not* 12 graph branches, and none is certified feasible. The bounds here do not enumerate the N=0,1,2,3 populations.
