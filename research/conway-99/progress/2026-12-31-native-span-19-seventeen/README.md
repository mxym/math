# Any nineteen native Hoffman sets span at least seventeen dimensions

Zhang, Yongxian

**Theorem.** At station 7-rank 38 in a hypothetical Conway graph, any 19 distinct original-native Hoffman 22-sets have centered real rank at least **17**. Also any 21 have rank at least **18**. The selected labels need not be the entire family. The bounds impose no restrictions on the marker palette.

The obstruction at nineteen uses the simultaneous membership pattern at just one of the 99 stations. The last 96 residual Grams are not rejected on positivity: their only possible external relation would require a subset of the coefficients −1,1,1,5,5 to have sum three.

## Tight kernel at nineteen

Form the integer matrix C with columns 9χ_i−2·1, where χ_i are the indicators. Its binary reduction is the incidence matrix. Write D for its binary kernel. We use these established inputs at rank 38:

* Each nonzero word has weight six, eight or at least twelve, and there is [at most one six](../2026-12-31-native-global-small-span/). A [six excludes every octad](../2026-12-31-native-six-excludes-eight/).
* Octads are of a single type by [no mixture](../2026-12-31-native-octads-no-mixture/). There are at most [two matched](../2026-12-31-native-at-most-two-matched-octads/) or [one bipartite](../2026-12-31-native-at-most-one-bip-octad/) octads. Two matched octads have intersection at most two, and a [disjoint pair exhausts sixteen labels](../2026-12-31-native-disjoint-exhaust-16/).

For a binary subcode of dimension k on n labels, the sum of weights is at most n·2^(k−1), by examining each coordinate separately. At k=4 the lower bound is 15·12−8=172 without a six, or 15·12−6=174 with a six. Both exceed 21·8. Thus at n=21 the binary rank is at least 18, and so is the real rank.

At n=19 suppose the real rank is at most 16. Then dim D≥3, hence exactly three by the same argument. The real and binary ranks are both 16. The seven nonzero words sum to at most 76. A six would require at least 78. Therefore the weights are 8,8,12,12,12,12,12 with equality in the coordinate count. The octads intersect in two, since they cannot be disjoint or intersect in one (their sum would have weight fourteen). They have the [joint matched population](../2026-12-31-matched-octads-joint-population/).

Every binary relation lifts to an integral real relation of C: reduce the saturated integer kernel modulo two. Its dimension after reduction is three, since an even integral relation is twice an integral relation. Its image therefore equals D.

## The fourteen-label core

Use the joint theorem's labeling. The seven pairs are (0,1), (2,5), (3,6), (4,7), (8,11), (9,12), (10,13). The first is the intersection. The core has centered real rank twelve. Write N for its singleton graph: edges mean intersection one, other distinct pairs intersect in eight. Each exterior label has one of twelve possible singleton signatures and meets exactly one member of every pair in one station.

Use the two octads as the first two generator rows and any independent third row. For every nonzero binary column a, character inversion gives its multiplicity
~~~
 −(1/4) Σ_{s≠0} wt(s) (−1)^(a·s) = 3 + (−1)^a₁ + (−1)^a₂.
~~~
Indeed each position contributes half of one minus its sign character to the weight function. Thus the two shared positions have different third bits and all five external positions have third bit one.

With U the intersection matrix, write H=(9U−44J)/7, a positive multiple of CᵀC. For the coordinate sum b of any matched pair, Hb=18b−1: inside the pair the entries add to 17, elsewhere to −1. This is also true on exterior rows. Consequently for any real kernel vector w each pair has coefficient sum S=(Σw)/18. By lifting, the third generator must take exactly one position from each pair, since its two bits on the shared pair sum to one modulo two. Write δ for this core transversal.

## Five exterior labels

Write the full singleton adjacency in blocks [N X; Xᵀ A]. It annihilates the binary kernel as it is U modulo two. Thus over the binary field
~~~
 X1 = Nδ,       A1 = Xᵀδ .
~~~
Sort the five columns of X, allowing repetitions. Over all 128 transversals Nδ takes just two values and determines the parity paired with each of the twelve signatures. This leaves 240 signature multisets. For each, choose the six bits of A among the first four vertices; the four remaining edges are forced by the parity equations. The last parity is checked as well.

Project the five centered columns off the core. The residual Gram in the H normalization, multiplied by 11/3, has diagonal 52 and entries
~~~
 (44−11 h_iᵀ c_j)/3 − 33 A_ij
~~~
off the diagonal, where h_i=4·1−9X_i and H_core c_j=h_j. The checker uses exact rational lifts, checks the equations and integrality, then applies integer Schur elimination. Of 15,360 matrices, 11,052 are indefinite, 3,456 have rank five, and 852 are positive semidefinite of rank four. Only the last group could give total rank sixteen. Because the third generator lifts to an integer relation whose external entries are all odd, the primitive integral generator of the one-dimensional residual kernel must be odd at all five positions. Cofactors leave 96 possibilities. In every case the exterior coefficients, after choosing sign, scaling and reordering, are
~~~
 z = (−1, 1, 1, 5, 5).
~~~

## A missing station

Lift this normalized residual relation to a real relation w on all nineteen labels. The seven pairs contribute 7S, so Σz=11S and S=1. The [joint population](../2026-12-31-matched-octads-joint-population/) requires a station belonging on the core to exactly labels 8 and 11 (mask 2304, multiplicity one). These are a matched pair. At this station Cw=0 requires the sum of the coefficients at all memberships to be 2Σw/9=4S. Subtracting the pair contribution leaves 3S=3 to be supplied by a subset of z. Without a five the sum is at most two; with one it is at least four. This contradiction proves the theorem.

Run `python3 -IB check.py` in the repository, or pass the earlier matched-octads-joint-population directory as the only argument. The standard-library checker verifies the input digests and regenerates the required membership population. No optimizer or large precomputed output is used.
