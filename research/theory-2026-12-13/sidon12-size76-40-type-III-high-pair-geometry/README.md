# Type III: common geometry of two high eight-cells, excluding low 12+12

Keep the [nonconstant two-partition hypotheses](https://github.com/mxym/math/blob/b12894a26d1865d08642d50b3069dd43a650f4c3/research/theory-2026-12-13/sidon12-size76-40-nonconstant-two-partitions/README.md): a size 76 binary Sidon set in dimension twelve, affine width at most 45, nonzero sum g, polar rank ten, q(a)=0 at the nonzero radical element, split 36+40, projected 40-side rank two, λ=1/8, Z empty and L nonconstant. Assume **Type III**. By the [high sizes result](https://github.com/mxym/math/blob/120112887f7e5b0a1195f6669e586acf78e8c6f4/research/theory-2026-12-13/sidon12-size76-40-type-III-high-eights-forced/README.md), the two high cells (Dᵢ=0) both have size eight. The two low cells (Aᵢ=0) have sizes 12+12 or 8+16.

**We rule out 12+12. In the 8+16 case the projected affine dimension of the low eight must be four.** Neither possible dimension-four shape is ruled out here. This does not address Types I or II.

Use K for the six-space, F for an ordinary cell Walsh transform, v for a cell transform weighted by ξ, gᵢ=vᵢ/4 mod 2, L(t)=c+t(T), Sⱼ={L=j}, U=T⊥ and z=J⁻¹T in the cited notation. On any cell the ordinary parity qᵢ=Fᵢ/4 mod 2 has the same polar Mᵢ=∑ yyᵗ as gᵢ. This follows by expanding the weight of the evaluation row: changing an even sign mask changes the parity only by an affine function. We use the [positive chart](https://github.com/mxym/math/blob/ffd93177f65da3fcae5755227fe54bcf472d77d5/research/theory-2026-12-13/sidon12-size76-40-positive-repeat-cut-identities/README.md) facts that on each nonzero t the ordinary cell transforms obey ∑ Fᵢ²≤64, that each cell has zero sum, that the total number of projected coincidences is one or three, and that the parity of pair counts on K plus the label space is exactly the indicator of K. Entries always count with their indices.

## 1. The two high cells

Their common polar M has rank four or six, since g₁+g₂=1+L and their restrictions to U have the common polar P of rank four. On S₀ the two parities are complementary and on S₁ they both equal the positive indicator p. Consequently

    wt(g₁)+wt(g₂)=32+2|pL| ≥ 64.                                  (1)

For an eight-list with affine direction D of dimension d, im M⊆D by translating into D. Its augmented Gram matrix, from columns (1,y), has zero first row and column. Thus 2(d+1)−8≤rank M≤d. Rank six would imply d=6 in both high cells, so that the all-ones dependency would be the only nonzero augmented dependency. In particular both projections would be injective. For each, Parseval gives wt(gᵢ)+4hᵢ=32, with hᵢ counting |vᵢ|=8; the only magnitudes are 0,4,8 by the two-partition result. A full rank quadratic has weight 28 or 36, hence here only 28. This contradicts (1).

Let A=im M, now of dimension four. Both d are at most five. A repetition in either list would leave, after removing two copies of one value, six distinct entries of zero sum: two disjoint coincidences would leave at most four entries of zero sum and hence rank at most two. The six entries carry the same M, so they lie in a translate of A, since their affine dimension is at most four by the zero sum. On all of A⊥ their ordinary coefficient has magnitude six, and restoring the double leaves a nonzero value. But the other high list has ordinary magnitude eight on the annihilator of its direction, a nonzero subspace of A⊥. The ordinary energy bound forbids this. In particular no triple is missed.

An injective rank-four eight-list cannot have d=4. The dependency code would have dimension three, with all ones and six words of weight four (weight two and its complement are impossible). In a generator beginning with ones each remaining two-bit column value occurs twice, by the three vanishing character sums. Any union of two of these pairs gives a dependency, so the four physical pairs all have the same displacement d₀. Their moment is d₀ xᵗ+x d₀ᵗ with x the sum of their starts, of rank at most two.

Thus each d=5. The two nonconstant dependencies complement one another and have weight four each. The list consists of two affine planes. Their two directions have direct sum A, and the offset between them lies outside A: otherwise the affine dimension would be below five. Denote the two offsets, modulo A, by y₁ and y₂. These are distinct, since equal affine directions of the two lists would give simultaneous nonprincipal ordinary magnitudes eight. They form a basis of K/A.

Parseval and (1) now give |pL|=16, both marked weights 32 and h₁=h₂=0. Let r and s denote the two distinct nonzero annihilators of the respective five-dimensional directions. They form a basis of A⊥=ker M. On this radical each parity has constant derivatives, with derivative zero along its own annihilator by translation of the signed transform up to a common sign. The other derivative is one: if both vanished the parity would factor to a nondegenerate four-dimensional quadratic and could not have weight 32. Since their sum is 1+L,

    r(T)=s(T)=1,      T+A=y₁+y₂,      z=r+s.

For the last equality, r+s belongs to U and is a nonzero radical element of P, whose radical is the line generated by z.

## 2. Two consequences for ordinary pair counts

For the high list with offset yᵢ the pairs within either plane have even multiplicity in every direction. Across its two planes the sums cover the coset yᵢ exactly once by complementarity of their directions. The two high lists therefore contribute, to the parity of within-cell pair counts at x∈K, exactly z(x). The low lists must contribute

    1+z(x).                                                          (2)

For the cross sums between the two high cells, their parity is the indicator of one of the affine halves normal to z. To see this, write the first list's plane directions as P₁,Q₁ and the second's as P₂,Q₂. Their alternating tensors satisfy

    [P₁]+[Q₁]=[P₂]+[Q₂]=M,

where [P] is the exterior product of a basis of the plane. This is well-defined over the binary field and is the moment of an affine plane by direct expansion. For fixed P₁ the two fourfold products with [P₂],[Q₂] sum to [P₁]∧[Q₁]≠0. As each lies in the one-dimensional exterior fourth power of A, exactly one is nonzero. The same holds for either choice on either side. Thus the two-by-two matrix of complementarity is a permutation matrix.

The four plane pairs occupy distinct cosets modulo A (their offsets differ by y₁,y₂). In each coset the parity is identically one for complementary directions and identically zero otherwise, by the kernel size of the addition map. The two selected cosets differ by y₁+y₂, so form the asserted half. As the label difference between the two high cells also joins the two low cells, these two cross histograms must be equal modulo two. This follows from the even pair counts at that nonzero label difference.

## 3. Low 12+12 is impossible

Use the three [low twelve-list models](https://github.com/mxym/math/blob/282ef274e204aeedcb1465f6ddd5efc827a3d2d4/research/theory-2026-12-13/sidon12-size76-40-empty-half-local-models/README.md), §4. The two low positions have the same matrix, with image plane N, since their marked parities sum to L. Write ρ for a model's coincident pair count. Its own ordinary pair parity and an ordinary Fourier value are as follows. The linear form h is 32 (the most significant bit) for the displayed representatives with ρ=0,1 and is zero for ρ=2. In all rows h∈N⊥.

| ρ | pair parity at x | absolute F(h) |
|---:|---|---:|
|0|h(x)|4|
|1|1+h(x)|8|
|2|0|12|

These small identities can be checked by the 66 unordered pairs in each row. For an alternative check, the ρ=0 row has a block of eight in the first half and the four-point plane (32,33,48,49) in the second. The eight project bijectively onto the quotient of the first half by the direction ⟨1,16⟩ of the plane, and their internal pairs have even counts by invariance under addition of 2 (the displacement 2 itself occurs four times). Thus exactly the second half has odd counts. For ρ=1, in the first half the nonzero vectors of complementary spaces of dimensions three and two have odd internal multiplicities at all nonzero directions in their respective spaces; pairs across the two cover the other nonzero directions once. The doubled 32 contributes just a single zero modulo two. For ρ=2 the distinct singleton entries (0,1,2,3,4,5,8,9) are a union of four pairs of displacement 1 and there are two doubles. The Fourier values follow by the half sizes. Membership h∈N⊥ follows since the XOR of the entries in the second half is zero. The table transports by an arbitrary affine equivalence of each model: translations preserve pair directions and Fourier magnitudes and the frequency moves by the dual change of coordinates. No independent normalization of two cells in a joint test is needed.

The high lists are injective. Since the total number of coincidences is odd, precisely one low list has ρ=1. Denote its form by h₁ and the other form by h′. Equation (2) forces z=h₁+h′, so z∈N⊥.

Consider the ordinary parity q of the other list. We have q(0)=1 and q(r)=q(s)=0 by the ordinary high peaks. Since z=r+s is in its radical, the derivative along z is constant and vanishes by these last two equalities. Hence q(z)=1. Likewise h′ belongs to the radical and q(h′)=1 by the table, so translation by h′ leaves q invariant. Thus

    q(h₁)=q(z+h′)=1.

But the ρ=1 list has ordinary magnitude eight at the nonzero h₁. The ordinary energy bound requires the other list's coefficient to vanish there, a contradiction.

## 4. Low 8+16

Suppose first the eight-list projects injectively to an affine three-flat of direction D. The ordinary magnitude eight at each nonzero frequency in D⊥ forces the sixteen-list to be uniform modulo D. It then has two entries per coset. Thus all cross sums between these two low cells have even multiplicity, contradicting the cross half in §2.

A noninjective low eight-list is, by the [local models](https://github.com/mxym/math/blob/282ef274e204aeedcb1465f6ddd5efc827a3d2d4/research/theory-2026-12-13/sidon12-size76-40-empty-half-local-models/README.md), §5, an affine plane plus two doubles. If a double is on the plane, the projection has a tripleton and another double, exceeding three coincident pairs. The two double positions are distinct by the same budget. In affine dimension three they both lie in the other coset of the plane's direction. Their nonzero difference therefore occurs four times between the doubles and twice within the plane, violating the [five-pair bound](https://github.com/mxym/math/blob/3eb7fc29c82bbbe87c3dfc37905e38d52e1a58db/research/theory-2026-12-13/sidon12-size76-40-five-pairs-and-two-low-eights/README.md).

These arguments leave only a dimension-four low eight: either four parallel pairs with affine signing, or an affine plane and two outside doubles with both signed pair products negative. The other low cell has size sixteen; both low moments have rank two.

## 5. Controls

Run python3 -BS controls.py and compare controls.log. The script exercises an actual projected pair of high lists, the 400 ordered comparisons of the two-plane splittings of one fixed matrix in dimension four, the three literal low twelve-lists and all pairs of distinct nonzero frequencies r,s giving ordinary zeros and r+s in the low radical. These are checks of the local identities only, not full chart examples.
