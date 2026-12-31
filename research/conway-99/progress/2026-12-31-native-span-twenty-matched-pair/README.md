# On twenty original-native labels, two binary octads force real dimension eighteen

Zhang, Yongxian

**Theorem.** Assume station 7-rank 38. Select twenty distinct original-native Hoffman 22-sets. If the binary incidence kernel on this selection contains two distinct words of weight eight, the real span of the centered indicators has dimension at least **18**. Equivalently a twenty-label selection of centered real rank at most 17 can contain at most one octad. In the latter case it must have a six or an octad, since seven nonzero words of weight ≥12 have total weight at least 84, above 80. We do not exclude the single-octad or six-word cases.

## The third binary row

Follow the [nineteen-label theorem](../2026-12-31-native-span-19-seventeen/) for notation, the short-word exclusions and integral lifting. Suppose rank at most 17 and two octads. The centered integer columns are C_i=9χ_i−2·1. Their real rank is exactly 17 by the nineteen-label theorem. Their binary kernel D has dimension at least three, and at most three by the weight-sum bound 172>20·8 on a four-dimensional subcode. Hence all binary relations lift to integral relations. The two octads are necessarily matched with two labels in common: [disjointness exhausts sixteen labels](../2026-12-31-native-disjoint-exhaust-16/), and the [matched-component theorem, Single intersection](../2026-12-31-native-matched-octads-matching/#single-intersection) rules out intersection one (324 arrays in eight orbits, each excluded on the 305 possible station marks). The [matched-pair theorem](../2026-12-31-native-matched-octad-pair/) then fixes the diagram at overlap two. Equivalently the pair classification of the [joint population](../2026-12-31-matched-octads-joint-population/) applies. Use its naming on the fourteen core labels. There are six exterior labels. None of this assumes that there are only twenty labels on the whole graph.

Take the two octads as the first two rows of a generator for D. Let the third row be (δ,t) on the core and exterior labels, with l=wt(t). The four words in its coset modulo the two octads each have weight ≥12. Their total is 28+4l since every core position occurs twice. Thus l=5 or 6. In particular we must not presume all six exterior positions occur in some binary relation.

The pair sums of δ have constant parity by the lifting and seven-pair identity in the nineteen-label proof. That parity is l modulo two: add the two singleton adjacency equations at a matched pair, noting that every label, including a member of that pair, has exactly one singleton neighbor in the pair. The result states wt(δ)+l is even. There are seven pairs. Consequently:
* For l=5, δ is a transversal. All four words have weight twelve.
* For l=6, δ is a union of pairs. Checking all 128 unions with the four coset weights ≥12 leaves the weight list 12,12,12,16. The core singleton adjacency applied to δ gives the all-ones vector, and every eligible exterior signature has odd product with δ modulo two.

## Complete signed lists

For each exterior column j let X_j be its singleton signature on the core. Each is one of the twelve previously proved possibilities. Use A for the singleton adjacency among exterior labels and N for its analogue on the core, so over the binary field
~~~
 X t = N δ,      A t = Xᵀ δ.
~~~
These follow by multiplying the incidence equations by their transpose. Sort the l active signatures and put the inactive label last if there is one. The 24 core renamings, which preserve both the singleton graph and every joint population count, may also be used; no physical graph symmetry is asserted.

For six active signatures their XOR is all ones. There are 520 multisets, 33 after the core renamings. Try all 1,024 edge masks among the first five labels for each, with the remaining edges forced by row parity. For five active signatures, the earlier nineteen-label computation gives the allowed XOR and all the required parities, including that of the inactive position against the five active ones. The five active residuals must have rank five by the nineteen-label theorem. Use the congruence below and identify equivalent orders of the five active positions and core renamings. This leaves 43 prefixes. Try each of twelve choices of the sixth signature and all sixteen edge masks with the required parity. Never identify the inactive column with an active one.

Use H=18I+4J−9A_full, with A_full the entire singleton adjacency. This Gram is a positive scalar multiple of CᵀC. The Schur complement on the external labels scaled by 11/3 is the integral matrix S of the nineteen-label proof (diagonal 52). It is positive semidefinite of rank five. An integral lift of (δ,t) gives a null vector of S congruent to t. Since S is integral with even diagonal, **tᵀSt is divisible by eight**: the difference from a null vector is twice an integer vector. For l=5 this condition uses only the five-by-five prefix.

Recompute the integral kernel of H by rational row elimination with denominators cleared. If its current three generators have dependent reductions modulo two, replace a participating row by half a dependent sum; this preserves the rational span and halves the lattice index. Once the reductions are independent they give the entire binary kernel. Check its weight list. At l=5 we also remove duplicates of the extended matrix under the same renamings, keeping the inactive label distinguished. The complete counts are:
~~~
 l    lists tested    congruence and PSD rank five    station tests
 5        8256                    1057                    117
 6       33792                     724                    237
~~~
The second column counts completed exterior graphs before the last filters; it does not multiply by the number of δ descriptions.

## Exact station inequalities

Let U be the ordinary 20-by-20 intersection matrix (entries 22,1,8). Append every six-bit extension of each of the 68 positive core marks. At an actual station with membership vector b the vector y=9b−2·1 must be perpendicular to the whole relation space. On an invertible principal index set I of H one also has y_Iᵀ H_II⁻¹ y_I ≤28 by orthogonal projection of the station direction. Use nonnegative population variables x_b for the surviving marks.

The equality rows impose the original core marks, then the exterior sizes and all intersections with earlier labels. The inequality rows impose the [three-or-four bound](../../unpublished-neighbor-sieve/shared-norm-18/hoffman-triple-eight.md) on each triple involving an exterior label and meeting pairwise in eight. For the listed integer vectors d with d_k=0 also impose the [whole-anchor inequality](../2026-12-31-matched-octads-joint-population/):
~~~
 81 Σ_b x_b b_k (bᵀd)² ≤ dᵀ [27H + h hᵀ + 18(u1ᵀ+1uᵀ) − 88J] d ,
~~~
where h and u are columns k of H and U. These conditions are necessary for the selected family whether or not it extends further.

The eight text fragments store one digest-checked compressed JSON list of integer witnesses. Each witness names its exact signed graph, the additional anchor directions, sparse multipliers, and the claimed deficit. The checker first proves coverage by deleting the named cases from the regenerated sets exactly once. Signed equality multipliers and nonnegative upper-bound multipliers give a negative right side and nonnegative coefficient at every eligible station. Only marks with negative combined coefficient need the last projection check; the code verifies the integer inverse product before using it. Of 275,965 relation-compatible marks across the 354 cases, 1,916 require this check, and every one exceeds the station budget. The 81,840 nonzero multipliers include 58 additional anchor directions; the smallest integer deficit is 71,428,287. This excludes both cases for l.

**Replay.** Run `python3 -IB check.py` in a complete checkout. In a partial checkout pass the directories of the nineteen-label theorem and the joint-population theorem, in that order. The standard-library checker does not run a numerical optimizer or rely on any floating-point feasibility result.
