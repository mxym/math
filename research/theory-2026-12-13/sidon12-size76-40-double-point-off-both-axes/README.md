# A double point must be off both axes

Assume the [two-axis hypotheses](https://github.com/mxym/math/blob/a78d295940330d92db6137efc5387ce49ae3ca3a/research/theory-2026-12-13/sidon12-size76-40-two-punctured-axes/README.md): size 76 Sidon in binary dimension twelve, width at most 45, nonzero sum g, polar rank ten, q(a)=0 at the nonzero radical element, split 36+40, 40-side projected second moment of rank two, λ=1/8, Z empty, L identically zero, cell sizes (16,8,8,8).

The preceding result forces the signed parity weights 16,16,32 for the eight-cells, and in the common six-space K=U⊕V the sixteen-cell projects to

    P = (U∖{0}) ∪ (V∖{0}) plus two additional copies of p,

with U,V three-spaces. **Conclusion:** p∉U∪V. This excludes the normalized positions 0 and 1. The mixed position 9 remains open here.

All sums defining multiplicity parities, matrices and Boolean functions below are in the binary field. Transforms and unmodded pair counts are ordinary integers. We preserve the same K for all cells.

## 1. Directions and a bijective projection

Suppose p∈U, interchanging the axes if necessary. Label P by zero and the eight-cells by the three nonzero labels of the two-dimensional quotient. Write I₁,I₂,I₃ for their projected lists in K, with direction spans Dᵢ, second moments Mᵢ=∑yyᵗ and polar supports Aᵢ=im Mᵢ. By the preceding result, each Dᵢ projects onto both axes and contains p, and ∑Mᵢ=0. The individual projected shapes are a whole affine three-space, a cylinder G or one of the two-double shapes B3/B4.

At every nonzero frequency on V alone the trivial-sheet transform of P is eight, since it is

    8·1_{U⊥}(t)+8·1_{V⊥}(t)−2+2(−1)^(t·p).

Thus all Iᵢ have zero transform there. Inversion on V shows that each Iᵢ projects bijectively onto V. This excludes both B types. A whole affine three-space has zero second moment, whereas a G has rank two. In a G write its points up to translation as

    {0,k} + {0,x,y,x+y+s},

where k,s,x,y form a basis of D, with A=⟨k,s⟩ and M=k∧s (meaning ksᵗ+skᵗ). The indicator on the affine D-coset, in these four coordinates, is one plus the s-coordinate plus the product of the x- and y-coordinates, in the displayed origin. It is quadratic with polar radical A. Its derivative along k vanishes, and along every other nonzero element of A is one; these facts are invariant under translations of the cell. The direction k occurs in four pairs.

For every pair of dimension-four cells, Dᵢ+Dⱼ=K: otherwise a common nonzero annihilator frequency gives magnitude eight in both. Hence their intersection T has dimension two.

## 2. A fiber calculation

Write * for convolution of the parity indicators of lists on K. For each permutation (i,j,l) of (1,2,3),

    P * Iᵢ = Iⱼ * Iₗ.                                               (1)

Indeed the two sides count the complementary choices of cells at one fixed nonzero label difference, and the entire histogram is even off K. Distinct labels ensure every unordered index pair contributes once. Crucially P here has parity indicator 1_U+1_V, independent of p. Hence the left side is the sum of the two axis projection parities of Iᵢ evaluated at the two coordinates.

Suppose Iⱼ,Iₗ are of type G and a common nonzero r in Aⱼ∩Aₗ differs from both cylinder directions. Choose m completing r to a basis of T=Dⱼ∩Dₗ. Then:

1. Iⱼ*Iₗ is affine, and its linear part vanishes on Aⱼ and Aₗ.
2. If Iⱼ*Iₗ is constant, then Aⱼ=Aₗ=T.

To prove this, restrict the translated indicators to the T-fibers. For fixed representatives zⱼ,zₗ of the two fibers in the two affine spans their restrictions have the forms

    α + bⱼ(zⱼ) β + cⱼ(zⱼ),       α + bₗ(zₗ) β + cₗ(zₗ),

where fiber coordinates are αr+βm. Indeed the derivative along r equals one. The slopes b are derivatives along m and are affine in the fiber representative, independent of the choice within the fiber since r is in the polar radical. The linear part on Dⱼ is pairing with m under the polar form of the quadratic indicator, so annihilates Aⱼ and vanishes on all of Dⱼ exactly for m∈Aⱼ. The same holds on Dₗ.

At the target zⱼ+zₗ+ar+bm the convolution is the sum over α,β of the product of the first fiber form with the second at (α+a,β+b). This equals the coefficient of αβ in the binary multilinear product, namely bⱼ(zⱼ)+bₗ(zₗ), regardless of the target offset or constant terms. As the two direction spaces sum to K with intersection T, the target modulo T determines this pair of fibers uniquely, and both fiber representatives modulo T vary independently. The slope sum is therefore affine with the stated annihilations. If constant, each slope is constant separately, so m belongs to both Aⱼ and Aₗ. Both also contain r, yielding the second assertion.

## 3. Center p=0

Now both axis projections are bijective by §1. Thus every left side of (1) is zero. For each G, both projected second moments on the axes vanish since all eight axis points occur once. The formula M=k∧s shows that the two projections of A each have dimension at most one. Both must have dimension one, so A splits as the span of a nonzero pure vector from each axis. The direction k is their sum since it has both projections nonzero.

The two weight-16 cells are G of rank two. If their supports agree, their common k consumes eight pairs in K and P uses at least one further pair in this direction by the odd pair count of the two-axis result. This exceeds capacity eight. If the supports differ, they meet nontrivially by disjointness of their affine signed one-sets, as in §2 of the preceding result. The shared line is pure on one axis, hence its nonzero r differs from both k's. By §2 the convolution cannot be constant, contradicting (1).

## 4. Nonzero p∈U

Each Dᵢ contains p and projects onto V, so has dimension at least four. All Iᵢ are G, and the kernel in Dᵢ of projection to V is precisely ⟨p⟩. Since each projected second moment on V is zero, Aᵢ projects to dimension at most one there. Hence p∈Aᵢ. The cylinder direction kᵢ is not p by injectivity onto V. In particular

    Aᵢ=⟨p,kᵢ⟩,       Mᵢ=p∧kᵢ.

The three supports are pairwise distinct: two equal supports give equal rank-two alternating matrices and force the remaining matrix zero. From ∑Mᵢ=0, the U projections zᵢ of kᵢ sum to zero modulo ⟨p⟩.

For any i the V projection parity contributes only a constant to the left of (1). The U projection parity is affine with linear part

    u ↦ det(p,zᵢ,u)                                                 (2)

in any basis of U. Indeed for an even list with sum zero on three binary coordinates the parity function has zero cubic coefficient by the total parity. Its quadratic coefficients are zero by summing the function times one coordinate. Each linear coefficient is the sum of the function times the complementary coordinate pair, hence is the complementary entry of the projected moment p∧zᵢ. This gives (2).

Apply §2 to the complementary cells, with r=p. For i=1 the linear part on the right of (1) annihilates A₂, hence annihilates k₂. It follows that det(p,z₁,z₂)=0. The images of z₁,z₂ modulo ⟨p⟩ are therefore dependent. Together with the sum-zero relation, one of the three images must vanish. For this index (2) is zero and (1) is constant. Section 2 would identify the other two supports, contrary to their pairwise distinctness. This finishes the exclusion.

## 5. Local verification

Run `python3 -BS controls.py` with assertions and compare controls.log. It tests both orientations of a cylinder indicator on a four-space with each of the seven two-spaces through a fixed radical direction of derivative one, all 64 pairs of fiber forms and target shifts in §2, and all sixteen three-bit parity functions with even total and zero sum in §4. These local checks are not needed as classification input.
