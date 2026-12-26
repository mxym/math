# N412: the whole radial price-156 level is impossible

Zhang, Yongxian

Assume the rank-42 determinant-49 no-Fano N333=412, (M,S)=(0,1) face, with the complete short-shell hypotheses of the [physical station-frame theorem](https://github.com/mxym/math/commit/9ac2d6efee74205e1aabaacff5589528c512ca69). Keep its 99 vertex rows φ_x in F₇², nonzero row count u, and ΦᵀΦ=I. They are genuine graph data: Φ is columnwise a modular eigenfield AΦ=3Φ, and each nonzero scalar projection lifts to an integral neutral −4 eigenvector. Set c_r=(8,16,10,18,12,6) for r=1,...,6 and c₀=0. We prove
```
C = Σ_x c_(φ_x·φ_x) ≥ 170,       E = Σ_x (||Δ_x||²−23) ≥ 170.
W = 3D5+5D6+7D7+9D8+11D9 ≥ 5443−2ab ≥ 3931.
```
Indeed the cited theorem already gives C≥156, C≡2 (mod 14), E≥C and 135212+E=59180+28ab+14W, with a+b=55. Strictly *all* formal radial-price-156 boards are removed, even if some actual station column could cost more than its radial minimum. The earlier [physical price-156 partial involution](https://github.com/mxym/math/commit/bb000d298c7b027eb0dce2bca97149687f79956a) is not assumed. This neither excludes the whole 412 endpoint nor produces a graph or a rank-wide contradiction.

## Mother domain, signs and symmetry

At C=156, 20≤u≤26. Each nonzero vertex belongs to one of 24 antipodal pairs in F₇². The checker repeats the complete radial six-mass decomposition from the twenty-site theorem at this new price, including both four-direction histograms, all unsigned antipodal distributions, the full 2×2 Gram and the certified weight-16/17 scalar restrictions. There are exactly 5,450 unsigned tables before symmetry, and 778 representatives under the actual 16 signed rotations/reflections of the orthonormal *residue chart*. This is reindexing the two columns of Φ, not an assumption of graph symmetry.

For a pair with population n, choose the number at its named sign from 0 through n. All 20,321,146 sign choices over the 778 representatives are covered. Require the vector sum 0 mod 7 and, in every projective direction, the existing *oriented* weight-16/17 lists restored under every nonzero scalar multiplier. This leaves 196,014 signed assignments. The no-false-positive screen below removes an assignment only when a tested projection has a certified forbidden six-color histogram; absence from a whitelist is never used at weights 18–22. There are 652 remaining assignments. Quotienting full signed 49-cell tables by the same orthogonal basis group leaves 292 distinct tables. Their u-distribution is 12 at 21, 65 at 22, 121 at 23, 83 at 24, and 11 at 25. In particular zero at the two endpoint sizes 20 or 26 counts here is conditional on C=156.

## The six-color and joint plane row systems

The scalar screen uses the earlier genuine first/second-neighbor system, on additional spectra at weights 18, 19, 20, 21, 22. The numbers of rejected six-color profiles are 251,249,241,197,168. Of these 1,106 profiles, one has an empty local domain and 1,105 have a strict integer separating row. The proof package includes every price and regenerates all the allowed neighbor columns used in each price.

For the decisive system, the colors are now the *actual nonzero vectors* v∈F₇² present on the board, not separately marginalized scalars. Let n_i be the color populations, and give 99−u sites color 0. For a center of color a, q_i is its number of neighbors of color i; its zero neighbors number 14−Σq. Exhaust **all** bounded neighbor profiles q with Σq≤14, q_i≤n_i−[a=i], and Σq_i v_i=3a mod 7 simultaneously in both entries. There is no fixed outside-degree cap below 14. Column multiplicities λ_(a,q) are nonnegative site counts. Impose center totals n_a (99−u at zero); total incoming i-neighbors 14n_i; handshake between i≠j; and, for all occupied i,j, the pair equations
```
Σ λ (q_i(q_i−1)+[a=i]q_i) = 2n_i(n_i−1),
Σ λ (q_iq_j+[a=i]q_j) = 2n_i n_j    (i≠j).
```
These are (A²+A)=12I+2J on actual graph pairs. At a positive-population center p let d=Σq, and d_b the currently known minimum support degree of a potential neighbor of color b. As in the earlier support lemma,
```
Σ q_b(d_b−1) ≤ 2u−16,
30−2u−d+Σ q_b(d_b−1) ≤ 2 n_(−a).
```
The proof applies verbatim with vector-valued colors: a support-exterior vertex cannot touch exactly one occupied site, and if it touches exactly two their *whole vectors* are opposite. For completeness, count the common neighbors of p and its u−1 support mates to obtain Σ_(exterior y~p)(deg_U y−2)+Σ_(interior y~p)(deg_U y−1)=2u−16. Exterior two-neighbors with p use one opposite-colored support site and each such pair has at most two possible witnesses; subtracting the contribution of all exterior degrees at least three gives the second inequality. Reciprocal color contact must be possible on both endpoint rows. The finite refinement only deletes profiles justified by these bounds, impossibility of the reverse, or an empty color.

## The hard residual boards

The ordinary joint system has a strict integer price on 282 of the 292 tables. Nine more have a completely empty admissible domain after the following strengthening; the last one is treated by four strict branch prices. In the stronger pass each joint row is also projected to all eight scalar systems; if its center projects nontrivially the projected tuple must survive the corresponding six-color neighbor tests. Additionally use all three least signed lifts w of each projected direction. Write a=Σw/7 and z=(A+4I)w/7, y=w−z. The earlier twenty-station theorem proves the integral decomposition and gives the exact physical lower floors for y², z². At a row q both scalar coordinates y_x,z_x are known. Apply the same bounds after changing w by −7k e_x, k=−2,−1,1,2, obtaining allowed *whole-field* squares at that site. Discard the row only if its allowable square list is empty under a tested lift. The extra inequalities for row systems are Σλy_x²≥l_y, −Σλy_x²≥−(w²+4a²−l_z); when a square is specified its exact equality is imposed. All inequality dual multipliers must be nonnegative. None of this assumes that individually admissible lists are attained.

One residual table requires a four-way disjunction. In its canonical chart the directions (1,3) and (1,5) give the same normalized histogram (0,3,7,7,3,0), where normalization replaces the second direction by its scalar 1/2 mod seven. For the three least representatives, the necessary squared-norm triples (y₁²,y₂²,y₃²) are just **(80,26,34)** and **(94,40,34)**. The verifier covers every nominal triple by coordinate floors, loss of a positive-population color, or one of 88 strict scalar prices; the two displayed triples are only retained, not claimed to be realizable. It checks the indicated normalizations against this table, then checks a distinct full-domain joint integer separation for each of the four combinations. Neither a numerical LP status nor a graph-isomorphism guess is used.

## Replay

Run `python -I -B verify.py` (Python 3.10+, NumPy). Every infeasibility price is checked by integer arithmetic: Eᵀp≤0 at **every** admissible column with bᵀp>0; the norm inequalities additionally require p≥0 on those coordinates. Scalar/plane generators, all prices, and normalization dictionaries are included. Sign census and the group action are reconstructed from scratch. No solver is required for replay; integer matrix products have explicit bounds against overflow (the small row coordinates are at most 14 and the number of support sites at most 26).

Independent complete cold replay: PASS, 1,105 scalar prices, 196,014 signed boards → 652 → 292 orthogonal classes, covered by 282 ordinary duals, 9 empty strengthened domains and 1 certified four-way branch. SHA-256 of prices.json: `4525b4e83fd21ed33c97c0a5f76a2bc41d4c9a1ab9418816babda0337899e863`.
