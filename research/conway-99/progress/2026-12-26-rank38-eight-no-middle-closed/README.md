# Complete exclusion of the no-product-two N=8 spectrum, and endpoint deficit prices for the other two five-dimensional spectra

Zhang, Yongxian

In the rank-38 fourth no-125 entry, [the complete N=8 original Gram catalogue](https://github.com/mxym/math/commit/cc59653213ca520eae2b041a6c5f525ed0eebf9f) and [the global kernel bound](https://github.com/mxym/math/commit/628610c16d35291227a70b88b42783dc541d797f) apply. In particular the effective dimension is ≤6 throughout N=8. The following are strict necessary lower bounds for S=6930−16D:
| Gram digit code, in row order | shape | station words | rational columns | S |
|---|---|---:|---:|---|
| 0200202220220202022200222020 | 2-by-4 rook | 52 | 16,867 | >338 |
| 0102022210220200222201220120 | 5-dimensional, product 2 occurs | 53 | 17,931 | >322 |
| 0202122120022222202222221100 | 5-dimensional, product 2 occurs | 47 | 14,920 | >322 |

The rook is impossible since D≥412 gives S≤338. The other two shapes require D=412, since D≥413 gives S≤322. Combined with the [previous two no-product-two exclusions](https://github.com/mxym/math/commit/40e703f11cf5e7625e5919bfcb69c8c0e647ea71) and [the four-pair exclusion](https://github.com/mxym/math/commit/33799450bb79b3851eca01927eeab94570181bce), this removes *all* four no-product-two types in the complete dimension-six-or-less list. Some two distinct genuine native 123s in every surviving N=8 candidate now have dot product 2. The four dimension-at-most-five types are exactly the two just restricted to D=412, the eliminated rook, and the eliminated four-partite type. Therefore all N=8, D≥413 survivors would have dimension exactly six (and satisfy the matching global kernel restrictions). This is not yet an exclusion of all N=8 or of all D=412.

## Deficit-conditioned physical ledger

Start from the exact labelled-site Gram projections, compatible directed edge orbits and physical proof from [the five-type station ledger](https://github.com/mxym/math/commit/40e703f11cf5e7625e5919bfcb69c8c0e647ea71). The new information is that a physical graph has integer defects at *both ends* of each edge; preserving the number of edges but disregarding which endpoint can pay for its defect loses information. We stratify each station orbit by its actual integer 016 deficit s_p. The theorem [on paired transversal tips](https://github.com/mxym/math/commit/d8af5c47af2f08891b078eee1e92353bba8c3058) proves
`
0 ≤ ε_uv ≤ min(20,s_u,s_v),  S ≥ 3s_u+2Σ_{v∼u}s_v ≥ 11s_u.
`
Since S≤338, all s_u≤30. For the rook use singleton levels 0,…,8 and the final level 9–30; for the other two use singletons 0,…,4, then 5–8 and 9–30. At any positive site restrict the lower bound to 9, as proved previously.

Track actual site populations and total s in each nonempty category (t,level). For every allowed oriented label-edge orbit and pair of levels, keep its edge count, total ε, and total max(4−ε,0). Reversal exchanges the two levels, preserving all three sums. For each such edge the minimum of its two upper endpoints and 20 is a valid per-edge cap. In the bound S≥3s_u+2Σ_{v∼u}s_v, substitute the lower endpoint of the level of v and use S≤338; this only relaxes the physical constraint. At a site negative in Y there are exactly 2+d positive neighbors, where d∈{0,1} is its internal negative degree. The sum of their ε's is at most 2s_u+20d, by selecting two and bounding the optional third by 20. The 14-neighbor equations, the native Gram, the −5/2 common-site bounds, the ≥25+s_p crossing price at a positive root, the eight negative matching edges and aggregate shortfall ≤64 appear as before. No assumption on equitability or vertex-transitivity is made.

## Exact check

Place the three `dual-*.b64` files alongside `verify.py` and run `python3 -IB verify.py`. Directed sign words and their Gram residuals, bins, orbits, row multipliers and all variables are rebuilt exactly over the rationals. Each integer price is scaled by 10⁻¹⁰, and even positive rounding discrepancies are penalized with valid physical upper bounds. All three budgets are below 0.000751; independent exact lower-price comparisons give strict inequalities at the displayed integer thresholds. No solver is called and no numerical status is taken as a certificate.