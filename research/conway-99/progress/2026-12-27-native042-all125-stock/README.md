# A full stock bound for all genuine 125 pairs on an actual native 042 triangle axis

Zhang, Yongxian

Fix one oriented native axis h=D_S-D_F with an actual anticomplete triangle representation in an SRG(99,14,1,2). Let n_j count genuine positive-charge 125 pairs Y-Z=h with j common positive points. The [preceding pointwise result](https://github.com/mxym/math/commit/6356a7c2ba57a32caa3e9afee6863b666c8ec27b) gives j=0,1,2. The previously unbounded-by-dark-geometry j=0 population now satisfies

    n_0 ≤ 642 (all ranks);       n_2 ≤ 54 (all ranks);
    n_h=n_0+n_1+n_2 ≤ 1305 (all ranks);
    n_h ≤ 1161 in rank 38 if genuine signed-unit 018 is absent.

These are for the **entire population at the fixed h**, not per selected pivot. They apply to every represented h; the previously much sharper k_h=2 and k_h=3 results still apply on their own domains. The full statements matter in particular for k_h=1. They do not exclude a true 125, a 042 axis, a net-support branch or the graph. Summing k_h n_h counts the double-paid 448s, not all 448s. The ceilings for different j cannot in general be simultaneously achieved.

## A b=0 receipt spends four real dark stations

Recall the notation of the preceding result. For fixed pivots p,q, the dark set W has 39 sites, and X is the 18 points with two real sites in each of the nine S/F cells. A dark vertex w meets at most one site in any cell (its two members already have two common corners); each of its three row or column counts is at most two. Its incidence with X is therefore a nine-bit matrix z. Designate the pivots row/column zero; let alpha=z00, beta the sum in the opposite 2-by-2 submatrix. The exact pointwise budget implies beta≤alpha for a shared negative w when b=0. The number of such *potentially eligible* dark points for fixed pivots is at most 31: the eight opposite-cell points have at least 48 total dark neighbors, while the two X00 sites have at most 18 (an X site has 6+d_X dark neighbors, 0≤d_X≤3). For m eligible sites their total contribution to beta is at most 18, and the remaining 39-m can supply at most four per site. Thus 48≤18+4(39-m).

At each of the four nonpivot signed buckets, w has a_j neighbors among its six sites, where a_j=2 minus the X count in the corresponding label. Every receipt selects three in each bucket. All a_j are forced selected, except that **at most one** of these prescribed sites across the four buckets can be missed if alpha-beta=1. The 125 pair is determined by these four choices and the four common negatives, one already being w. Disregarding further restrictions, the other three belong to a constant three-subset of a pool of at most 30 (pad to 30 if necessary).

For two distinct receipts through this w and these fixed pivots, let d_j be the Johnson distance in bucket j (half the Hamming distance), and d_K the distance of the remaining dark triples. Their neutral signed-unit difference has square 2d, with d=sum d_j+d_K. The nonpivot roots are outside its support. Thus d≥7, equality requires each d_j≤1 by the real Fano geometry, and then d_K=3. If d=8 each d_j≤2 by the real 016 zero-site height bound. **Distance nine is allowed in the entire local computation**. The seven positive sites uniquely specify a [genuine 125](https://github.com/mxym/math/commit/cc258a4f876ac10a7714dcfbf5b8183433e0068c): hence no two different receipts can have the same first two buckets or the same last two buckets. Both restrictions apply to the actual fixed h pairs, as one field determines its mate by h.

## Twelve elementary finite distribution prices

After permuting the two signed shores and their two nonpivot labels, there are nine relevant forced-neighbor signatures when alpha=beta and three when alpha-beta=1. A receipt's type marks the sole bucket with a missed prescribed site, or “none.” The following are upper bounds for the population through w and this particular pivot choice; a signature lists the four a_j.

| a, no missing site permitted | cap | a, one missing permitted | cap |
|---|---:|---|---:|
| 0202 | 16 | 1212 | 48 |
| 0211 | 18 | 1222 | 25 |
| 0212 | 10 | 2222 | 13 |
| 1111 | 35 | | |
| 1112 | 14 | | |
| 1122 | 10 | | |
| 1212 | 10 | | |
| 1222 | 4 | | |
| 2222 | 4 | | |

Here is the exact certificate method. For a nonempty family of size M use its ordered pair counts **divided by M**, recording endpoint types, four full bucket distances, the dark triple distance, and the four intersections among prescribed sites. Combine the two orientations at unequal types (the resulting variable is their sum). The diagonal types have total mass one; all masses have total M. The verifier constructs every admissible column just by listing the twenty 3-of-6 subsets in each bucket. It uses two kinds of valid linear inequalities:

* For a fixed endpoint type, fixed two distances on a positive shore, and fixed target type projected to that shore, the number of mates per endpoint cannot exceed the exact number of positive-shore subset pairs at those distances. This follows from seven-positive uniqueness, not from a presumed independence of the two fields. The code explicitly averages both orientations, including the diagonal, and multiplies by two to avoid half entries.
* On a universe of n sites, for an ordered list of j disjoint site pairs, assign a subset A the product of the j differences of their membership indicators. The scalar product across all such lists is a positive semidefinite kernel. For subsets of sizes r,s with intersection z, after a positive common scaling it is exactly

      H_j(n;r,s,z) =
       [sum_i (-1)^(j-i) C(j,i) (z)_i (n-r-s+z)_i
                 (r-z)_(j-i) (s-z)_(j-i)]
       / [j! (n-j+1)_j].

  Here (a)_i is a falling factorial. The numerator counts the types 'both versus neither' and 'only left versus only right'; the suppressed factor 2^j for pair orientations is independent of the sets. Use this kernel on the unprescribed portion of each bucket; their weights may differ between endpoint types. On the constant-weight dark triple divide by its positive diagonal constant. Products over these five universes are Gram kernels, as are products multiplied by the two endpoint type weights. Therefore their total over the actual ordered-pair distribution is nonnegative.

The adjacent integer prices are nonnegative combinations of inequalities written as rows with nonpositive RHS. For every off-diagonal column compute the sum; their minimum u is strictly positive. If the diagonal sums are v_i, the total mass cannot exceed max_i(1-v_i/u), giving the table by taking floors. All kernels, columns and prices are rebuilt using exact fractions; no optimizer is needed for replay.

## A global, shared incidence budget

For each w sum the nine actual upper bounds over pivot choices. Call this score s(z). Rejecting beta>alpha leaves maxima 36,29,60,68,64,0,0 respectively at t=|z| from zero to six. Let h(z) be the number of pairs of its X neighbors in the same row or column (different cells). All 265 allowed nine-bit matrices, p and q choices, and the following two prices are checked exactly:

    s(z) ≤ 40+8t-4t²+20h(z),
    3s(z) ≤ 108+43t-5t²+6h(z).

Since every b=0 receipt has four different shared negative stations, 4n_0≤sum_W s(z).

Write d for X-degree on the 18 X sites, and d′ for internal residual-shore degree on each of the two 18-site residual signed shores R+,R-. Then 0≤d,d′≤3. Each residual signed site neighbors exactly 3-d′ sites of X: counting its two-walks to the three corners of its incident triangle leaves precisely three free witnesses, either X or same signed residual. Conversely each x sees 3-d residual sites on either shore. Thus each signed shore has sum d′=sum_X d. Also

    sum_W t=108+sum_X d,
    sum_W t²=324+11 sum_X d -sum_X d²-sum_R d′².

The first is the 6+d dark neighbors per x; the second applies A²=12I-A+2J to the indicator of X. On the six corners the X-degrees are six, on X they are d, on the 36 residuals they are 3-d′. In particular sum_W(8t-4t²)≤-432, using u²≤3u for u=0,1,2,3. There are exactly 72 same-row/column, distinct-cell geometric pairs of X, each with one already known common corner. Hence H=sum_W h(z)≤72. The first score yields 4n_0≤40·39-432+20·72=2568.

For a joint price also let P_R=sum_R C(3-d′,2), the number of pairs of X marked at signed residual stations. The 72 same-row/column, distinct-cell pairs can spend at most 72-H residual witnesses, and each of nine same-cell pairs none. The other 72 unordered X pairs have distinct labels on both sides. Any pair usable as the two common positives already has both its common neighbors in K, and so spends no residual witness. The [one-receipt-per-B-pair theorem](https://github.com/mxym/math/commit/d74ee7d03a6d47a715be4ba138ba1070ddcbe453) gives the necessary common-resource inequality

    2 n_2+P_R+H ≤ 216.

Separately n_2≤54: with all X isolated P_R=108. If at least three are nonisolated, discarding just three removes at least 3·8-3 of 72 opposite-cell candidates, leaving at most 51. Exactly one nonisolated site is impossible. If exactly two are nonisolated they form an edge, so each has four residual neighbors and is on at most eight residual witnesses (a residual site sees at most three X). Across both residual shores sum d′=4, hence P_R≥108-2·4=100. At least 100-72-16=12 residual witnesses are on truly isolated, distinct-row/column pairs. They forbid at least six of the at most 72-16+1=57 potential pairs, again at most 51.

Finally use the previous n_1≤k c0+g c1, with (k,g)=(36,25) generally or (28,24) in rank 38 without a true 018, c_j the actual X degree-j count. Here is a short exact joint price. Multiply the first-moment identity sum t-sum_X d=108 by 43/3, the two sum_X d-sum_R± d′=0 identities by -7 apiece, and the corrected second-moment identity above (all variable terms on the left, constant 324 on the right) by -5/3. Add 36 per dark station, 4k per X station, -6 per residual station, and twice the new common-resource inequality. At each w the resulting left coefficient dominates s(z) by the second score. At each X-degree d its coefficient is 4k-10d-5d²/3, at least 4 times the allowable 1-positive price for that degree. At each d′ the residual coefficient -6+7d′-5d′²/3+2C(3-d′,2) is nonnegative. The n_2 coefficient is four. The right side is 2628+72k. Thus 4(n_0+n_1+n_2)≤2628+72k as claimed. No separate populations have been silently identified.

Run `python3 -IB verify.py` with `prices.json` beside it. The entire replay uses the Python standard library and exact integer or rational arithmetic; the short graph identities and the kernel validity are proved above.