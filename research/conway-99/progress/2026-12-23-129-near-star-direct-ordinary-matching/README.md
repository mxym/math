# Direct short ordinary differences at a common isolated positive root

Zhang, Yongxian

Work in the remaining rank-38 seven-type face (no genuine 018/026/024/228/230). A true 129 is an integral signed-unit charge-one field with square 29, nine positives and twenty negatives. Join two distinct such fields if they share an isolated positive root p and their closed stars agree apart from **at most one exchanged negative seat**, or, when all six negatives form three complete mate pairs, **at most one exchanged whole mate pair**. Both masks must have the same number of complete negative pairs. In this near-star graph there are the following matchings of ordinary differences h=f−g; the bounds do not count translated witnesses.

| upper bound on squared norm of h | lower bound on vertex cover | field-vertex-disjoint pairs |
|---:|---:|---:|
|46|142927|71464|
|44|122599|61300|
|42|92800|46400|
|40|33433|16717|

Each row is a separate assertion; the counts are not additive and the two fields in a pair need **not** have identical signed stars. Outputs h from different pairs need not be distinct. This is a necessity for this face, not its exclusion.

## Center and parent labels

At an isolated positive root p the 14 neighbors in seven matched axes have exactly six negative seats R and eight zeros. Denote by k=0,1,2,3 the number of completely negative axes, so there are 6−2k singly negative axes. In the −4 eigenspace representation, with ordinary (uncentered) coordinates, let μ_R be the projection center for this full signed star and write f=μ_R+v. All such residuals, across every R at p, belong to the same linear subspace orthogonal to every center difference; their squared lengths are s_k=(73−7k)/4. For completeness center f by +1/9. The eigenspace projector is (27I−9A+J)/63, and the restriction of its numerator Q to the fourteen neighbors has eigenvalues 36 (pair contrast), 18 (pair-constant contrast), 32 (constant). For centered data −r_a+1/9 with r_a=[a in R], the solution of Q_N λ=v_N is λ_a=(1−3r_a−r_a′)/72, a′ the mate. Multiplying out gives s_k=250/9−63 v_N^Tλ. The seven-axis link fixes the root evaluation itself by the eigenrow. Every exterior site is uniquely labeled by its two parents a,b on distinct axes (SRG codegree two); its ordinary center value is
\[
  \mu_R(x)=(u_a+u_b-4)/8,\qquad u_a=3r_a+r_{a'}.
\]
The exterior sum is −6 for each field and each center. For singleton flips within an axis the squared center distance is 7/2; exchanging a singleton to a previously empty axis costs 21/4; swapping full negative and empty axes costs 14. These follow either from the three link eigenvalues or by explicit summation of all 99 coordinate differences. The verifier independently sums the 14+84 coordinates (root difference zero).

## Pooling actual partial stars

At each root and for each k<3 delete one singly negative seat from the six negatives to get a five-seat base. Its k complete axes and 5−2k singleton axes are fixed. There are k+2 empty axes, and for each of these either seat is a possible extension, i.e. 4,6,8 full buckets respectively. At k=3 delete one entire negative axis to get a two-axis base, with five single full-axis extensions. Every pair of fields in one such pool satisfies the asserted near-star condition, even when their full buckets are different. The multiplicities in the four pool counts are exact:

| k | bases per root | number of bases used by each field at this root | quotient |
|---:|---:|---:|---:|
|0|672|6|112|
|1|1120|4|280|
|2|210|2|105|
|3|21|3|7|

The first column of counts is respectively C(7,5)2^5, 7 C(6,3)2^3, C(7,2)·5·2, C(7,2).

For a vertex cover of the threshold-T graph, every two fields outside the cover in one pool have ordinary squared difference ≥D=T+2 (neutral integral norms are even). Select m fields from one pool and let n_i count the fields with full mask i, so Σn_i=m. The total pairwise squared distance has the exact orthogonal expression
\[
 m^2s_k+\sum_{i<j}n_in_j\|\mu_i-\mu_j\|^2
        -\big\|\sum_{\ell=1}^m(f_\ell-\mu_{i(\ell)})\big\|^2 .
\]
The final term is at least the squared rounding cost of the 84 exterior entries of Σ n_i μ_i to integers with total −6m. This is an inequality, not an assumption that any rounded vector is attained. Find the cost exactly by taking floors and increasing the requisite number of them by one in order of smallest incremental cost; convexity and the target equal to the sum of the reals justify this minimum. All arithmetic in the verifier uses integers (with denominator 64 for sums of squares).

For k<3 the occupation vector is a list of k+2 unordered pairs (n_{axis,0},n_{axis,1}); order each pair decreasing and the list lexicographically decreasing. The permutations and flips of the blank axes merely reorder the 84 formal parent labels and leave the bound unchanged; **no automorphism of the actual host graph is assumed**. For k=3 simply sort the five multiplicities. Enumerate every ordered partition satisfying the stated order and total m. The table records the subset size m and the maximum of that exact upper bound over all occupancy choices, in increasing k order.

|D|m for the four partial-star types|maximal allowed aggregate squared distances|
|---:|---|---|
|48|6,4,3,4|1419/2,286,285/2,280|
|46|8,5,4,5|1280,905/2,258,444|
|44|11,7,4,6|2413,1795/2,258,652|
|42|21,9,5,8|8813,1491,821/2,1172|

Every entry is strictly smaller than D·C(m,2), so no such m-subset is possible. The verified whole-graph flag cap K is 99 times the dot product of the four m−1 values with (112,280,105,7), respectively **161469,222453,311850,489951**.

## From flag capacity to a matching

For any vertex cover C, write U for the total true129 stock and U4 for fields with four edges on their positive shore. True positive shores are matchings, so the outside fields use at least 3(U−|C|)−2U4 isolated root flags. The source 335 inverse gives U4≤10G335. In the same face the previously certified 144-coordinate inequality gives
\[
 U-\tfrac{20}3G335\ \ge\
 15282303343382464124859309714468072907194766571/
 77674074425465538398904777272086551709733 .
\]
This is the 97,651 equal-star cover certificate, not an evaluation at an example. Taking the ceiling after subtracting K/3 gives the cover bounds above. The endpoints of any maximal matching form a vertex cover, giving the asserted disjoint source pairs.

Replay: run the accompanying Python 3 verifier; only the standard library is used. The source scalar stock certificate is unchanged. No special limit on the ten complete-star extensions of a marked 016 is used or asserted here.
Independent exact replay: all four partial-star occupation caps, rounded squared-distance maxima, cover and matching counts reproduced in a fresh standard-library Python run. The scalar 144-coordinate stock certificate had already been independently verified.
