# A five-pair bound and the remaining two-low-eight obstruction

Consider a binary Sidon set of size 76 in dimension twelve, with affine width at most 45, nonzero sum g, second-weight-bit polar rank ten, q(a)=0 at its nonzero radical element, and the 36+40 split with rank two for the projected 40-side. We use the [positive chart](https://github.com/mxym/math/blob/ffd93177f65da3fcae5755227fe54bcf472d77d5/research/theory-2026-12-13/sidon12-size76-40-positive-repeat-cut-identities/README.md) with **λ=1/8 and Z empty**.

We first prove a necessary capacity bound for this whole chart. Separately we finish **Type III with two low cells of size eight**, which assumes L nonconstant. Other allocations and Types I and II are not excluded.

## 1. Nonzero directions of K: at most five pairs

As in the cited chart, work in X=ker(a)/⟨g⟩ with the marked two-space W and nontrivial character ξ on W. Fix a linear splitting X=Y⊕W and use Y=K⊕B with K of dimension six and the two-bit cell labels in B. The true projection ker(a)→Y has kernel of order eight. In each fiber, each sign of ξ occurs on exactly four of the true directions: two W positions of that sign, each with the two g choices. All unordered pair sums are distinct before projection, including when comparing pairs from the two different sections. Translating a section does not change its internal pair sums.

At a nonzero y∈K write ℓ for the total number of unordered 40-side pairs projecting to y, and m for the corresponding 36-side count. Write ℓ⁻,m⁻ for their signed counts, using the products of ξ signs. By [the signed-coset identity (1)](https://github.com/mxym/math/blob/12a08fab6d27a80bb5115769cb6e668f47673b3c/research/theory-2026-12-13/sidon12-size76-q0-40-signed-coset/SIGNED.md) and the positive-chart inverse support,

    |ℓ⁻ + 2m⁻| = 3.

Indeed the inverse on K has magnitude 1/8, and neither the principal correction nor Z contributes here. Hence ℓ is odd. If ℓ=7, four pairs have one sign σ and three have the other. Then ℓ⁻=σ. There is at most one 36-side pair. If m=0 the absolute value is one; if m=1 the last occupied sign must be −σ, and |σ−2σ| is again one. This proves

    ℓ(y) ∈ {1,3,5}                 (y∈K, y≠0).

This is the sum of the four within-cell counts at y, not a bound on a signed count alone. It makes no assumption on L. For example, if the cell sizes are 16,8,8,8 or 12,12,12,4, the within-cell pair total is 204. Removing the one or three at zero and comparing with 3·63 shows that the number of five-pair directions exceeds the number of one-pair directions by seven or six, respectively according to the zero count.

## 2. Type III with two low eights

Now additionally suppose L is nonconstant. In [Type III](https://github.com/mxym/math/blob/b12894a26d1865d08642d50b3069dd43a650f4c3/research/theory-2026-12-13/sidon12-size76-40-nonconstant-two-partitions/README.md), call the two cells whose signed parity is zero throughout L=0 the low cells, and the others high. Suppose both low cells have size eight. Of the three possible size profiles in the positive chart, only 16,8,8,8 and 12,12,8,8 have two eights. The high sizes 16 and 8 are excluded by the [preceding proof](https://github.com/mxym/math/blob/83ecb4bf45ea5c89966be826b8a4c3c08ce5b097/research/theory-2026-12-13/sidon12-size76-40-type-III-two-low-eights/README.md). Thus the two high sizes would both be twelve.

Use §1 of that proof, which precedes the assumption of a high eight. Its low-cell arguments use only the common low matrix and the low sign rows, the original Sidon lifts and the trivial-sheet energy bound for all four lists. To recall the specific facts needed:

* The low lists U,V have affine directions D₁,D₂ of dimension four, meeting in a common plane N. They consist of four parallel pairs each, of displacements d₁,d₂ respectively, with d₁,d₂ independent in N. Each list projects to a translate of Dᵢ/N modulo N with exactly two entries over each point.
* Every other list is uniform modulo D₁. In fact U has ordinary magnitude eight on D₁⊥, forcing all other ordinary coefficients to vanish at nonprincipal positions there. Thus a twelve-list has three entries in each D₁ coset.

Write A,B for the two high lists, using B here for a list rather than the label space. Choose the nonzero label difference joining U with A. For four distinct labels in the binary two-space each nonzero difference gives exactly two disjoint unordered pairs of labels: adding the difference is a fixed-point-free involution. Its other pair is therefore V with B. Write C(x),C′(x) for the multiplicities at x∈K of sums from U×A and V×B, respectively. As this label difference is nonzero, projected occupancy gives

    C(x) ≡ C′(x) mod 2               for every x.

Translation by d₁ preserves U, hence C(x+d₁)=C(x). Translation by d₂ similarly preserves C′. Their common parity function must be invariant under both directions, so constant on each N coset.

Fix any target coset x+N. Modulo D₁ the list U has a single value u+D₁. Exactly three entries of A lie in x+u+D₁, and only these can contribute. For each such entry y, the required N coset x+y+N contains exactly two entries of U because it is inside u+D₁. Thus the total of C on x+N is six. Its four counts have the form (a,a,b,b) in the two d₁ pairs, so a+b=3 is odd. This contradicts the required common parity in the coset. The argument uses the actual relative positions and all index multiplicities.

Together the two exclusions rule out Type III with both low sizes eight. The capacity bound of §1 is independent of this conclusion.

## 3. Checks

Run python3 -BS controls.py and compare controls.log. The script checks the signed slot arithmetic and a local grid example with two uniform twelve-lists, including all sixteen target cosets and 64 relative shifts. These controls illustrate the parity obstruction, not a claim that the example satisfies the full chart.
