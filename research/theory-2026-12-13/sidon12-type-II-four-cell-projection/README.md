# A forced projection of a Type II twelve-list in the presence of a four-cell

Assume a binary Sidon set of size 76 in dimension twelve, affine width at most 45, nonzero sum g, second-weight-bit polar rank ten on g⊥, q(a)=0 at its nonzero radical element, 36+40 split, projected 40-side rank two, λ=1/8, Z empty and nonconstant L. Use the [Type II frame coordinates](https://github.com/mxym/math/blob/8c4c4800e5f3d776bd02c0e25cca2390b8419b8c/research/theory-2026-12-13/sidon12-type-II-two-plane-reduction/README.md) with **c=0 and physical sizes (H,N,C,D)=(12,4,12,12)**. All three values of the frame parameter a are allowed below.

Write K=V⊕J, where V is the low four-bit space and J=⟨16,32⟩. In K write points as (y,τ,β) with y∈V and τ,β the coordinates in J. A projected list always retains indices. The four-cell at N forces a particularly small ordinary projection of H to V.

**Claim.** The two signed planes for H from §4 of the frame proof have complementary directions A and B in V. Translate their common intersection to zero. For these fixed directions, the projected H list must have:

* one entry at each of the six points in (A∪B) minus zero;
* two entries at zero;
* two entries at each of two other points, obtained from the graph of an isomorphism A→B by omitting its origin and one of its three nonzero points.

Thus at most 6·3=18 projected multiplicity patterns remain **after** fixing the axes and translating their intersection, not counting any signs or lifts. The entries at zero have opposite β coordinates. At each of the other double positions the two entries have equal β and cancel in the signed count below. No sufficiency or exclusion of this allocation is claimed.

## Proof

The frame formula for N is g_N=l(1+w); its polar has rank two and image J. The four-list has zero sum. Any repeated point would make the other two entries equal as well and give zero moment. Thus its four distinct points form an affine plane, and the image of its moment is its direction: with basis u,v the moment is uvᵗ+vuᵗ. So N is an affine plane parallel to J. At every t=(x,0,0) in J⊥ its ordinary Walsh magnitude is four.

For each of the twelve H indices let σ=±1 be its ξ sign. By §4 of the frame proof the two signed integer arrays

    m_b(y) = ∑_{j : yⱼ=y, βⱼ=b} σⱼ (−1)^τⱼ       (b=0,1)

have values ±1 on their respective affine planes and vanish elsewhere. The directions are complementary; the unique common intersection can be moved to zero by translating the chart in V, not by independently changing the axes. Take the b=0 plane to be A and the b=1 plane B. In particular an entry of the ordinary multiplicity function n(y) in V has the parity of m₀(y)+m₁(y). Exactly six positions have odd multiplicity. At zero each of the two β groups needs at least one entry.

Use the ordinary H sum F(x)=∑ᵧ n(y)(−1)^x(y). The common ordinary bound ∑ Fᵢ(t)²≤64 of the [positive chart](https://github.com/mxym/math/blob/ffd93177f65da3fcae5755227fe54bcf472d77d5/research/theory-2026-12-13/sidon12-size76-40-positive-repeat-cut-identities/README.md) and the N contribution 16 imply F(x)∈{0,4,−4} for nonzero x: F is divisible by four by length and zero sum. At zero F(0)=12.

Write q_H(x)=F(x)/4 modulo two, **ordinary** and restricted to V*. This has nondegenerate polar. Indeed if d_x counts evaluations equal to one then q_H=3−d_x/2 modulo two, and the polar at x,x′ is the parity of their overlap among the twelve indices, or xᵗ(∑ᵧ n(y)yyᵗ)x′. By the odd positions identified above the tensor is the sum of the two plane tensors, each supported on its own summand and nonsingular there. In an adapted basis this is two copies of the alternating 2×2 block. Hence the sign sum of q_H has magnitude four (its square is sixteen by summing first along each difference and using nondegeneracy). Its weight w is 6 or 10, and q_H(0)=1.

Let r=∑ᵧ binom(n(y),2) count coincident pairs **after projection to V**, not just pairs coincident in K. Parseval with the principal term separated gives

    16(12+2r) = ∑ₓ F(x)² = 144+16(w−1).

This implies r=1 or 3. The six odd positions consume six entries plus some pairs, so ∑ᵧ floor(n(y)/2)=3. For every integer n≥0, binom(n,2)≥floor(n/2) with strict inequality for n≥3. Consequently r=3 and all multiplicities are at most two. Thus there are six singletons and three doubletons. The origin is one doubleton, one entry for each β, and the remaining doubletons are outside both planes.

Write these two points as u₁+v₁ and u₂+v₂, with uᵢ∈A and vᵢ∈B. If u₁,u₂ do not span A, take a nonzero x annihilating B and both uᵢ. The six singletons contribute −1+3=2, the three doubles contribute six, and F(x)=8, impossible. Exchanging A and B proves the same independence on B. The matched bases determine the required isomorphism uniquely. Conversely each isomorphism has three choices of which nonzero point to omit, giving the stated count of formal patterns, not a count of admissible lifts.

Finally at a double position outside both planes we have m₀=m₁=0. Splitting two indices between the two β values is impossible since each nonempty singleton would contribute ±1. Their β values must therefore agree, and their σ(−1)^τ values are opposite. Equivalently their ξ signs are opposite for equal τ and equal for different τ. This last statement does not require injectivity on K.

Proof archive: `sidon12-size76-40-type-II-four-cell-projection.zip`, SHA-256 `1486a913f625ec795120838291ef6619e3c41e1de6148d1fd46c0dae287b7ce2`.
