# Eight-tax survivors: six native/Fano combinations on the fourth no-125 face

Zhang, Yongxian

Assume rank 38 with genuine 018, 026 and 125 absent. The previously established [N≤1 theorem](https://github.com/mxym/math/commit/374ab377583b73efe98536427c8cd0e1de5a6d74) and the existing native E=0 conditions apply to both possible supports here. N is the number of native genuine 123s, L the number of physical unoriented Fano lines, and D the number of physical unoriented 016s. This scan combines the proved [17-edge/eight-tax](https://github.com/mxym/math/commit/f4effc84709f5fd491428f7763291b58f8d7b0a5) with all original-coordinate constraints. The table gives **necessary bounds**, not a constructed graph or an assertion that each intervening integer is feasible.
```
                     L=0        L=1        L=2        L=3      remaining L
  N=0                351–404    353–403    364–403    388–400   L=4,…,8 all excluded
  N=1                369–390    381–390    excluded   excluded  L=4,…,6 all excluded
```
The ten (N,L) exclusions here are complete for every D; larger L were excluded previously. The N=1 upper limit 390 in the two nonempty cells was already known. The special endpoints N=L=0,D=350 and N=0,L=3,D≤387 are not dropped by a numerical tolerance.

For each fixed pair use the preceding [E=0 domain table](https://github.com/mxym/math/commit/ddd1b3799e284b2c42b600818b6a2770543cf668) and [D≤408](https://github.com/mxym/math/commit/01fd4e169ccfc05398afeae3f46b49aa23e5cb4d). The real contrast bounds give Zpair≤171 or 153 at N=0,1 ([finite covariance theorem](../2026-12-26-rank38-finite-ordinary-seven/)); Zpair is the actual number of same-projective 016 pairs. The [ordinary 123 angle-two invoice](https://github.com/mxym/math/commit/6c3acdd270da6ef10f8a7e4524b25a3791544b80) gives O2≤2U−N since E=0, with U the full true 123 population. The eight-tax therefore requires
```
   T = 2(11088+floor(Zmax/8))+10U−5N−64D ≥ 0 .
```
The fixed-L physical norm-22 stock S is nonnegative and is at least L times each of the [five genuine Fano prices](https://github.com/mxym/math/commit/dbc399fc19c49b7c2f5459f8ae525926e75cafc4), by the mixed 014/016 Sidon injection. The verifier builds S from the exact published [long neutral 022 row](../2026-12-27-rank38-physical-022-stock/), not an unlabelled short-model variable. It includes w_min=physicalW+112E as in that predecessor. The recent actual cap-sharing prices are combined with both 024 bank variants (with and without the disjoint 121 companion). No sign assumption is imposed on an unfixed physicalW row. For N=0,L=0,D=350 the tax forces U≥19, and the independently verified first fixed-022 price then gives S≤−164/27<0. For N=0,L=3 excluding D≤387 we instead certify that the tax score has a strictly negative upper bound under this provisional upper cut, as for the ten entire empty cells.

Each of the 19 receipts is independently evaluated in **all 221 original coordinates**, with only signed zero rows free and all other multipliers positive. The six intervals and every strict empty-cell sign are checked with rational arithmetic; a solver neither decides nor certifies any result here. For independent reproduction, load the pinned inputs via `p.inputs(progress_directory)` from the physical-022-stock verifier and call `check(*p.inputs(progress_directory))` in this directory's verify.py, with prices.b64 alongside.