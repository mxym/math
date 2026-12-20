# The first five closed-walk counts detect a six-prism triangle of the Conway graph

Research progress, 2026-12-20. Zhang, Yongxian.

**Theorem.** At any triangle of a hypothetical strongly regular graph with parameters (99,14,1,2), write W for its three-wing diagram on 36 sites, F for the induced graph on the 60 exterior points. The following are equivalent:

1. For each length 3, 4 and 5, the number of walks of that length starting and ending at a point of F is independent of the point.
2. The diagram W is the disjoint union of six triangular prisms.
3. F is walk-regular at every length.

Furthermore **F is not vertex-transitive**, even if automorphisms of F are not required to extend to the 99-point graph. In the exceptional six-prism case, the Hamming profiles of its six sign columns supply a concrete invariant that distinguishes far points. No genuine 99-graph is constructed or excluded by the theorem. No computer search, classification of transitive groups, or prior exclusion of full-graph symmetries is needed.

## Proof of the three-way equivalence

Use the usual notation C for the 36×60 zero-one matrix recording the ten exterior contacts of each wing site, L for the 36×36 matrix indicating the same wing (including its diagonal). W is cubic: each site has one mate in its own wing and matched neighbors in the two other wings. F is 8-regular. The adjacency identity in blocks gives
K=CCᵗ=12I+2J−W−W²−L,
N=CᵗC=12I+2J−F−F², 
WC=2J−C(I+F).

