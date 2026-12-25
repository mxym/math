# At most one bad hat in any long eighteen, and rank-free uniqueness of the 44 equality

Zhang, Yongxian

**All four rank-38 entries, no absent markers.** Fix any physical positive pair P of genuine 337s and an 18-set of distinct sources at pairwise exchange radii at least 19. At most **one** of these sources is bad (has a zero at a common neighbor of P), replacing two. If there is one bad source, only the following alternatives survive:

|W=Σ(r−19)|actual neutral field forced|oriented multiplicities on six mutually orthogonal native lines|
|---:|---|---|
|36|a genuine 018|3,3,3,3,3,3|
|38|a genuine Fano 014|2,3,3,3,3,4; the bad source is not on the size-four line|

These are necessary, not existence statements. If the graph has neither true 018 nor Fano, every such 18-set is good, even when 026 exists.

**A separate rank-free statement:** for 18 good co-positive sources, extremal physical sum W=44 fixes their ordinary vector sum uniquely at P, even if 018, Fano and 026 are present. Pairwise longness is unnecessary in this second assertion if W is defined by the same sum of r−19. In particular no two extreme good 18-sets differ by a single source. The special six-frame/151-shadow conclusions in the [seven-family result](https://github.com/mxym/math/commit/f1aa819802491609177b2334747d27448915ef58) have additional hypotheses and are not being extrapolated.

## The centered native sum is never zero at 38

Let H be the opposite square diagonal. By the [all-rank bad-hat transport](https://github.com/mxym/math/commit/90192cc1292fc874d2fc74e13051d9da7da40d02), each bad field omits exactly one of the two negative hats. Let z count bad sources in the 18-set and z_h the number omitting h. Use D_s=(3I−A)e_s and station sums D_P,D_H. The field
~~~
 X=Σb−8D_P−D_H+4·1
~~~
is neutral integral. It is zero on P and equals z_h−1 on hat h. Its exact ordinary square is
~~~
                  X²=104−2W−14z.
~~~
Indeed D_P²=D_H²=50, D_P·D_H=−20, b·D_P=26, b·D_H=−2+7[bad], and ||Σb||²=18·18²+19·18−2W. In the original finite quotient, X is the sum of the eighteen norm-five residues v_b of the centered b+1/3. Subtracting 8(D_P+2·1/9) and (D_H+2·1/9) from the centered sum gives precisely X; these centered original stations have zero finite residue.

The [all-color rank-38 frame reduction](https://github.com/mxym/math/commit/90192cc1292fc874d2fc74e13051d9da7da40d02), with the [20-source six-frame enumeration](https://github.com/mxym/math/commit/7d888dce551ff207a700e282b1e69178c2f18013), applies to any long 18-set. Its physical four-block inequality gives W≤44 for every bad quota. The pure finite proof forces a full frame of six orthogonal norm-five labels, with at most one source off their projective lines. Orient each line to its majority; its total n and opposite count v spend n(n−1)+3v(n−v) in W. If there is an off-line source its six least digits a have Σa²=4 mod7 and at least two nonzero entries, spending Σ((n_i−v_i)a_i+v_i(−a_i mod7)). No color exclusion enters these long-pair weights: 19≤r≤25, hence r−19 is the least native digit. A direct replay of all profiles of cost ≤44 shows W≥36; the possible values are 36,38,40,41,42,43,44. At 36 and 38 the entire family is on the six lines with no orientation split, with the multiplicities in the table. In particular the sum of its residues at either level is a **nonzero** sum of a basis, since the six coefficients are between 2 and 4.

For z≥2 the norm formula gives X²≤4, below the neutral minimum 14 unless X=0. Three bads already make it negative. Two would force W=38 and zero residue, contradicting the explicit six-frame sum. If z=1 one hat has X=−1 and the other zero, so X is nonzero; only W36 and W38 survive the minimum. Norms 18 and 14 are truly signed-unit: shifting at any signed double would violate the known charge-one lower bound 21. For an individual source b at W38, the real product is X·b=5−2(n_i−1)−7[bad], since its W row is twice the number of other sources on its oriented line. A bad in the four-group would have X·b=−8. But genuine X is a Fano on seven sites on either shore, zero on P; b takes only 0 and −1 there, giving absolute product at most seven. This does not require Fanos to be absent.

## Two boundary witnesses cannot use the same square even with true 018

For 18 good sources the four-block equality forces exactly the previously established signed form of X at W44: its positive shore is the four edge caps M and four exceptional sites B; the negative shore is the two hats H and six dark sites D. Here B meets H but not P; D meets neither diagonal. The derivation uses the balanced four-block counts alone. Distinct such 016s have product 6+a+b where a,b are the two exceptional intersections in B,D. Distinct physical 016s always have product ≤8; at 8 their shared signed support is an induced cube. These are [rank- and color-free 016 inputs](https://github.com/mxym/math/blob/main/research/conway-99/progress/2026-12-21-norm16-long-sum-and-unit028-marks.md). At 8 the four positive common cube sites must be M, while both H are common negative cube sites but see just two M each, instead of three. Thus 8 is impossible. At 6 or 7 the exceptional D-sets meet in **at most one** site; here we do not discard 7 by a color assumption.

In each witness the six D-sites see twelve M-neighbors in total because each cap sees four negatives on the 016 and exactly one is a hat. These D-sites spend at least six cap-pair common-neighbor incidences by convexity. Only eight are available altogether: four pairs of incident caps already have a common square corner, and two opposite pairs allow at most two. No D of this witness can see all four caps: it would spend six itself, and the other five sharing eight contacts spend at least three more. Thus if witnesses share one D it counts at most three cap pairs twice. Two witnesses would spend at least 6+6−3=9, exceeding eight. The physical X is unique, without any restriction on true 018. This does not show that a boundary witness exists.

Run `python3 -I -B verify.py` to replay the four-block ceiling, six-frame inventories, both bad-hat cases and cap-incidence limits using the standard library.
