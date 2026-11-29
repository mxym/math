# Uniformity gaps for arbitrary logical deficit in Pauli readout

For an isotropic space L of commuting Pauli checks of rank n−k on n standard odd-π/8 magic qubits, let p be the joint syndrome distribution. If it is not exactly uniform, then

    χ²(p || uniform) ≥ 2^−min(n,2^(k+1)).

The largest relative probability error is at least the square root of this bound. The result concerns all syndromes and is independent of the selected branch. The bound is sharp for k=0,1,2 in dimensions n≥2,4,8 respectively, by explicit padded examples. A deterministic algorithm tests exact uniformity in time n^O(2^k) (polynomial for each fixed k). This does not in itself give a deterministic readout algorithm at k≥2.

## 1. Pair choices and hereditary distance

As in [the one-logical stability theorem](FactorGlobalSyndromeStability.md), at each site independently choose a Y or a Z axis, and let D_τ be the linear span of the corresponding local unsigned axes. Call τ good if L∩D_τ=0. At equal weights Parseval yields

    χ²(p || uniform) = E_τ [2^dim(L∩D_τ)−1] ≥ Pr[τ is bad].

More generally one can take local pure inputs with zero X expectation and with nonzero squared Y/Z expectations y_i and 1−y_i. Giving the Y/Z choices those respective probabilities gives the same identity. Indeed, a check word with a local X has probability zero of belonging to D_τ, and for all other words its inclusion probability is its squared input expectation. Exact uniformity is precisely absence of bad choices.

Fix any good point in a coordinate subcube that contains a bad point. Take a set R of coordinates to flip, inclusion-minimal among subsets of the differences from this good point to some bad point. Hold all axes outside R fixed at the good point. Among the remaining m=|R| free coordinates, the unique bad choice flips all m. Restrict L to words locally contained in the fixed axes outside R and puncture those sites. This gives an isotropic space L' on m sites, of rank d'≥m−k: each fixed site imposes one linear constraint, and a word in the puncturing kernel would give a collision at the original good point. Symplectic products of the discarded labels already vanish (at each discarded site both labels lie on the same axis). Intersections with a free choice correspond exactly to the original intersections on the specified subcube.

Swap the local Y and Z symbols as necessary to send the good point to all Z. Then the bad point is all Y. Every nonidentity word in that bad intersection must be supported on all m sites; an identity at any site could be changed to Z there and still collide, contradicting the minimality of R. There is therefore precisely one nonidentity word in the bad intersection, Y on every site. Now exchange Y and Z at all the free sites. After this change L' has a unique nonzero pure Z word h=(0,1^m), and the only bad choice is all Z. These exchanges fix X and preserve the symplectic form.

## 2. Binary types limit the minimal number of flips

Work in the final orientation of L' above. Write k'=m−d'≤k. The binary X-label image D has dimension d'−1 since its kernel is spanned by h. Isotropy with h makes D a subspace of the even-parity hyperplane. It has a check matrix R_D with k'+1 independent rows, the first row being 1^m. Thus its m columns have at most 2^k' different binary types.

Choose linear lifts of the X labels, writing the two words over each x∈D as (x,Bx) and (x,Bx+1^m). B can be taken symmetric: on D the bilinear entries of any lift are symmetric by isotropy, and can be extended symmetrically in a basis of the full binary space. If two different coordinates i,j have equal columns of R_D, then x=e_i+e_j belongs to D. If they additionally have equal B diagonal bits, then

    (Bx)_i = B_ii+B_ij = B_jj+B_ji = (Bx)_j.

