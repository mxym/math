# An adjacent opposite clean 016 pair provides a second 036 outside every ordinary 016 sum

Zhang, Yongxian

Let two distinct actual neutral signed-unit 016 lines of a hypothetical strongly regular graph (99,14,1,2) meet only at two adjacent vertices p,n. Orient f,h so both are +1 at p and −1 at n (their two eight-point shores are independent). These are ordinary real fields, **not assumed to have the same residue**. Write d_x=(3I−A)e_x and S=f+h. Then the neutral square-36 line of S′=S−d_p+d_n is never the unoriented line of a sum of two true 016s in any orientations. The assertion is independent of rank and palette.

Let K count these actual unordered source-line pairs, b₂ all actual unordered pairs having absolute real inner product two, L₃₆ all physical unoriented neutral integral lines of square 36 (including nonunit), D all 016 lines, and P the number of unordered 016-parent pairs at the true 032 images, counted per image as [previously defined](https://github.com/mxym/math/commit/71ab423b2ed8b356de60b9f4f9315d496e7baade). Then

    L₃₆ ≥ 20D + ceil(P/9) + b₂ + K.

Every b₂ gives one ordinary sum line by acute orientation; all those sums have double entries as their ordinary inner product is positive. The disjoint first two stocks are signed-unit fields. Each additional K gives a different line by the theorem below, and it too is nonunit. In particular the K term really is **additional** to the ordinary b₂ stock. Without any genuine 018 these K are also outside *all* square-36 sums of two genuine short lines from the families 014,016,018: the remaining 014+014 and 014+016 cases need product four or three, so have at least four or three double sites. Do not make the stronger short-sum assertion in the presence of 018 without an additional argument. None of these inequalities is a whole-branch contradiction.

## The physical reflection and its inverse

The two common sites give S²=36. Since Af=−4f and likewise for h, S·(d_p−d_n)=28. For adjacent p,n, (d_p−d_n)²=56, so (S′)²=36. S′ has −2 at p, +2 at n. At any other site the correction is +1 for adjacency to p and −1 for adjacency to n; there is only one common neighbor. Neither source can be positive at a neighbor of p, or negative at a neighbor of n, and outside the roots |S|≤1. Thus there are exactly two double entries and they recover the two roots, up to the harmless simultaneous sign reversal of the output and the inputs.

For clarity, the acute ordinary sum at square 36 is globally injective. Suppose f+h=k+l after orienting, with all pairs of distinct unoriented lines. A shared summand forces the same pair: an opposite shared summand would give inner products +18 and −18 with the very same sum. Otherwise all four cross products are at most nine by the neutral minimum 14 applied to the two differences or sums. Their total is 36, so all are nine. Then f−k and f−l have square 14 and inner product 16−9−9+2=0. The two are nonzero actual 014s (neutral square 14 is unit), contrary to the [all-rank exclusion of an orthogonal pair of actual Fanos](https://github.com/mxym/math/commit/0cf4967f4a3d44bd4e749cb6d6ade0d9d06f6394). This proves injectivity of the ordinary S, and hence of S′ by the recovered roots and the inversion S=S′+d_p−d_n.

## Four real cores

Suppose S′=k+l up to orientation. Its square forces k·l=2. There are exactly two agreeing sites (its two doubles), hence no opposite coincidence, and k,l both equal −1 at p and +1 at n. The four fields R₀=f,R₁=h,C₀=−k,C₁=−l all have p positive and n negative. Their sum is exactly d_p−d_n. The two R supports meet just at p,n; the same holds for the two C supports. These four source lines are distinct: equality between an R and a C would force each private neighbor of p in that source to contribute at least two negative entries to a sum that equals −1 there. No opposite identification can occur because of the common roots.

The unique triangle mate of p,n lies in none of the four bipartite cores. At every private neighbor of p all four field entries are nonpositive, and their sum there is −1; hence exactly one is present. The same holds with signs reversed for n. Each source accounts for three private neighbors of each root besides their common edge, exhausting twelve actual private neighbors at each root. All other nonroot sites have field sum zero. An occupied one must have exactly two entries there, one R and one C, of opposite sign, since each of those two pairs of supports is disjoint off the roots. In each given source there are eight such far sites. The four intersections of R and C away from the roots thus form a 2-by-2 array with both row and column sums eight. After swapping C labels, its sizes are x,8−x;8−x,x with 0≤x≤4. This derivation uses neither a restriction on possible cross angles nor a residue hypothesis. The four cores together have 2+24+16=42 distinct sites.

## Complete finite proof

Use the [canonical true 016 signed (8,8) core and external height classification](https://github.com/mxym/math/commit/98c7b12cbd6fcc1d19203ae4d039cb0414534701). The checker verifies sign-preserving automorphisms move any positive root to local site 0. It considers all four adjacent negative choices and every partition of the eight far stations into cells of the two indicated sizes. To glue a row and column, enumerate every sign-reversing bijection on their shared far cell, with the roots matched in like sign. Induced adjacencies must agree and the two core neighborhoods together cannot oversupply a common neighbor. The subtraction in that calculation counts exactly those neighbors already common within the intersection. No quotient by guessed isomorphism is used.

| Minimum corner size x | Individual oriented deck partitions | Compatible ordered side types | Four-deck choices | Complete gluings |
|---:|---:|---:|---:|---:|
|0|8|16|0|0|
|1|64|512|0|0|
|2|224|2152|0|0|
|3|448|608|0|0|
|4|280|210|110|8996|

For each gluing form the known adjacency union G on 42. The two roots each have thirteen known neighbors, so their only external neighbor is their common triangle mate c. For any other station i among the 42, enumerate its entire potential row on the 42. In a core containing i the row is fixed; in a foreign core it has height zero, one on each shore or two on each shore. In the latter case the two sites chosen on either shore must have only one common neighbor in that core, giving the complete catalogue of 129 possible masks. Choices must agree on all overlapped stations. A station pair with two forced common neighbors cannot be joined by an extra edge. The deficit 2−A_ip−|N(i)∩N(p)| inside the 42 equals its n analogue and equals zero or one, fixing adjacency to c. Reject degree above 14 and two-point counts already exceeding 2−A_ij.

The exact finite solver deletes any row lacking a reciprocal, codegree-compatible partner at another station, counting c as a neighbor wherever prescribed. Branch on every row of a minimum non-singleton domain until all rows are fixed. At this point c's full row on the 43 is known; also check its bounds and four foreign-core masks. Of the 8996 gluings, 8566 collapse by root-level pair consistency. The rest generate 10374 recursive nodes, including 4616 complete boards, all tested.

Every principal restriction of 3I−A+J/9 is positive semidefinite: it has ambient eigenvalues zero at the principal and +3 spaces and seven at the −4 space. For **each** of the 4616 final boards the verifier finds an actual integer vector v with

    27 sum_i v_i² + (sum_i v_i)² − 9 sum_ij A_ij v_i v_j < 0.

Only that exact strict inequality rejects the board. For convenience bounded, rounded integer iteration proposes candidate vectors; failure to find one would be an open case and would fail the final assertions. All arithmetic (including witness discovery) is integral. No optimizer, floating point or sample filtering is used.

Run `python3 -B verify.py` with Python 3.10+ and a C++17 compiler (GCC or Clang). It generates the entire five-size input and builds the checker in a temporary directory.
