# Opposite-square overlap 25: five-dimensional residuals and a short-pair budget with actual 226/228/230 receipts

Zhang, Yongxian

An endpoint is a true 337 positive on one nonedge diagonal P of its square T, with both opposite-diagonal H entries negative. In particular the hypotheses cover every 337 if true 026 is absent. A match joins two such endpoints positive on opposite diagonals whose negative sets overlap in exactly 25 sites. This is not an exchange of half-distance 25 *within* a diagonal. Let E count these actual matches, S the number of active squares, N the number of (unordered) actual same-positive-diagonal pairs of half-distance r at most 18; Q sums their weights ceil((19−r)/7). Endpoints outside the good families may be included in N,Q as upper supplies. Let G226, G228 and G230 denote actual positively charged integral fields, counted once per labeling. Then, at every rank,

    2 E² ≤ min(5G226, 4G226 + 3G228 + 6G230) (N + E).
    1702 E² ≤ 267 G226 (7Q + 19E).

These are joint necessary conditions, not an upper bound on E obtained by substituting a lower bound on N or Q. The exact integer block floor below can be stronger for particular multiplicities. The later finite determinant test uses rank 38 only; none of the global prices needs that test.

## A common physical translation and four variable blocks

The [opposite-square overlap theorem](https://github.com/mxym/math/commit/23eba5856778320634c79f7d3cd98162093cb7f5) shows that within an active square all actual matches (b_i,c_i), oriented by the same P,H, share d=b_i−c_i. Indeed U=D_P−d is a true 226 positive on P and **zero** on H, uniquely determined there, and D_T−U is its opposite true 226. Here D_X=(3I−A)1_X and 1 is the all-ones vector. Fields b_i are all distinct, as are c_i. Each source has only one opposite square, so every same-positive pair can be used at most once as the two b ends or the two c ends of a pair of matches, globally.

Apart from the four corners split sites into the four edge mates M, twenty P-private sites, twenty H-private sites, and 51 dark sites. If b,c have e,e' common-edge-mate population separately, their potential negative overlap in these blocks is at most min(e,e')+(8−e')+(8−e)+(9+min(e,e'))=25−|e−e'|. Thus at equality they have the same occupied mates, dark sets agree, and the smaller occupied wing is contained in the larger on each side. The fixed difference is +2 on P, −2 on H, −1 on eight P-private sites Y and +1 on eight H-private sites Y', zero elsewhere. Each P corner sees four of Y, and each H corner four of Y', by its positive/negative 337 row; this distribution is not needed for the numerical floor. For matched source i the common negatives L_i lie on blocks of sizes 4,12,12,51, with population

    e_i,  8−e_i,  8−e_i,  9+e_i.

Explicitly b_i=1_P−1_H−1_Y−1_{L_i}, and c_i=1_H−1_P−1_{Y'}−1_{L_i}. Then half-distance is r_ij=25−|L_i intersection L_j| in either diagonal.

For m selected matches put W=sum_(i<j)(r_ij−19) and t=sum e_i. Write T_n(k) for the smallest sum of choose(a_j,2) over n nonnegative occupancies of sum k, attained by taking them as equal as possible. Counting pointwise intersections gives

    W ≤ 6 choose(m,2) − min_{0≤t≤4m} [T_4(t)+2T_12(8m−t)+T_51(9m+t)].

In particular the bounds for m=2,...,8 are 6,6,8,2,−9,−18,−33. A set of mutually long pairs (r≥19) therefore has size at most five. The continuous relaxation also gives W≤19m/2−851m²/534: the minimum in x of x²/4+(8−x)²/6+(9+x)²/51 is 2453/267, at x=236/89. Since 7Q≥2 sum_T(−W_T) (two physically distinct end-pairs for each internal pair), Cauchy and 2S≤G226 yield the second displayed global inequality. The case S=0 is immediate.

## The genuine short fields from four or five matches

Select k matches and set B=sum b_i. Useful exact scalars under these definitions are B²=37k+2(18 choose(k,2)−W), B·1=−33k, B·D_T=24k, B·d=16k, D_T²=60, d²=32, D_T·d=0, D_T·1=−44, d·1=0. These follow from the labeled coordinates or b_i·b_j=37−r_ij and the station identity D_x·b=7b_x+2a for charge a.

For k=4, B−D_T−2d+1 has charge −1 and squared norm 27−2W, so charge-one minimum 21 improves the block result to W≤3. For k=5 the two fields

    V_P=B−D_T−2d+1,     V_H=B−D_T−3d+1

have charge +2, squared norm 30−2W; they differ by d. Their values are +1 on their own diagonal, −1 on the opposite diagonal. For an all-long five-set W=0,1,2, so these are actual 230,228,226 respectively. The [short-shell unit theorem](https://github.com/mxym/math/blob/main/research/conway-99/unpublished-neighbor-sieve/short-shell-moments.md) gives unit coordinates in all three cases. On the 4,12,12,51 variable blocks their common values are 3−k_x,2−k_x,2−k_x,1−k_x, where k_x counts the chosen L_i containing the station. They take respective values −1/0 or 0/−1 on Y/Y'. In particular at W=2 there are no further positive entries, and the true 226s have *both* opposite entries negative, not zero.

Let J be the number of squares containing an all-long five-set. Select one witness on each, and write J_0,J_1,J_2 for its disjoint W classes. Every active square uses two opposite-zero 226s. In addition each W=2 witness uses two distinct opposite-negative 226s. A true 226 has only two positive sites; this pair determines at most one physical square, so 2S+2J_2≤G226. A 228 has three positive sites and at most three possible positive pairs; a 230 has four and at most six. The two marks assigned to one witness are different, and across all witnesses each physical mark can be charged at most once per positive pair. Hence 2J_1≤3G228, 2J_0≤6G230. In particular 2(S+J)≤G226+3G228+6G230.

In a square with m matches and no all-long five, the graph of short pairs has independence number at most four; in the remaining squares it is at most five. Turán gives at least T_k(m) short pairs on its m matches, with k=4 or 5 accordingly. Each occurs on two distinct diagonals without reuse across squares. Since 2T_k(m)≥m²/k−m, Cauchy gives N+E≥E²/(4S+J). The trivial J≤S and the joint prices just proved give the first global bound.

## Rank 38: one of the five-long distance patterns is impossible

In the standard six-dimensional square-determinant native residue space of [rank-38 physical 337s](https://github.com/mxym/math/commit/370028d0a0198c81d44cec4abd8ad7a69cfeb109), consider z_i=(b_i+c_i)/2+1/3. Denominators are invertible at seven. Each z_i has real square 18 and z_i·z_j=18−r_ij; all are perpendicular to d, whose square 32 is 4 modulo 7. They therefore lie in a nondegenerate five-dimensional residue space of square determinant. For the five-long case the complete excess patterns over all 19s are: none, one 20, one 21, two incident 20s, two disjoint 20s. Their Gram determinants mod 7 are respectively 0,1,0,1,5. Thus the last pattern is impossible. With one 21 the Gram rank is four and its kernel is spanned by the difference of its endpoints. The five vectors cannot span all of the nondegenerate five-space (their Gram is singular), hence span a nondegenerate four-space and that difference actually vanishes in residue. The corresponding pair of b_i therefore differs by a true neutral *native* line of square 42. No assertion that any of the remaining patterns is realized.

Reproduce with `python -I verify.py` (integer square profiles, coordinates, small Gram determinants and ranks, exact fractional relaxation).
