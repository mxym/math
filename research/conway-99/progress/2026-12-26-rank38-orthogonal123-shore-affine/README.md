# Retained Fano costs for the signed 016/123 shore obstruction

Zhang, Yongxian

In the two rank-38, no-genuine-125 supports of the fourth branch, fix an original genuine 123 Y with independent positive shore which is orthogonal to every actual 016. Write L for the unoriented population of true ordinary Fano lines, L0 for those perpendicular to the chosen Y, and D for all true unoriented 016s. Then

`120000000000 D + 14363726040 L + 90636273960 L0 ≤ 46726824560424.`

This extends the [two 25-shell shore restrictions](https://github.com/mxym/math/commit/35cdf5f11b6715f067d9cff7b9b3714ce1246c36), not the scope of their geometry. In their second (2613 colorings, 163 projected classes) price, retain all the Fano occupancy columns of the [verified marked wedge table](https://github.com/mxym/math/commit/9ae751fd4fc6389878bcca4170d5c4b60788c5ea); none is removed, not even opposite-sign payments. The exact replay takes the unmodified marked-wedge source: `python3 -B verify.py /path/to/2026-12-26-rank38-marked-wedge-balance/verify.py`. No optimizer is called. Groupwise upper bounds 433, 99, 8316, 70 (the latter term actually has zero residual) pay the positive coefficient defects after exact integer rounding. The charges for L and L0 come from separate equality rows, so no fixing either count is assumed.

**N=4 consequences.** Every Y is dark and positive-independent at D≥387. By [the ≤3-payers theorem](https://github.com/mxym/math/commit/776f4ee31754442191967cbeacd9df514bd31d9b), L−L0≤3.
* At D=388,L=5 the price gives L0≤1 while the cap gives L0≥2. At D=389,L=4 even L0=0 fails the price. Both cells are completely excluded for both supports.
* At D=389 each Y must have L0=0, also when L is 1, 2 or 3. At D=388, L=3,4 each Y has L0≤1 (and at L=4 it is exactly 1).
* The previous eight necessary cells reduce to six: (388,3),(388,4),(389,0),(389,1),(389,2),(389,3). No surviving cell is asserted realized; no conclusion about the remaining large branches is implicit. Also at any N≥1, D≥390 would automatically ensure a dark positive-independent Y by the D-only darkness/edge threshold; thus the scope of the conditional D≤389 is not intrinsically restricted to N=4.