Use either the lift or that lift plus h to make these two entries 1. The resulting word fits the choice of Y on i,j and Z elsewhere. This is a second bad choice, a contradiction. Consequently each column type appears at most twice, and m≤2^(k'+1)≤2^(k+1).

This proves the following hereditary assertion in every dimension: in any subcube with a bad point, every good point is within 2^(k+1) flips of a bad point in that same subcube. It does not bound the full Pauli weight of a witness in the original space; the puncturing step is important.

## 3. Density and an explicit classical recognition procedure

Use the elementary cube density lemma from [the earlier stability theorem](FactorGlobalSyndromeStability.md): if a nonempty bad set has hereditary distance at most w, and both values of each coordinate are selected independently with probability at least η>0, its measure is at least η^min(n,w). For completeness split on one coordinate. If both halves contain bad points, apply the same assertion inductively. If one half is all good, reflect any good anchor from the other half into the all-good half and apply the property on the extended subcube. Every bad point found must cross the fixed coordinate, so the bad-containing half itself has hereditary width w−1. Its probability is at least η. The width-zero and zero-dimensional starting cases are immediate.

For equal Y/Z weights this proves the stated chi-squared inequality, and the maximum relative error is at least its square root. The same proof gives the weighted lower bound η^min(n,2^(k+1)) for any local pure states as in §1 with uniform lower bound η on both axis probabilities.

A good axis point can always be found explicitly, without enumerating all choices. At a given site, at most one of the two one-site words Y or Z belongs to the current isotropic space (they anticommute). Choose an axis whose single-site word does not belong, restrict to that axis on the site, and puncture. The restriction is isotropic and the puncturing kernel is zero by the choice. Continue; at the end the punctured space is zero. This yields an axis tuple at which the original intersection is trivial, by the injective correspondences. All steps use binary linear algebra.

Use local Y/Z swaps to orient this good point to all Z, so the full space is an X-injective graph {(x,Bx):x∈D_0} with symmetric B. If there is any bad choice, the hereditary assertion gives one that differs from all Z at a subset of at most w=2^(k+1) sites. Its nonidentity collision word has X mask supported only there. A nonzero word can occur at some choice exactly when x⊆Bx coordinatewise. Thus one can enumerate all nonzero x of weight at most min(n,w), test their membership in D_0 and whether x⊆Bx, and accept exact uniformity iff all such tests fail. This is deterministic n^O(2^k) bit time using an explicit tableau; it does not require estimating an exponentially small syndrome or creating a hardware measurement.

## 4. Sharp instances and scope

For k=0, use two sites with a pure Z witness h=(0,11), X image D=span{11}, and B diagonal with bits 0,1. The lifted nonzero X label has unequal Bx bits and cannot occur in any axis choice, even after adding h; thus only h matches, exactly at the all-Z choice.

Independent copies of this block, one for each of k+1 components, can be combined by requiring their linear h-coefficients to be all equal (using the displayed lift as the complementary generator in each block). These k independent equations give rank n−k on n=2(k+1) sites. Since the only nonidentity word within a block that can fit any Y/Z axes is its h, the only nonidentity word of the coupled space that can fit is the sum of all h's. Hence χ²=2^−(2(k+1)). This gives equality in the claimed bound at k=0 and k=1, but generally not equality in the exponential-width formula.

At k=2 there is an exact eight-site example attaining χ²=1/256. Use h=(0,11111111), D determined by even parity and the two parity checks given by the binary bits of floor(i/2) for i=0,...,7, and the two lifts (x,Bx),(x,Bx+1^8) for each x∈D. The following symmetric B is given by its eight row masks, from least significant coordinate first:

    152, 22, 114, 121, 15, 44, 12, 129.

There are 31 nonzero masks in D. For each, Bx is nonconstant on supp(x), verified by the 31 exact binary tests in the replay. Neither lift can therefore match any axis choice; h is the only nonidentity match. The rank is dim(D)+1=6 and h has weight eight. For every larger n, append independent one-site X checks to any of these sharp instances, leaving the logical deficit, the divergence, and the relative maximum error unchanged. No sharpness assertion for k≥3 is made.

The [neutral-mixer compilation](FactorNeutralPauliMixer.md) gives the weaker, larger chi-squared bound 2^−k for arbitrary BQP while retaining a calibrated selected branch and the true quantum decision gap. Neither changing k there nor recognizing exact uniformity here replaces the missing deterministic simulation or a compiler into its known scope. The result supplies quantitatively where a global near-uniformity promise becomes an exact combinatorial restriction.

Exact replay: `python3 verify_factor_uniformity_gap_deficit.py`. It enumerates small isotropic spaces without imposing an X graph; independently checks axis tuple construction, puncturing and hereditary widths; then verifies the sharp examples and the general coupled-block family by binary ranks and collision counts.
