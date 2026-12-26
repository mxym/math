# Exact 016 station prices for five further eight-field Gram types

Zhang, Yongxian

Scope: rank 38 fourth entry without genuine 125, on N=8 (eight nonstation original signed-unit 123s). By [the checked N=8 prices](https://github.com/mxym/math/commit/d8af5c47af2f08891b078eee1e92353bba8c3058), D≥412, every Y is orthogonal to all 016, each has independent positive shore and a single negative edge, and every station has D_p≥24. Thus the total 016 vertex deficit S=6930−16D is at most 338.

The checked table is:
| Gram type | necessary site words | ledger columns | strict lower bound on S |
|---|---:|---:|---:|
| 0102022210220200222201220120 | 53 | 1,419 | >306 |
| 0200202220220202022200222020 (two-by-four rook) | 52 | 559 | >306 |
| 0202122120022222202222221100 | 47 | 1,192 | >306 |
| separate K2 and octahedron | 126 | 2,013 | >338 |
| separate K2 and triangular prism | 137 | 4,944 | >338 |

The first three conclusions each force D≤413 (in fact some are stronger; common threshold suffices). The last two rule out the indicated types altogether. For the digit strings visit rows i=1,...,7 and columns j=0,...,i−1 in that order; 0,1,2 encode respective raw products −5,2,9. In the last two rows adjacency is product 9, nonadjacency −5. The separate [four-complementary-pairs type](https://github.com/mxym/math/commit/33799450bb79b3851eca01927eeab94570181bce) has already been excluded. The independently replayed [eight-vector Gram catalogue](https://github.com/mxym/math/commit/cc59653213ca520eae2b041a6c5f525ed0eebf9f) shows that these first three and the excluded four-pair type exhaust dimension at most five. Therefore the [D≥415 kernel cap](https://github.com/mxym/math/commit/628610c16d35291227a70b88b42783dc541d797f) excludes all D≥415 at N=8. This file's five prices do not themselves assert that catalogue or settle D=412–414.

## Site tests

Subtracting the common constant direction and using units 9/7 gives a scaled Gram matrix G'=(9G−11J)/7. For a labelled site word u∈{−1,0,1}⁸ the ordinary station inner product word in this metric is 9u+1. Its squared norm is 28, and two different adjacent stations have product −8. A rational basis projection tests that the word is in the 8-column range and that its residual square is nonnegative. Two words are retained as adjacent whenever the residual Cauchy inequality is not violated and no Y is positive at both. The script uses integer cross-products of residuals and rational Gram inverses, no numerical thresholds. Nonadjacent weight pairs are not constrained by this step.

Product-9 pairs have no opposite sign at a site: their native difference is a norm-28 axis, which if nonunit would equal ±(d_p−Y) forcing an impossible ordinary station orthogonal to all 016. Product −5 pairs have no common positive site; the two possibilities for Y+Y′−d_p at cost 23 contradict D_p≥24 or the edge cap 20 as in [the four-pair proof](https://github.com/mxym/math/commit/33799450bb79b3851eca01927eeab94570181bce).

Two further scalar rows: a product −5 pair has at most one shared negative point, because its sum W is an actual charge-two field of cost 36. At two negative doubles z,t, W+d_z has charge 3 and cost 39. If z∼t it equals +1 at z and −3 at t, already contributing 8 to Σh(h+1) when only 39−33=6 is available. If z is not adjacent to t, W+d_z+d_t has charge 4 and cost 46 (W·d_z=W·d_t=−10); it is +1 at both z and t, requiring 4 when only 46−44=2 is available. For product 2, three common positives p,q,r (automatically independent) give the native charge-one field d_p+d_q+d_r−Y−Y′ of cost 23: its square is 81+50−108. At p,q,r it equals +1, so is not a literal station, and must therefore be one of the eight original Ys. It follows that every f supporting p separates it from q or r, at most 5+5 possibilities, contrary to D_p≥24. Thus this pair has at most two common positive sites. All statements concern actual fields.

## Row construction and reproducibility

Average over all permutations preserving the Gram. For each site-word orbit track the population and the sum of s_p. For each compatible directed edge-word orbit track the count, sum of ε_e, and sum of max(4−ε_e,0). These are precisely the site/edge quantities of [the four-pair exact ledger](https://github.com/mxym/math/commit/33799450bb79b3851eca01927eeab94570181bce), now on the residue-compatible words of each particular Gram. Degree 14, the exact Y neighbor equation, symmetric edge reversal, global signed Gram, single negative match, s_p≥9 at every positive, 25+s_p≤Σ_{Y-negative neighbor q} ε_pq, and total directed positive/negative sub-four shortfall ≤64 apply without changing their proofs. The two optional extra rows are the whole-eight excess and ordinary prices from [the two-wing lemma](https://github.com/mxym/math/commit/7770fd0d8525001cc34083564ba8d93fefc99243).

Run `python3 -IB verify.py` with `duals.json` alongside it. Each included sparse certificate uses integer multiples of 10⁻⁹. Every signed row and all columns are rebuilt over the rationals; even the tiny one-sided coefficient roundoff is charged at a rigorous per-column cap 99/6,930/1,386/27,720/5,544 respectively. These follow from the actual total numbers of sites and ordered edges, ε≤20, max(4−ε,0)≤4, and s≤70. The largest correction across these certificates is less than 0.000855. No solver, coordinate archive, heuristic or external input is required for replay.

Cold replay: all five certificates independently passed on Python 3, including the exact one-sided rounding budgets. The entire N=8, D≥415 slice is excluded, not the remaining D=412–414 slice.
