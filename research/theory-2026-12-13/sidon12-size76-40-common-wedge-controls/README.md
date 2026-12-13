# A common quotient test for two overlapping cuts

Keep the hypotheses of the [20-cut lemma](https://github.com/mxym/math/blob/f9b6702569ffaa706d96ba46074b4144464f4331/research/theory-2026-12-13/sidon12-size76-40-twenty-cut-fibres/README.md), including profile (12,12,8,8), signed mean zero and projected 40-side rank two. This is one necessary test on **three** given cells, not an extension theorem.

At labels 00 and 01 use a twelve-cell P and an eight-cell I. Write J for the other eight-cell and Q for the missing twelve-cell. In the **diagonal** arrangement J is at 10; in the **adjacent** arrangement J is at 11. The adjectives describe the placement of the two twelve-cells. A common change of basis of E acts on all cells and on the actual marked W=⟨u,v⟩, with ξ negative on u and v. The projection π:E→K=E/W is the same for each cell. In a basis of K write

    M(D) = ∑_{x∈D} π(x) π(x)ᵗ.

This is alternating by zero sum. It is invariant under translating D since the cell is even and has sum zero. A sum of such matrices uses the cells with multiplicities, not a set union after labels are dropped. Read an alternating matrix as a bivector using **one** copy of each off-diagonal entry. Set

    F = M(P)+M(I),
    G = M(P)+M(J) in the diagonal case,
    G = M(I)+M(J) in the adjacent case.

Then F∧G=0 in Λ⁴K. Indeed these matrices are the two halves in the two different label directions: for 00+01 use the half with first bit zero; for 00+10 or 01+11 use the corresponding second-bit half. The two halves perpendicular to the same bit give the same matrix since the total second moment after killing W is zero. Thus F,G are the two coefficients of the label-linear terms in the third moment from [CELLS, equation (5)](https://github.com/mxym/math/blob/12a08fab6d27a80bb5115769cb6e668f47673b3c/research/theory-2026-12-13/sidon12-size76-q0-40-signed-coset/CELLS.md), whose wedge vanishes. No independent change of basis on the second half is allowed.

The matrix **before** projecting F is the full 20-cut second moment on E: it adds both P and I, and the extra label coordinate contributes a zero row and column by even size and zero sum on I. Its rank is six or eight by the 20-cut lemma, since the polar form of the second weight bit is exactly this matrix. Applying π to both indices costs at most four ranks. Thus rank F is 2,4 or 6. In the adjacent case this argument does **not** give a lower bound on rank G, since I+J has size sixteen. In particular G=0 is not dropped.

## The linear kernels

Use the same basis for both matrices and write ij for the wedge of basis vectors i and j. By alternating reduction F=12+34+… through rank r. In characteristic two the factors commute and repeated basis vectors vanish.

* r=2: exactly the terms of G meeting 1 or 2 are allowed; the kernel has dimension nine.
* r=4: write G=G₀+5∧a+6∧b+c·56 with a,b,G₀ on the first four coordinates. The two-external-coordinate part gives c=0. The one-external-coordinate parts give a=b=0 since multiplication by F sends 1,2,3,4 to 134,234,123,124. The remaining equation is G₁₂=G₃₄. The kernel has dimension five.
* r=6: any coefficient joining two basic pairs is zero by taking the union of its indices with the untouched third pair. The only complete basic pair in that four-subset is the third one. Taking unions of two complete basic pairs gives equality of their coefficients in G. The kernel is exactly ⟨F⟩, of dimension one.
* Were r=0 allowed, the kernel would have dimension fifteen.

## Positive and negative controls

Run `python3 -BS controls.py` with assertions. It checks all 2¹⁵ inputs to each of these four linear kernels and four physical configurations of three cells in the same E coordinates. P and I use the first 20-cut type: P=(195,204,240,1,2,4,8,16,32,64,128,0) and I=(0,5,91,98,155,188,237,246). The remaining inputs and both matrices are given in the log. Quotient bases start with u,v upstairs, then greedily adjoin independent coordinate vectors in increasing bit order, discarding the first two coordinates. The integer wedge mask appends one bit for each lexicographic four-subset, most significant first.

All four controls satisfy the pair capacity on the known 28 points, injectivity modulo W on each labeled cell, the adjacent-cut spectral bounds for the known pairs and the following high-frequency check on the known diagonal: at any nonzero frequency t with magnitude eight on one end, the other end has magnitude 4Δ(t), Δ(t)=(t·u)(t·v). Indeed the four extensions have magnitudes 0 or 8 if Δ=0, or 4 or 12 if Δ=1, with at most two 12s differing by 11 because the signed-chart sign reverses along each bit. Hadamard energy, in units of four squared, is then at most four or respectively 1,3,5. An eight consumes four, leaving zero at Δ=0 and one at Δ=1. In the latter case the two high extensions impose the same sign alignment, so the two occupied labels differ by 11. These facts use the full signed hypotheses as in the [preceding profile](https://github.com/mxym/math/blob/0dfa42603daad54ecc6565931b0fb83e7100ebe6/research/theory-2026-12-13/sidon12-size76-40-no-16-8-8-8-profile/README.md).

In the diagonal example the *same three cells* yield zero wedge at (u,v)=(26,207) and nonzero at (11,133). In the adjacent arrangement the two different J controls give zero at (11,191) and nonzero at (82,85). These are successes or failures of this necessary test alone, not recovered fourth cells.
