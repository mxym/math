# The four-cell quotient cannot have common polar support dimension four

Use the [kernel and matching hypotheses and notation](https://github.com/mxym/math/blob/39933ef96ddd41a88f1a325dbbc8d46dc9c68399/research/theory-2026-12-13/sidon12-size76-40-dark-cells-kernel-and-matching/README.md). This is the size-76 binary Sidon problem in dimension twelve under width at most 45, nonzero sum g, polar rank ten, q(a)=0 at the nonzero radical point, split 36+40, projected 40-side rank two, λ=1/8, Z empty, sizes (12,12,12,4), and a **dark** four-cell (g₄^ξ identically zero). No assumption on the affine function L is needed.

Recall the common direction E, the marked plane W, and the four-cell D after the common translation, with dim(D∩W)=1. In F=E/D let P₁,P₂,P₃ be the projected twelve-sets, with polar matrices Mᵢ and four-dimensional supports Aᵢ. Write T=A₁+A₂+A₃ and d for the nonzero vector of (D+W)/D. We prove **dim T≠4**. Together with the previous result this leaves only dimension five, not excluded here.

## 1. Simultaneous lifting in the common quotient

Suppose dim T=4, so every Aᵢ=T. By §4 of the kernel result d∈T. Put

    J=E/(D+W)=F/⟨d⟩,       p:F→J,      S=p(T) of dimension three,
    K=E/W,                 ⟨k⟩=(D+W)/W ⊂ K.

Choose just one linear splitting K≅J⊕⟨k⟩. Each entry of Pᵢ is distinct in F, so for y∈Pᵢ its actual K projection can be written uniquely as p(y)+hᵢ(y)k, with hᵢ(y) a bit. Since each actual cell has sum zero, ∑_{y∈Pᵢ}hᵢ(y)=0. The K second moment, read as a bivector, is

    Gᵢ = Nᵢ + k∧xᵢ,      Nᵢ=(Λ²p)Mᵢ,      xᵢ=∑_{y∈Pᵢ} hᵢ(y)p(y).

This follows by expanding the entries; the k diagonal cancels by even sum of the bits. The three Nᵢ are nonzero rank-two bivectors on S: in a symplectic basis for Mᵢ starting with d one basic pair dies and one survives. They add to zero and so are pairwise different, hence pairwise independent over the binary field.

By §1 of the kernel result Gᵢ∧Gⱼ=0. Extracting the k term gives

    Nᵢ∧xⱼ = Nⱼ∧xᵢ.                                              (1)

Split J into S and any complement. At each external coordinate the coefficient with two S slots gives Nᵢ times the corresponding external bit of xⱼ equal to Nⱼ times the external bit of xᵢ. Independence forces both bits zero. This proves **xᵢ∈S** for all three i. This argument does not identify any of the internal coordinates of the different xᵢ.

## 2. Each of the three planes per cell has even lift parity

The [individual affine model](https://github.com/mxym/math/blob/c5fd14ca4f6250965b9006a687ccd564e6ba573a/research/theory-2026-12-13/sidon12-size76-40-positive-dark-four-cell/README.md) is (j,0,0),(0,j,1),(j,j,2) for j in a two-space and the last coordinate encoded by two bits. Its polar support is the first four coordinates: the diagonal two-by-two blocks there cancel, and the two cross blocks are ∑ⱼ jjᵗ, the nonsingular two-by-two matrix with diagonal zero and off-diagonal ones. The final two coordinates contribute zero because each group of four has even size and j sums to zero. Hence every plane lies in a coset of the polar support, and the three planes occupy different cosets. These facts transport under affine equivalence since the second moment transforms by congruence under the linear part and is translation invariant by zero sum and even size.

Here the common support is T. For each i project the identity for xᵢ further to J/S≅F/T, and write z₁,z₂,z₃ for the three different plane cosets of Pᵢ in this quotient. With aⱼ the sum of the hᵢ bits on the j-th plane, we have

    ∑ⱼ aⱼ zⱼ=0,         ∑ⱼ aⱼ=0.

Three distinct points of a binary two-space are affinely independent, so all aⱼ vanish. A Boolean function on an affine two-plane of even weight is affine (its quadratic coefficient is the parity of the four values). In particular hᵢ has constant derivative along any fixed direction within each of these planes.

## 3. The last projected coincidence has the wrong parity

As d∈Aᵢ, formula (2) of the kernel result gives either zero or two unordered pairs in Pᵢ with difference d. In the latter case they are disjoint, since two different pairs of the same direction cannot share a point in a set. They therefore form one plane. This is one of the three planes of §2 since these are the only planes of Pᵢ.

A pair with F difference d projects to equal values in K exactly when its two hᵢ bits agree, since p(d)=0. The constant derivative gives either two agreements or two disagreements on the two opposite pairs. Thus the number of such K coincidences is even in every twelve-cell. No other pair in a twelve-cell can project to equality, since p has kernel ⟨d⟩ and there is no repetition in F. Pairs across different cell labels cannot coincide on killing W.

The four-cell already uses two coincidences, and the [positive repeat bound](https://github.com/mxym/math/blob/ffd93177f65da3fcae5755227fe54bcf472d77d5/research/theory-2026-12-13/sidon12-size76-40-positive-repeat-cut-identities/README.md) forces the three twelve-cells together to use exactly one more. This contradicts evenness, completing the proof.

## 4. Controls

Run `python3 -BS controls.py` with assertions enabled. It checks the within-cell evenness and derivative argument directly on the representative, including all 512 admissible sign choices and 4608 occupied-direction tests. It also checks (1) for all 21 distinct pairs of nonzero bivectors on a three-space in dimension five, trying all 32² lift pairs for each. The controls are not needed for the proof.
