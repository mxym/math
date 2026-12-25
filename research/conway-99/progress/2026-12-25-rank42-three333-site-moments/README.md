# Actual three-333 intersections: 230 all-site integer separations on the N412 face

Zhang, Yongxian

This statement is conditional on the fixed determinant-49, rank-42 {026,228,230} face, no Fano, G335=G444=0, N=412, (M,S)=(0,1), with the unique extra 123 s. We give necessary conditions, not a nonexistence result for this endpoint or a construction realizing any survivor. All previous intersection-order conventions are as in [the pair spectrum](https://github.com/mxym/math/commit/81df9236fd992ac2fcceac867f91ac3cab0d3abd).

Take *three distinct actual* equitable 33-sets. Write k=(|T₁∩T₂|,|T₁∩T₃|,|T₂∩T₃|) in increasing order after renaming the sets, and h=|T₁∩T₂∩T₃|. Their pairwise signed residues and the eight nonnegative Boolean cell sizes permit 154 signatures k and 1130 pairs (k,h). True short fields leave 1101. **A further 230 are impossible by actual rooted-neighborhood counts**, leaving 871 necessary (k,h) on 148 k. For example:
* (12,20,20) requires h=10,11,12, not just h≥7 by set inclusion.
* (11,20,20) requires h=9,10,11.
* (5,17,17) requires h=3,4,5; (4,4,12) requires h≤2.

## Physical short-field sieve

Every true mark gives t=−1_T with charge 3, square 33, and a normalized signed residue c on c·c=1 in the anisotropic F₇² plane. Thus c_i·c_j≡k_ij−11 mod 7. All eight signed residues, repetitions included, are considered and all permutations of the three edges are induced by vertex renaming. The eight cell counts are recovered exactly by inclusion–exclusion.

Form each integer linear combination of t_i with coefficients in [−3,3] up to overall sign, then add e·1 to fold charge to [−4,4]. For initial charge a, square t this changes them to a−9e and t−22ae+99e². The coordinates at any root belonging to Boolean cell p are e−Σw_i p_i. Reject below the elementary floor t≥11|a| or at a missing shell on this face: nonzero neutrals below 22 or 024, charge-one 121/125/127, charge-two 222/224/226, charge-three 335/337, charge-four 444. This uses only necessary absences; the checker does not require every attempted short combination to catch a contradiction.

For folded squares ≤105 the checker also tests every populated cell, as well as translates by l d_x at *that same vertex* (l=±1,±2), using d_x²=23, v·d_x=7v_x+2a. The absolute 123s are the actual station fields and the unique extra s. The neutral 022,026,030,032 and charge-two 228/230 are unit by station translation and the true shell absences, as in the [shape certificate](https://github.com/mxym/math/commit/e72ea292f6095f7a2e281353f481250bfa3d2e66). Neutral 028 may have a double but cannot have two: at q_x=2, d_x−q is 123 with value +1 at x, so equals s, uniquely determining x. At q_y=−2 the same reasoning gives d_y+q=s; both signs simultaneously would imply d_x+d_y=2s, impossible by norms. A triple is impossible by a station shift. A true 333 is a negative indicator, and its intersection with each of the three original marks must be in the actual pair spectrum or 33 (identity). A 339 has coordinates −2,−1,0,1, with at most one −2; a 446 also has only these four values; see [the classification](https://github.com/mxym/math/commit/1fd5737997d2791f0865d0552f334f42ab20f9cc). Nothing here uses the withdrawn six-cover separator.

## All-root neighborhood moments

Let cell labels w range over all eight binary triples, n_w their known populations. For each root in cell w, let v_i be its physical neighbor histogram. It is nonnegative, sums to 14, has v_i+[i=w]≤n_i, and its marginal in mark T_j is exactly 6−4w_j. The verifier exhausts all such ordered rows by specifying the counts in 111, 110, 101 and 011; the other four are then forced. Within an actual pair core of size k=4,5 the internal degree is zero; for k=6 it is at most one. All these local constraints apply separately to each of the eight possible root cells.

The columns carry these 72 exact rows:
1. Eight actual root populations n_i.
2. For i<j, the sum of [w=i]v_j−[w=j]v_i is zero (edges have two ends).
3. For i≤j the sum of 2v_i v_j+[w=i]v_j+[w=j]v_i is 24n_i[i=j]+4n_i n_j, by A²=12I−A+2J.

For each of the three pair cores there are two further **upper** rows. For a root in that core with d neighbors in the same core, the entries d and binom(d,2) count twice the edges and once the centered wedges on summation. Use the corresponding pair bounds from the [actual outside-shape certificate](https://github.com/mxym/math/commit/e72ea292f6095f7a2e281353f481250bfa3d2e66); for a root outside this core both entries are zero.

Each stored 78-entry integer vector has nonnegative prices on the six upper rows, negative scalar product with the target vector, and nonnegative scalar product with **every** legal column at **every individual allowable root label**. Multiplying by the actual nonnegative histogram multiplicities gives a contradiction. No group action is taken on roots; no condition on one distinguished endpoint is extended to another by fiat. There are 41,282 such checks across 230 strict certificates. All values are arbitrary-precision integers. A possible histogram or surviving intersection profile does not produce an actual three-set configuration.

Replay: `python3 -I -B verify.py` in this directory. No dependencies, downloads, optimization solver or floating point are used in verification.
