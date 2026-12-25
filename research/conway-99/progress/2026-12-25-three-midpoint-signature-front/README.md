# The surviving three-signature middle-diagonal populations; the whole-graph Fano edge price

Zhang, Yongxian

Assume rank 38 and exactly the seven genuine families 016,020,121,125,127,226,337. A bucket is indexed by a nonadjacent positive pair P and an exact midpoint m of diagonal pairs of genuine 337s at P. The [older four-sign exclusion](https://github.com/mxym/math/commit/961092d2b74c42d80b89a2a85a007bc12068b427) allowed at most three antipodal pairs in each width-20/21/22 bucket. The borderline **three-pair** case now requires one of the following parameter rows. Signs may be flipped and the three pairs permuted. Rows and parameter values left here are necessary profiles, not graphs or actual buckets.

|width|the eight physical sign-class sizes, in lexicographic order from (−,−,−)|possible integer t|
|--:|---|---|
|20|5,5,5,5,5,5,5,5|5,6|
|21|4,6,6,5,6,5,5,5|3,4|
|21|5,5,5,6,6,5,5,5|4,5,6,7|
|22|5,6,6,5,6,5,5,6|2,3,4,5|

In particular the balanced width-20 four-eight-cycle extremum and the width-22 pattern with four or seven sites in each class are entirely excluded. The bound of three pairs does not become two. Separately, in this seven palette there are at most **210** actual Fano-width co-positive exchanges and at most **525** actual Fano rectangles over all positive pairs, not per pair.

## A whole-graph cap from the single Fano

The [physical one-Fano theorem](https://github.com/mxym/math/commit/a00dc81a96d0fcedc78604fb3ce306c58bd49415) applies at all ranks in the absence of true 024 and 230, with no assumption on 026. A co-positive radius-seven exchange gives a true 121 midpoint on a physical edge between one of the 70 ordinary Y sites and one of the 15 Fano-blind Z sites. Each Y sees exactly three Z. At a fixed edge write c=z+e/2 for its 121, with e=d_x+d_y and z the centered direction of square 12. By the [complete fourteen-orbit same-edge theorem](../2026-12-21-all-rank-two-direction-cap/README.md), two different projective directions at one edge must be orthogonal (no missing-family or rank assumption). Hence their difference c−c' would be a nonzero integral neutral norm-24 field, necessarily unit by a one-station shift at any hypothetical double. This is absent. Thus each physical Y–Z edge has at most **one** reflection pair. Only one member can be used with the single Fano, and the midpoint and Fano determine both 337s. This proves E7<=min(210,G121/2). If no Fano exists E7=0. No bound on ordinary 026 or on source direction multiplicities is needed.

The preceding proof gave at most six Fano exchanges for any fixed P and a physical direction graph: the sum of both Fano rectangle classes (7,10) and (7,11) is exactly sum_P binom(n_P,2) where n_P counts these exchanges. Packing at most 210 into groups of at most six gives 35 binom(6,2)=525. These are rectangles, not twice their number in diagonals. The [physical short-source demand](https://github.com/mxym/math/commit/370028d0a0198c81d44cec4abd8ad7a69cfeb109) therefore forces at least **17,231 non-Fano actual short pairs** for S=0 and **17,842** for S=1. None of these are counted by seeing only another formal sign word.

## Three exact physical signings

Let U have the 2w half-integral stations of m. Write the three antipodal pairs as m±v_a/2. Each v_a is a signed unit neutral −4 field on U and zero outside. The two binary-leg fields (v_a±v_b)/2 have independent positive and negative shores at these widths: their half-width is 10 or 11 and adjacent same-sign sites would station-shift to an absent true 228 or 230. So neighbors in U agree in at most one bit of their three-signature z. On U, A v_a=−4v_a implies a vertex has the same number r of neighbors agreeing in each bit; the three sets are disjoint. Its neighbors in the three labels two flips away each number r, and in the opposite label 4−r. In particular its internal degree is 4+2r.

Outside U let C be the 35−w common negative sites and O the remaining 62−w ordinary zero sites; P consists of the two common positives. On U the midpoint has value −1/2. Its charge-three field equation gives the C neighbor count p+2−r at a site with p neighbors in P. Here p<=1 as both common neighbors of P are in C. Hence 0<=r<=3. Put t equal to the sum of r at label (−,−,−). Edge balance to the labels two flips away makes the same number apply throughout its four parity classes. On the other parity the sum is t−4(n_0−n_7), since all opposite-class edge counts 4n_z−sum r agree in the two directions of each pair.

The inner products of signings are zero at widths 20,22 and ±2 at width 21, by the real short-leg widths. Neutrality makes all first sign moments zero. Thus 8n_z is the sum of 2w, the three pair moments times their sign characters, and one last integer times the triple character. Test that last moment from −2w to 2w. Quotienting by signed permutations of the *three named fields*, not any graph automorphism, gives 6,11,6 candidate histograms.

For every such histogram the following is an integer proof using nonnegative counts of physical vertex types. A station column is its class i and vector d of neighbor counts to the eight sign classes and P,C,O. For an exterior point the first eight counts x have zero first sign moments. Write 2k=sum x. At P the remaining counts are (0,10−k,4−k); at C they are (p,2+p−k,12−2p−k) with p=0,1,2; at O they are (p,6+p−k,8−2p−k) with p=0,1. All follow by degree 14 and the m equation. Internal rows use the preceding r,p formula. No class occupancy may exceed its available sites (exclude the station itself). For each actual count vector sum the indicators of class i to its known size N_i; for a<b impose symmetric edge totals from a to b; for a<=b the column contribution
~~~
d_a(d_b−[a=b])+[i=a]d_b
~~~
has total 2 N_a(N_b−[a=b]). This is the SRG common-neighbor law on distinct ordered sites, including the direct edge. The final optional row counts r only at (−,−,−). The file set gives **29 strict integer separating rows** over the 23 initial histograms. For each all-profile exclusion or excluded lower/upper endpoint, the checker rebuilds *every* physical local column and checks a nonnegative dot on it and strictly negative dot on the target. At interval endpoints the coefficient of t has the correct sign for the entire excluded half-line. No floating arithmetic or assumption of integer realizability after a cut is needed. The intermediate survivors and t intervals are printed by the checker.

## The physical four-block condition and the remaining exact cuts

Pair each sign bin with its opposite; on the resulting four disjoint blocks define S_i to be the triple-sign product on that block, zero elsewhere. For any two blocks S_i−S_j is one of the six signed true legs up to orientation: each v_a is a sum of signed block indicators, and the three coefficient rows are the three distinct balanced two-plus/two-minus rows of a 4-by-4 Hadamard matrix. In particular at w=20 each block contains ten sites and any three differ by the three true 020s of a physical product-ten triangle. The block on class 0 and its opposite has 4n_0−t internal edges. At n=(5,...,5),t=4 this is 16, contrary to the [complete density-sixteen exclusion](../2026-12-23-last-seven-020-A2-no-density16.md). Separately whenever t=1 all four bins of its parity have precisely one r=1 site; each such site must meet the unique active site in each of the other three bins. This is an impossible K4. This disposes also of the t=1 cases at widths 20 and 21.

For reproducibility the remaining short-field exclusions are described explicitly. Let D=3I−A, M=2m and X_z denote the eight physical classes. Use fields of the form
~~~
V=(sum_z a_z D1_Xz + sum_i c_i v_i + g M)/4 + b*1 + h D1_K .
~~~
Here K is a stated set of stations in a single sign class. Each field is integral when a_z=k H_z mod 4 for H_z=z_1 z_2 z_3, all c_i=k mod 2, and g=sum(c_i)−k mod 4. Indeed on U the D-image of the triple parity has value (7−4r)H_z, M=−1, and adding each coefficient produces the stated congruence. Outside U the sum of every adjacent sign coordinate is zero, and the number of U neighbors is even. The identity H_z=sum z_i−2 modulo four gives zero for the neighbor sum of H there; both M and g are even there/in the coefficient respectively. D1_K and 1 are integral. Each V therefore has the graph field equation with its computed integer charge. The Gram computation uses D²=7D+2J, Dv_i=7v_i, DM=7M+12*1, M²=148−2w and M dot v_i=0. For x in K the local r describes every needed evaluation, and K is independent.

At w=22,n=(4,7,7,4,7,4,4,7),t=0 take
~~~
a=(-4,-4,0,-4,4,4,4,4), c=(-24,-4,4), g=0, b=1, h=0.
~~~
This gives charge −2 and cost 28, impossible because raw 228 is necessarily unit and absent. At w=21,n=(4,6,6,5,6,5,5,5),t=5, use K in label index 1 (indices 0 through 7). The three data rows below list its size and total r, the coefficients and the resulting charge and cost:
~~~
1,0   a=(1,3,3,1,3,1,1,3), c=(-1,-1,-1), g=2, b=3, h=-1  -> -3,31
1,3   a=(1,-1,3,1,3,1,1,3), c=(-1,-1, 3), g=2, b=2, h= 1  ->  2,30
3,3   a=(1,3,3,1,3,1,1,3), c=(-1,-1, 3), g=2, b=2, h=-1  ->  4,40
~~~
The first and last violate absolute mass 11 times the absolute charge. The middle is the absent raw 230 (unit automatically). Thus no site in this six-site bin has r=0 or 3. Its total r=9 forces exactly three sites at r=1 and three at r=2; the former triple is the last contradiction. Collecting these cuts gives the initial table. Other arithmetic possibilities need not embed.

At fixed P,U there cannot be two actual different exact midpoints admitting at least two antipodal pairs in the seven palette. Every neutral signed eigenfield supported by all U is compatible with any such actual midpoint: both sign choices give integral genuine 337s with unchanged positives. Choose two signings; their common and opposite parts are two disjoint nonzero true legs. Two different midpoints on this same P,U would then give both full rectangles separated by a third nonzero difference outside U, hence an actual same-P three-cube, prohibited by [541307c5](https://github.com/mxym/math/commit/541307c5df7be12b09d22f91287972dc88efca0d). This does not identify midpoints with different positive pairs. None of the results establishes graph nonexistence.

Run python3 -I -B verify.py. No packages or solvers are used.
