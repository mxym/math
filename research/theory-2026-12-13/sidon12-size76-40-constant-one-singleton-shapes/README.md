# Saturation and the three remaining singleton shapes for the 16-cell

Assume the [fourteen-position hypotheses](https://github.com/mxym/math/blob/169bd02b7e4f00eb0717e6f9e4c0699b196033ea/research/theory-2026-12-13/sidon12-size76-40-constant-one-fourteen-positions/README.md) with **cell sizes 16,8,8,8**. Thus we are in the 76-point binary Sidon problem in dimension twelve, width at most 45, nonzero sum g, polar rank ten, q(a)=0 at the nonzero radical element, split 36+40, projected 40-side rank two, λ=1/8, Z empty, L identically one. We give necessary shapes, not an exclusion of this profile.

The 40-list on Y has exactly three doubletons, no tripleton. Write P for the 16-cell. Its doubletons have opposite ξ signs and cancel in its signed transform. Denote the remaining singletons by C and put A=im M_P, a four-space of K. There are two alternatives:

* r_P=6: all three doubletons lie in P. Its ten singletons occupy either one coset of A, or two cosets with six and four points.
* r_P=10: two doubletons lie in P and the third lies in the eight-cell with r=6, with equal signs in that smaller cell. The twelve singletons of P form three affine planes in three distinct cosets of A. Exactly two of the three plane directions have direct sum A; the third meets each of those directions in a line.

## 1. Common high-set parity

Keep the [constant-one partition notation](https://github.com/mxym/math/blob/ba85260baf9fbd4bd3a06c7afe0cc5c08ce9acc5/research/theory-2026-12-13/sidon12-size76-40-constant-one-partition/README.md). In particular vᵢ are the ξ-weighted transforms on the common six-space K*, gᵢ=vᵢ/4 mod 2, p=(1+s)/2, and Dᵢ is the affine flat with indicator gᵢ+p over the binary field and normal plane Eᵢ. The rᵢ count the positive s positions on Dᵢ. The plane pairing is B(x,y)=⟨J⁻¹x,y⟩ with J the polar matrix of p. By the fourteen positions all four Eᵢ are nondegenerate under B; hence every Mᵢ has rank four, and the rᵢ are 6,10,10,10 in some order. For rᵢ=10 denote by nᵢ the sole negative position of Q+aᵢ on Eᵢ, where ŝ=8(−1)^Q and Dᵢ has selector aᵢ.

Put Hᵢ={t: |vᵢ(t)|=8}. The Hᵢ are disjoint subsets of Dᵢ∩{s=+1}. Write H for their union and hᵢ for their sizes. As integers ∑gᵢ=1+2p. Summing the identities vᵢ²=16gᵢ+64·1_{Hᵢ} and inverting on K gives

    40δ₀ + 2ℓ⁻ = 32δ₀ + 2(−1)^Q + widehat{1_H}.                       (1)

Here ℓ⁻ counts the unordered pairs of distinct indices in the same cell with given K sum, weighted by the product of their ξ signs, and hats denote unnormalized transforms. The factor 32 comes from (1+2p)=2+s and the division by four after inverting the 16 term. By [projected occupancy](https://github.com/mxym/math/blob/ffd93177f65da3fcae5755227fe54bcf472d77d5/research/theory-2026-12-13/sidon12-size76-40-positive-repeat-cut-identities/README.md) the parity of ℓ⁻ is one everywhere on K, including at zero. Thus the transform of 1_H is divisible by four. Evaluating first at zero and then subtracting each other value shows

    |H| ≡ 0 mod 4,          XOR H = 0.                                 (2)

The positive section on a selector flat Dᵢ of size rᵢ=6 is a six-point cap (no four distinct points of sum zero). Indeed the restriction of s there has nondegenerate polar form, since the directions of Dᵢ are the annihilator of a nondegenerate plane. On a four-space the sign transform has magnitude four, so the six-point indicator has transform of magnitude two at each nonprincipal frequency. Squaring and inverting yields two ordered pairs for every nonzero displacement, proving the cap assertion. Its sum is zero, for instance by the even number (6±2)/2 selected by each nonzero functional. For rᵢ=10 the positive section is the complement of such a cap, so also has sum zero.

## 2. Exact use of the three coincidences

Write ρᵢ for the number of coincident pairs in cell i and mᵢ for their signed count, with the convention in (1). The total ρ is one or three. By the partition proof, an eight-cell with r=10 is injective (h=0), or has one equal-sign doubleton (h=2). In the latter case its projected affine direction has annihilator ⟨J⁻¹nᵢ⟩, and Hᵢ consists of a translate of that line. An eight-cell with r=6 has one equal-sign doubleton (h=0) or an equal-sign tripleton (h=4). In the latter case Hᵢ is an affine plane by the same equality criterion for eight summands, and has sum zero. At most one eight-cell has any projected coincidence.

**When r_P=6.** All three smaller cells have r=10. Suppose one, i, has a doubleton. For each of the other smaller cells j its selector disagrees with that of i on a common nonzero vector. Any such disagreement must be at nᵢ. Indeed if the negative term belonged to j, the partition proof §4 gives a trivial-sheet magnitude eight for j at the corresponding inverse frequency. But i cannot vanish at such a frequency in ker Mᵢ, since its six distinct singletons in a translate of im Mᵢ have equal sign there. Consequently both other small planes contain nᵢ and both give the same selector value on it. They must coincide, since otherwise they would have just one common nonzero vector. Their two matrices Mⱼ are therefore equal. The sum of all four M is zero, so M_P=Mᵢ, hence E_P=Eᵢ by the rank-two difference from J.

Now (2) gives XOR H_P=J⁻¹nᵢ and h_P even. But the sum of an even number of points in D_P belongs to the annihilator of E_P; J⁻¹nᵢ does not, by nondegeneracy. This rules out the doubleton in a small cell.

Hence H=H_P. This is contained in a six-point cap, so (2) forces H empty. Parseval in P gives 40+4h_P=64+8m_P, so m_P=−3. This uses all three coincidences and they are all negative pairs. A tripleton cannot have three negative pairs, so P has three doubletons and no other cell has any.

**When r_P=10.** One eight-cell has r=6 and the other two are injective. Thus XOR H_P=0 and h_P is a multiple of four. Since D_P has ten positive positions and their sum is zero, h_P cannot be eight (two distinct omitted points do not sum to zero). Parseval gives 32+4h_P=64+8m_P, and ρ_P≤2 yields h_P≥4. Thus h_P=4, m_P=−2 and P uses exactly two opposite-sign doubletons. Its H_P is a plane because its four distinct points sum to zero. The r=6 eight-cell uses the remaining single coincidence.

## 3. The ten singleton case

In both cases C has the same signed transform v_P, binary sum and second moment as P, since its removed pairs cancel. Use a linear splitting K=A⊕E_P (the summands are B-orthogonal). A *block* is a fiber of the projection onto E_P. For any frequency on A, the four extensions differ by elements of A's annihilator J⁻¹E_P. Their inverse four-character transform gives the four signed block coefficients at that frequency. We use the actual indices and signs throughout.

If r_P=6, g_P is constant on this radical, by the derivative formula in §4 of the partition proof since Q+a_P is negative in sign on every nonzero vector of E_P. Thus at each frequency on A the four extensions are either all zero or all ±4. The nonzero set on A* is a ten-point support of a nondegenerate quadratic Boolean function: the quotient removes exactly the polar radical, and the original weight is 40. Four-character inversion at each such frequency gives either a single magnitude four and three zeros, or four magnitudes two, depending on whether the signs form a character up to overall sign.

All blocks therefore have even size. If the second inversion type occurs, every block is occupied and at least one has size two. Two signed points have nonzero transform on an affine hyperplane of A*, which would have to lie in the ten-point support. That is impossible since a three-dimensional direction cannot be totally isotropic for a nondegenerate alternating four-space. Thus every occupied block has size at least four and all its transform values are divisible by four. In particular each block has sum zero: the difference between its principal coefficient and any other coefficient is twice a signed count on the corresponding half, forcing even ordinary count there.

The sizes can only be 10 or 6+4. A six-point block of sum zero has no plane, since the other two distinct points cannot sum to zero. It spans its four-space by the fifteen distinct pair sums. The same applies to the complement of a ten-point block in its coset. A four-point block is an affine plane. In the 6+4 case its direction L is totally isotropic for B on A: the six-point matrix is M_P plus the plane matrix xyᵗ+yxᵗ for a basis x,y of L. It is nonsingular on A because the sextuple has one augmented dependency and is affinely equivalent to zero, a basis and its sum. Since B on A is the inverse form of M_P there, B(x,y)=1 would make this update singular (apply it to the covector corresponding to x under the inverse form).

## 4. The twelve singleton case

Suppose r_P=10. Here g_P is nonconstant affine on each coset of its polar radical by the derivative formula. Every frequency on A has exactly two extensions with signed magnitude four, and the remaining two give zero or magnitude eight. At most one eight can occur among them: D_P meets a coset of J⁻¹E_P in at most one point by nondegeneracy of E_P.

First the pair histogram of C is odd on exactly **one noncentral coset of A**. Indeed, using the signed within-C count and inverting v_P² gives

    12δ₀ + 2ℓ_C⁻ = widehat{g_P}/4 + widehat{1_{H_P}}.

The second term is divisible by four since H_P is an affine plane. The sign of g_P has transform of magnitude sixteen on an affine four-space of direction A, and zero elsewhere. That four-space misses zero as g_P is balanced. Hence the first term is two modulo four on exactly that four-space and zero modulo four elsewhere. Signs do not affect this parity.

At each frequency on A, two entries ±4 in the four extensions invert to block coefficients of magnitude two in two positions and zero in the others. If there is also an eight, it adds ±2 in every position; then two magnitudes two remain, and the other two are zeros or fours. In particular all block sizes are even. The four blocks have a common sum T in A: the cross terms of the binary moment between A and the two quotient coordinates vanish since the moment image lies in A. Hence each label half has sum zero; together with total sum zero this yields a common sum.

For a signed block coefficient F, its half modulo two is an affine function on A* with linear part T, by subtracting from its principal half the signed count on the half selected by the frequency. If T≠0 then every block has magnitude two on exactly eight frequencies. By Parseval its size equals two plus its number of fours (16 times its size equals 8·4 plus 16 per four). The four sizes are therefore either 6,2,2,2 or 4,4,2,2.

* In the first case all size-two blocks are pairs of displacement T. Cross sums of two such blocks have even counts everywhere. In each of the three nonzero quotient directions only the six-by-two part could give odd counts, with twelve choices, too few to supply all sixteen required odd entries.
* In the second case each size-four block spans an affine three-space, since its sum is T≠0. Its six pair directions consist of all nonzero directions there except T. The four-by-four cross list cannot give every direction of a coset once: the two three-spaces meet in dimension at least two, so their direction sets share a value other than T and zero, forcing a repeated cross sum. The complementary two-by-two list is even. Thus the odd coset must come from a mixed pairing of two four-by-two lists. Their sixteen entries must be distinct. Modulo ⟨T⟩ each four-point block projects to a plane (no pair has displacement T), and pairing with the two-point block fills both points above each element of a translate of that plane. The two planes in the three-dimensional quotient must be disjoint and therefore parallel. But then the second moment after projection modulo ⟨T⟩ is zero: the two planes have equal matrices and the doubled points from the small blocks contribute zero. Projection of a rank-four matrix by one dimension on each side has rank at least two. This is impossible.

Thus T=0. Each block has either all sixteen coefficients of magnitude two or every coefficient zero or ±4. Exactly two blocks have the former type, each of size four by Parseval. The other two sizes sum to four and cannot include two because distinct points do not sum to zero. Thus three affine planes and one empty block remain. Each nonzero quotient direction has exactly one participating pair of planes. Its cross sums are all odd precisely when the two directions have zero intersection, and all even otherwise. Exactly one such pair therefore has direct sum A. The third plane must meet each in a line, as claimed.

## 5. Literal controls

Run `python3 -BS controls.py` with assertions and compare controls.log. Three signed lists on K demonstrate the singleton shapes with the indicated magnitude counts and pair parities on nonzero directions. The script also checks the four-subset counts in the six- and ten-point quadrics and all pairs of three-space directions in a four-space through a fixed T. These are local controls only. In particular no projected doubles, common W lifts, or full Sidon extension are asserted for these lists.