The established [triangle-exterior spectrum](https://github.com/mxym/math/blob/42962df9fdc71bc0d3130d7c1015e6bed1c04210/research/conway-99/unpublished-neighbor-sieve/triangle-complement.md) says, equivalently, that
tr(F^j)=8^j+18·3^j+7(−4)^j−2(−1)^j+tr((−I−W)^j).
In particular, if t(X) counts triangles, t(F)=32−t(W). Every W triangle must use one site from each wing (there is only one edge to each other wing from any site). The between-wing edges are a 2-factor; hence these triangles are disjoint and 0≤t(W)≤12. Under statement 1 every far point is on the same number of triangles, so t(F) is a multiple of 20 in [20,32]. Thus t(F)=20, t(W)=12, and the 36 sites of W partition into twelve triangles. The other W edges are the three same-wing mate matchings. Contracting the triangles gives a loopless cubic multigraph P on twelve vertices. Write m_ij for the multiplicity of an edge and q=Σ_{i<j} binom(m_ij,2). At each vertex Σ_j binom(m_ij,2)≤3, so 0≤q≤18, with equality at 18 only if every vertex has all three edges to one partner.

Useful trace arithmetic is
tr W²=108, tr W³=72, tr W⁴=540+8q, tr W⁵=720+20q.
Here is an explicit derivation. W is the line graph of the subdivision of P. Its 36 vertices are the incidences of a vertex i of P with an edge e, the vertices with common i forming a triangle and the two with common e joined as mates. If U is the unsigned vertex-edge incidence of P, then UUᵗ=3I+P. The signless Laplacian of the subdivided graph is [[3I,U],[Uᵗ,2I]], with characteristic polynomial (t−2)^6 det(((t−3)(t−2)−3)I−P) by a Schur complement. The transposed incidence factorization has Gram 2I+W and has six additional zero eigenvalues (36 vs 30 sites). Thus each eigenvalue μ of P contributes two roots of θ²−θ−p=0 to W, p=μ+3, with an additional six eigenvalues 0 and six −2. This includes all multiplicities at exceptional roots by polynomial identities. The fourth and fifth power sums of these two roots are 1+4p+2p² and 1+5p+5p². Using tr P=0 and tr P²=36+4q gives the stated integer formulas.

**Short divisibility proof of 1⇒2.** Substitution in the exterior trace formula yields
tr F⁴=8856+8q, tr F⁵=24720−60q.
Constant fourth-step returns give 60|tr F⁴, hence q≡3 mod 15, i.e. q=3 or 18. At each vertex the number of closed walks of any odd length is even: a walk and its reverse are distinct, since an odd palindrome would have a middle loop. Constant fifth-step returns therefore give 120|tr F⁵, so q is even. Only q=18 remains. P is six isolated triple edges and W six triangular prisms.

**Equivalent contact-based certificate.** For m≥0,
Cᵗ W^m C = (−1)^m N(I+F)^m + [3^m−(−9)^m]J.
Indeed the mixed block equation gives W^m C v=(−1)^m C(I+F)^m v on far-centered v, and on the global constant C1=10·1, W1=3·1, N1=60·1 and F1=8·1 fix the J term. If F has constant returns through length 5, the diagonal of CᵗW³C is constant (it is a polynomial in F of degree at most 5 plus constant J). Each diagonal entry is cᵗW³c=(Wc)ᵗW(Wc), an even integer since W is symmetric integral and loop-free. On taking the trace,
tr(W³K)=12tr W³−tr W⁴−tr W⁵+1620=1224−28q;
the constant is 2tr(W³J)−tr(W³L)=2·972−324 by WL=J. Hence 120|1224−28q, again giving q≡18 mod30. In particular the previously considered connected case q=3 would give the impossible mean 1140/60=19. These two parity routes are equivalent in strength.

**Converse 2⇒3.** Every far point has one contact in every six-site prism. For a short derivation let V_i be the indicator of a prism; V_i−V_j has zero sums in each wing and W-eigenvalue 3, so K(V_i−V_j)=(12−3−9)(V_i−V_j)=0. Then CᵗV_i=CᵗV_j, and each column of C has weight six, one per prism. Write c for such a column. The six prism components are isomorphic vertex-transitive graphs, so cᵗW^m c is the sum of six identical diagonal values, independent of c, for every m≥0. The contact-polynomial identity above now gives constancy of diag(N(I+F)^m). Its leading nonconstant polynomial term is −F^{m+2}, with all other terms powers at most m+1 or scalar multiples of J (the latter uses F1=8·1). Starting with diag(I), diag(F) constant, induction gives all walk lengths. The implication 3⇒1 is immediate.

## Why even the walk-regular case is not vertex-transitive

In a prism its two opposite triangle faces carry signs + and −. A far point's six contacts record a binary sign sextuple. Write S for the 60×6 sign matrix. As also shown in [the six-prism spectral calculation](https://github.com/mxym/math/blob/42962df9fdc71bc0d3130d7c1015e6bed1c04210/research/conway-99/unpublished-neighbor-sieve/six-prism-far-five-rank.md), these columns are centered, satisfy SᵗS=60I, and form all of the −2 eigenspace of F: each prism's signed indicator is a centered W eigenvector of eigenvalue 1, maps by Cᵗ to that far sign column, and K acts on these six orthogonal indicators by 10. The exterior spectral formula gives dimension 6 at −2. Consequently SSᵗ/60 is the canonical spectral projector, so F's automorphisms preserve all pairwise Hamming distances between its (possibly repeated) sign words without being assumed to preserve the sign axes or underlying contact bank.

If F were vertex-transitive, every distinct word would occur with the same multiplicity and have the same distribution of Hamming distances to all distinct words. For d distinct words we have d|60 and 4|d, since the centered, pairwise-orthogonal sign columns make every pair of bits exactly uniform. The six columns and constant are orthogonal, so d≥7. The possible d are 12,20,60; all are congruent to 4 modulo 8.

**Six-bit lemma.** No set X of distinct six-bit words, of strength two and size d≡4 mod8, is distance-invariant. Write words as sign vectors. For B⊆[6] let h_B=Σ_{y∈X}∏_{i∈B}y_i and B_j(x)=Σ_{|B|=j}h_B∏_{i∈B}x_i. Its expression is the degree-j coefficient in Σ_y∏_i(1+t x_i y_i), so B_j(x) depends only on the distance histogram from x; write B_j for the forced constant. Then d B_j=Σ_{|B|=j}h_B² and B_1=0. The complement word −x must occur at all basepoints or none. In the former case restrict to first bit +. The other bits are balanced by strength two; each pair product has half the global sum because it is unchanged under whole-word negation. The half slice would itself have strength two, forcing 4|(d/2), impossible. Thus no complement occurs. At t=1 and t=−1 the two products above sum to 64 and 0, respectively (words are distinct). Hence B_3+B_5=32. Write h_i=h_{[6]∖{i}}; then B_5(x)=(∏x_i)Σ_i h_i x_i. Squaring and averaging over x, orthogonality gives B_5²=Σ_i h_i²=dB_5, so B_5=0 or d. Therefore dB_3=32d or d(32−d), respectively 0 or 112 modulo 128. For each triple B, expansion of the frequency of the +++ cell gives h_B=8n_{+++}−d ≡ 4 mod8, whence h_B²≡16 mod128. Summing the twenty triple squares instead gives dB_3≡64 mod128, a contradiction.

Thus, in the only possible walk-regular exterior, rows of its sign projector cannot all have the same distance profile. This property can be computed from F itself. The [earlier computational and representation-based route](2026-12-20-no-vertex-transitive-exterior.md) is independent background, not needed for the theorem. No computer or group-classification assumption is in the proof.
